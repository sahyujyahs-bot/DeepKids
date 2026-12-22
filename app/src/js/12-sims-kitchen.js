/* Moving pictures for the baking, cooking, water, climate, dance and music journeys (format: app/content/wishdocs/
   kitchen.md). Each is a slider picture (MOSIM) or a button picture (MOBTN) of 12-motion.js, drawn in the same
   120 x 80 box with the same inks. Nothing moves by itself for a child who asks for less motion. */
// a steady made-up number between 0 and 1 for a thing's number, so a scatter of dots is the same every time it is drawn
const kitRand = (i, s = 0) => {
  const x = Math.sin(i * 127.1 + s * 311.7) * 43758.5453;
  return x - Math.floor(x);
};
const kitNum = (x) => +x.toFixed(1);
const kitLerp = (a, b, t) => a + (b - a) * t;
const kitBand = (x, lo, hi) => Math.min(hi, Math.max(lo, x));
// sound for the music pictures: the notes of a scale, and a two-note hum that lasts ten seconds unless stopped
const KITCHEN_SOUND = { scale: [], hum: null, vals: {}, timer: 0, sa: 130.81 };
function kitchenHumTune(v) {
  const h = KITCHEN_SOUND.hum;
  if (!h) return;
  const t = audioCtx.currentTime;
  h.up.o.frequency.setTargetAtTime((KITCHEN_SOUND.sa * v.up) / 2, t, 0.03);
  h.up.g.gain.setTargetAtTime(0.03 + v.loud * 0.012, t, 0.03);
}
function kitchenHumStop() {
  const h = KITCHEN_SOUND.hum;
  KITCHEN_SOUND.hum = null;
  if (!h) return;
  const t = audioCtx.currentTime;
  h.m.gain.cancelScheduledValues(t);
  h.m.gain.setTargetAtTime(0, t, 0.05);
}
Object.assign(SFX, {
  scale: () => KITCHEN_SOUND.scale.forEach((f, i) => tone(f, i * 0.2, 0.34, "triangle", 0.1)),
  hum() {
    kitchenHumStop();
    const t = audioCtx.currentTime,
      m = audioCtx.createGain(),
      voice = (type, f, g) => {
        const o = audioCtx.createOscillator(),
          gain = audioCtx.createGain();
        o.type = type;
        o.frequency.value = f;
        gain.gain.value = g;
        o.connect(gain).connect(m);
        o.start(t);
        o.stop(t + 10.2);
        return { o, g: gain };
      };
    m.connect(audioCtx.destination);
    m.gain.setValueAtTime(0, t);
    m.gain.linearRampToValueAtTime(1, t + 0.1);
    m.gain.setValueAtTime(1, t + 9.6);
    m.gain.linearRampToValueAtTime(0, t + 10);
    KITCHEN_SOUND.hum = { m, sa: voice("triangle", KITCHEN_SOUND.sa, 0.12), up: voice("sine", KITCHEN_SOUND.sa, 0.1) };
    kitchenHumTune(KITCHEN_SOUND.vals);
  },
});
const KITCHEN_FOODS = [
  // name, which part of the plate, [energy, protein, vitamins and minerals, fibre] as rough marks from 0 to 3, a plant?
  ["Rice", 0, [3, 1, 0, 0], 1],
  ["Ragi", 0, [3, 1, 2, 2], 1],
  ["Roti", 0, [3, 1, 1, 2], 1],
  ["Dal", 1, [2, 3, 1, 2], 1],
  ["Egg", 1, [1, 3, 2, 0], 0],
  ["Fish", 1, [1, 3, 2, 0], 0],
  ["Curd", 1, [1, 2, 1, 0], 0],
  ["Nuts", 1, [2, 2, 1, 1], 1],
  ["Oil", 1, [3, 0, 0, 0], 1],
  ["Greens", 2, [0, 1, 3, 2], 1],
  ["Veg", 2, [0, 0, 2, 2], 1],
  ["Fruit", 2, [1, 0, 2, 2], 1],
];
// where each food's dot sits on the plate: grains top left, protein bottom left, vegetables and fruit the right half
const KITCHEN_PLATE = [
  [
    [14, 20],
    [24, 16],
    [20, 28],
  ],
  [
    [10, 42],
    [19, 40],
    [27, 43],
    [14, 52],
    [22, 51],
    [27, 57],
  ],
  [
    [42, 22],
    [48, 35],
    [42, 49],
  ],
];
const KITCHEN_FULL = [7, 8, 8, 7];
// the 72 parent scales of Carnatic music in their fixed order, and the pairs of rungs that Ri and Ga (or Dha and Ni) may take
const KITCHEN_MELAS =
  "Kanakangi Ratnangi Ganamurti Vanaspati Manavati Tanarupi Senavati Hanumatodi Dhenuka Natakapriya Kokilapriya Rupavati Gayakapriya Vakulabharanam Mayamalavagowla Chakravakam Suryakantam Hatakambari Jhankaradhvani Natabhairavi Keeravani Kharaharapriya Gaurimanohari Varunapriya Mararanjani Charukesi Sarasangi Harikambhoji Dheerasankarabharanam Naganandini Yagapriya Ragavardhini Gangeyabhushani Vagadheeswari Shulini Chalanata Salagam Jalarnavam Jhalavarali Navaneetam Pavani Raghupriya Gavambodhi Bhavapriya Shubhapantuvarali Shadvidamargini Suvarnangi Divyamani Dhavalambari Namanarayani Kamavardhini Ramapriya Gamanashrama Vishwambhari Shamalangi Shanmukhapriya Simhendramadhyamam Hemavati Dharmavati Neetimati Kantamani Rishabhapriya Latangi Vachaspati Mechakalyani Chitrambari Sucharitra Jyotiswarupini Dhatuvardhini Nasikabhushani Kosalam Rasikapriya".split(
    " ",
  );
const KITCHEN_RIGA = [
  [2, 3],
  [2, 4],
  [2, 5],
  [3, 4],
  [3, 5],
  [4, 5],
];
const KITCHEN_DHNI = [
  [9, 10],
  [9, 11],
  [9, 12],
  [10, 11],
  [10, 12],
  [11, 12],
];
// what a pair of numbers at a rung is called: Ri and Dha start at rung 2 and 9, Ga and Ni at rung 3 and 10 (Ma from 6)
const kitchenSwara = (name, rung) => {
  const first = { R: 2, G: 3, M: 6, D: 9, N: 10 }[name];
  return name + (rung - first + 1);
};
const kitchenMelaOf = (st) =>
  (st.ma === 7 ? 36 : 0) +
  KITCHEN_RIGA.findIndex(([r, g]) => r === st.ri && g === st.ga) * 6 +
  KITCHEN_DHNI.findIndex(([d, n]) => d === st.dha && n === st.ni) +
  1;
const kitchenMelaState = (n, found) => ({
  ri: KITCHEN_RIGA[Math.floor(((n - 1) % 36) / 6)][0],
  ga: KITCHEN_RIGA[Math.floor(((n - 1) % 36) / 6)][1],
  ma: n > 36 ? 7 : 6,
  dha: KITCHEN_DHNI[(n - 1) % 6][0],
  ni: KITCHEN_DHNI[(n - 1) % 6][1],
  found: found.slice(0, n - 1) + "1" + found.slice(n),
});
// the batter on a hot tawa, then the dough, then the cake: slider pictures of what happens inside
Object.assign(MOSIM, {
  batter: {
    sliders: () => [["soda", "How much soda", [0, 10, 4], ""]],
    draw(p, v) {
      const s = v.soda,
        top = 50 - 22 * (Math.min(s, 6) / 6),
        calm = motionCalm(),
        soapy = s >= 7,
        bits = Array.from({ length: s * 2 }, (_, i) => {
          const x = kitNum(20 + kitRand(i) * 80),
            y0 = kitNum(66 - kitRand(i, 1) * (54 - top)),
            yTop = kitNum(top + 1.4),
            r1 = kitNum(1.6 + kitRand(i, 3) * 1.6),
            dur = 3.5 + kitRand(i, 4) * 2.5,
            when = `begin="${kitNum(-kitRand(i, 2) * dur)}s" dur="${kitNum(dur)}s" repeatCount="indefinite"`,
            fade = (vals, keys) => `<animate attributeName="opacity" values="${vals}" keyTimes="${keys}" ${when}/>`,
            hole = i % 3 ? "" : `<circle class="cdc" cx="${x}" cy="${yTop}" r="1.2"/>`,
            pair = `<circle class="cdx" cx="${x}" cy="${y0}" r="0.7"/><circle class="cdbad" cx="${kitNum(x + 1.8)}" cy="${y0}" r="1"/>`;
          return calm
            ? `${hole}<circle class="cdc" cx="${x}" cy="${kitNum((y0 + yTop) / 2)}" r="${r1}"/>`
            : `${hole}<g>${pair}${fade("1;0;0;1", "0;.1;.98;1")}</g><circle class="cdc" cx="${x}" cy="${y0}" r="0.8"><animate attributeName="cy" values="${y0};${yTop}" ${when}/><animate attributeName="r" values="0.8;${r1}" ${when}/>${fade("0;1;1;0", "0;.1;.9;1")}</circle>`;
        });
      return {
        svg: `<rect class="${soapy ? "cdgoal" : "cdc cdoff"}" x="14" y="${top}" width="92" height="${70 - top}"/>${bits.join("")}<rect class="cdx" x="6" y="70" width="108" height="4"/>${soapy ? `<text class="cdlab" data-fit="1" x="60" y="${top - 4}" text-anchor="middle">soapy</text>` : ""}<text class="cdlab" data-fit="1" x="60" y="79" text-anchor="middle">black dot: soda · red ring: acid</text>`,
        say:
          (s === 0
            ? "No soda, so no gas. The batter stays thin and flat."
            : s < 3
              ? "A little soda: a few bubbles, and the batter lifts only a little."
              : !soapy
                ? "About the right amount: bubbles start all through the batter, wherever soda meets acid. They swell, rise, and some pop at the top and leave holes. Together they lift the batter."
                : "Too much soda: a great many bubbles and a tall rise, but the extra soda finds no acid left to meet. It stays in the batter, which turns yellowish and tastes soapy.") +
          " (Only a few bubbles are drawn: a real pancake has millions.)",
      };
    },
  },
  // dough: short curly strands in a tangle become long straight strands side by side; rest relaxes them; gas stretches them round a bubble
  gluten: {
    sliders: () => [
      ["knead", "Pushes and folds", [0, 30, 0], ""],
      ["rest", "Rest (minutes)", [0, 30, 0], ""],
      ["gas", "Gas from yeast", [0, 10, 0], ""],
    ],
    draw(p, v) {
      const o = Math.min(v.knead / 24, 1),
        relax = v.rest / 30,
        rows = [14, 26, 38, 50, 62],
        r = 2 + v.gas * 0.6,
        round = v.gas
          ? [
              [34, 44, r],
              [84, 32, r],
            ]
          : [],
        held = o >= 0.8,
        wrap = (x, y) =>
          round.reduce((yy, [bx, by, br]) => {
            const R = br + 2,
              dx = x - bx;
            if (Math.abs(dx) >= R) return yy;
            const rise = Math.sqrt(R * R - dx * dx);
            return yy >= by ? Math.max(yy, by + rise) : Math.min(yy, by - rise);
          }, y),
        strand = (i) => {
          const row = (i / 4) | 0,
            j = i % 4,
            a = kitLerp((kitRand(i, 7) - 0.5) * Math.PI, 0, o),
            len = kitLerp(13, 26, o),
            amp = kitLerp(3.6, 0, o),
            cx = kitLerp(14 + kitRand(i, 5) * 92, 21 + 26 * j, o),
            cy = kitLerp(10 + kitRand(i, 6) * 56, rows[row], o);
          return `M${Array.from({ length: 13 }, (_, k) => {
            const t = k / 12,
              lx = (t - 0.5) * len,
              ly =
                amp * Math.sin(4 * Math.PI * t + kitRand(i, 8) * 6.28) +
                1.6 * relax * o * Math.sin((8 + 26 * j + 26 * t) / 3.2),
              x = cx + lx * Math.cos(a) - ly * Math.sin(a),
              y = cy + lx * Math.sin(a) + ly * Math.cos(a);
            return `${kitNum(x)} ${kitNum(kitLerp(y, wrap(x, y), o))}`;
          }).join("L")}`;
        },
        grains = Array.from({ length: 9 }, (_, i) => {
          const y = kitLerp(8 + kitRand(i, 9) * 58, rows[i % 4] + 6, o);
          return `<circle class="cdgoal" cx="${kitNum(14 + kitRand(i, 10) * 92)}" cy="${kitNum(y)}" r="2.2"/>`;
        });
      return {
        svg: `<rect class="cdc" x="4" y="4" width="112" height="68"/>${grains.join("")}${round.map(([x, y, rr]) => `<circle class="${held ? "cdc" : "cdbad"}" cx="${x}" cy="${y}" r="${rr}"/>`).join("")}${Array.from({ length: 20 }, (_, i) => `<path class="cdpath cdfine" d="${strand(i)}"/>`).join("")}`,
        say:
          (o < 0.25
            ? "Short curly strands lie in a tangle, like a heap of wool, with round starch grains between them. A tangle has little strength."
            : !held
              ? "Each push and fold uncurls the strands, links them end to end and lays them beside each other."
              : "The strands are long, straight and side by side, like cloth. This dough is strong and stretchy.") +
          (v.rest && o ? " Resting lets the stretched strands relax: they go a little wavy again." : "") +
          (v.gas
            ? held
              ? " The gas pushes outward, and the strands stretch round the bubble without breaking."
              : " The tangled strands cannot hold the gas: it leaks out."
            : "") +
          " (A simple picture: real gluten is made of two proteins joined into a net.)",
      };
    },
  },
  // a slab of cake batter heated through its top and bottom: heat creeps inward, the set front moves to the middle, the crust browns
  cake: {
    sliders: () => [
      ["min", "Minutes baked", [0, 150, 0], ""],
      ["cm", "Thickness", [2, 8, 4], " cm"],
    ],
    draw(p, v) {
      const N = 20,
        H = v.cm / 2,
        dx = H / (N - 1),
        alpha = 0.0723,
        dt = (0.4 * dx * dx) / alpha,
        face = (t) => (t < 3 ? 25 + 25 * t : t < 18 ? 100 : Math.min(180, 100 + 8 * (t - 18))),
        T = Array(N).fill(25);
      let brown = 0;
      for (let t = 0; t < v.min; t += dt) {
        const old = [...T];
        old.forEach(
          (x, i) =>
            (T[i] = i ? Math.min(100, x + 0.4 * (old[i - 1] - 2 * x + old[i + 1 < N ? i + 1 : N - 2])) : face(t)),
        );
        brown += Math.max(0, face(t) - 120) * dt;
      }
      const mid = T[N - 1],
        front = (level) => {
          const i = T.findIndex((x) => x < level);
          return i < 0 ? H : i === 0 ? 0 : (i - 1 + (T[i - 1] - level) / (T[i - 1] - T[i])) * dx;
        },
        [reach, warm] = [front(80), front(50)],
        top = 40 - v.cm * 3.5,
        bottom = 40 + v.cm * 3.5,
        k = 7,
        zone = (ink, depth) =>
          [top, bottom - depth * k]
            .map(
              (y) =>
                `<rect class="${ink}" style="stroke:none" x="10" y="${kitNum(y)}" width="100" height="${kitNum(depth * k)}"/>`,
            )
            .join(""),
        crust = (y) =>
          `<rect class="${brown >= 1800 ? "cdx" : "cdf"}"${brown >= 1800 ? "" : ` style="fill:var(--soil)"`} x="10" y="${kitNum(y)}" width="100" height="2.2"/>`,
        lines = reach > 0 && mid < 80 ? [top + reach * k, bottom - reach * k] : [];
      return {
        svg: `<rect class="cdoff" x="10" y="${top}" width="100" height="${bottom - top}"/>${zone("cdband", warm)}${zone("cdgoal", reach)}${brown >= 250 ? crust(top) + crust(bottom - 2.2) : ""}<path class="cdarrow cdfine" d="M10 ${top}H110V${bottom}H10Z"/>${lines.map((y) => `<path class="cdthread" d="M6 ${kitNum(y)}H114"/>`).join("")}<path class="cdbad" d="M60 ${top - 8}V${top - 2}M58.5 ${top - 4}L60 ${top - 2}L61.5 ${top - 4}M60 ${bottom + 8}V${bottom + 2}M58.5 ${bottom + 4}L60 ${bottom + 2}L61.5 ${bottom + 4}"/>${mid < 80 && 40 - top - reach * k > 5 ? `<text class="cdlab" data-fit="1" x="60" y="43" text-anchor="middle">wet middle</text>` : ""}`,
        say:
          `Minute ${v.min}, a cake ${v.cm} cm thick. ${mid >= 80 ? "All of the batter has set." : `The batter has set ${reach.toFixed(1)} cm in from the top and from the bottom (the thin lines), and the middle is at about ${Math.floor(mid / 5) * 5} °C: still wet.`} The top is ` +
          (v.min < 18
            ? "still wet and pale."
            : brown < 250
              ? "dry and just beginning to colour."
              : brown < 700
                ? "golden brown."
                : brown < 1800
                  ? "deep brown."
                  : "dark: it is burning.") +
          (brown >= 1800 && mid < 80
            ? " The outside is burning before the middle has set. This is why a thick cake needs gentler heat for longer."
            : "") +
          " (A simple picture: heat from the top and bottom only; a real cake in a tin is heated from the sides too.)",
      };
    },
  },
  // the ground under rain: rain soaks in slowly, pumps lift water fast, and the water table rises or sinks by years
  aquifer: {
    sliders: () => [
      ["pumps", "Pumps working", [0, 10, 2], ""],
      ["pit", "Rain pit (0 no, 1 yes)", [0, 1, 0], ""],
      ["years", "Years passing", [0, 20, 0], ""],
    ],
    draw(p, v) {
      const calm = motionCalm(),
        take = v.pumps,
        give = v.pit ? 5 : 2,
        table = kitBand(12 + (take - give) * 0.4 * v.years, 4, 54),
        wet = 24 + table,
        shallow = table <= 18,
        deep = table <= 44,
        slow = (path, dur, ink, begin = 0) =>
          calm
            ? ""
            : `<circle class="${ink}" r="1.8"><animateMotion path="${path}" dur="${dur}s" begin="${begin}s" repeatCount="indefinite"/></circle>`,
        lift = Array.from({ length: deep ? Math.min(take, 5) : 0 }, (_, i) =>
          slow("M96 66L96 12", 1.5, "cdbad", kitNum((i * 1.5) / Math.min(take, 5))),
        );
      return {
        svg: `<rect class="cdc cdoff" x="4" y="24" width="112" height="54"/><rect class="cdf" x="4" y="${wet}" width="112" height="${78 - wet}"/><path class="cdx" d="M4 22H46V25H4Z"/><rect class="cdc" x="48" y="24" width="8" height="18"/>${shallow ? `<rect class="cdf" x="48.5" y="${wet}" width="7" height="${kitNum(42 - wet)}"/>` : `<path class="cdbad" d="M49 38L55 42M55 38L49 42"/>`}${v.pit ? `<path class="cdc" d="M64 24L66 31H78L80 24Z"/><path class="cdf" d="M66.4 28H77.6L78 31H66Z"/>` : ""}<path class="cdx" d="M96 12V66M92 12H100"/>${deep ? "" : `<path class="cdbad" d="M92 62L100 70M100 62L92 70"/>`}<path class="cdthread" d="M4 ${wet}H116"/>${slow("M18 2L18 22L44 22", 3, "cdf")}${slow(v.pit ? "M72 2L72 24L72 " + (wet - 2) : "M86 2L86 24L86 " + (wet - 2), v.pit ? 3.5 : 7, "cdf")}${lift.join("")}<text class="cdlab" data-fit="1" x="25" y="17" text-anchor="middle">road</text><text class="cdlab" data-fit="1" x="52" y="53" text-anchor="middle">well</text><text class="cdlab" data-fit="1" x="96" y="9" text-anchor="middle">pump</text>`,
        say:
          `After ${v.years} years with ${take} pump${take === 1 ? "" : "s"}${v.pit ? " and a rain pit" : " and no rain pit"}: ` +
          (table >= 54
            ? "the aquifer has run dry. "
            : table > 12 + 0.5
              ? "the water table has sunk. "
              : table < 12 - 0.5
                ? "the water table has risen. "
                : "the water table has stayed where it began. ") +
          `The shallow well ${shallow ? "still has water" : "is dry"}, and the pump ${deep ? "still reaches water" : "has run dry"}. ` +
          `In this picture rain puts back ${give} units a year and each pump takes 1, so ${take > give ? "more goes out than comes in" : take === give ? "the same goes out as comes in" : "less goes out than comes in"}. (The units are made up to show the idea; real ground varies a great deal.) Rain soaks down slowly: the pump lifts water many times while one raindrop arrives.`,
      };
    },
  },
  // sunlight in, heat out, and more carbon dioxide catches more of the heat and sends half of it back down
  climate: {
    sliders: () => [["ppm", "Carbon dioxide", [180, 450, 280], " ppm"]],
    draw(p, v) {
      const ppm = v.ppm,
        calm = motionCalm(),
        caught = Math.round(1 + (3 * Math.log(ppm / 180)) / Math.log(2.5)),
        rays = [32, 48, 64, 80, 96],
        warm = 3 * Math.log2(ppm / 280),
        high = (c) => 44 * ((c + 2.5) / 5.5),
        dots = Array.from({ length: Math.round(ppm / 10) }, (_, i) => {
          if (i < caught) return [rays[i], 18 + kitRand(i, 1) * 16];
          const x = 24 + kitRand(i, 2) * 74;
          return [rays.some((r) => Math.abs(x - r) < 3.5) ? x + 7 : x, 12 + kitRand(i, 3) * 40];
        }),
        mover = (path, begin) =>
          calm
            ? ""
            : `<circle class="cdx" r="1.2"><animateMotion path="${path}" dur="2.6s" begin="${begin}s" repeatCount="indefinite"/></circle>`,
        heat = rays.map((x, i) => {
          const dy = i < caught ? dots[i][1] : 0;
          return i < caught
            ? `<path class="cdbad" d="M${x} 58L${x} ${kitNum(dy)}M${x} ${kitNum(dy)}L${x + 9} 54M${x} ${kitNum(dy)}L${x + 9} ${kitNum(dy - 10)}"/>${mover(`M${x} 58L${x} ${kitNum(dy)}L${x + 9} 54`, i * 0.5)}${mover(`M${x} 58L${x} ${kitNum(dy)}L${x + 9} ${kitNum(dy - 10)}`, i * 0.5)}`
            : `<path class="cdbad" d="M${x} 58V8M${x - 2} 11L${x} 8L${x + 2} 11"/>${mover(`M${x} 58V8`, i * 0.5)}`;
        }),
        at = (c) => kitNum(8 + ((c - 180) / 270) * 104),
        say = (p.show || []).find((s) => ppm >= s.at[0] && ppm <= s.at[1]);
      return {
        svg: `<circle class="cdgoal" cx="10" cy="20" r="6"/>${[40, 66, 92].map((x) => `<path class="cdpath" style="stroke:var(--sun);stroke-width:1.4" d="M16 22L${x} 58"/>`).join("")}<rect class="cdx" x="22" y="58" width="82" height="4"/>${heat.join("")}${dots.map(([x, y]) => `<circle class="cdf" cx="${kitNum(x)}" cy="${kitNum(y)}" r="1.6"/>`).join("")}<rect class="cdc" x="107" y="14" width="5" height="44" rx="2.5"/><rect style="fill:var(--tang)" x="107.8" y="${kitNum(58 - high(warm))}" width="3.4" height="${kitNum(high(warm))}">${calm ? "" : `<animate attributeName="y" from="${kitNum(58 - high(0))}" to="${kitNum(58 - high(warm))}" dur="2.5s" fill="freeze"/><animate attributeName="height" from="${kitNum(high(0))}" to="${kitNum(high(warm))}" dur="2.5s" fill="freeze"/>`}</rect><path class="cdthread" d="M104 ${kitNum(58 - high(0))}H115"/><text class="cdlab" data-fit="1" x="10" y="35" text-anchor="middle">Sun</text><text class="cdlab" data-fit="1" x="62" y="72" text-anchor="middle">ground</text><rect class="cdc cdoff" x="8" y="85" width="104" height="3"/>${[
          [280, "1750", "end"],
          [315, "1958", "start"],
          [427, "2025", "middle"],
        ]
          .map(
            ([c, y, side]) =>
              `<path class="cdarrow cdfine" d="M${at(c)} 82V90"/><text class="cdlab" data-fit="1" x="${at(c)}" y="80" text-anchor="${side}">${y}</text>`,
          )
          .join("")}<circle class="cdgoal" cx="${at(ppm)}" cy="86.5" r="3.5"/>`,
        say: `${ppm} ppm${say ? ": " + say.say : ""} Here ${caught} of the 5 heat rays ${caught === 1 ? "is" : "are"} caught by the carbon dioxide, and about half of what is caught is sent back down. ${Math.abs(warm) < 0.05 ? "In this picture 280 ppm is the mark to compare with." : `In the long run that ${warm < 0 ? "cools" : "warms"} the ground by about ${Math.abs(warm).toFixed(1)} °C compared with 280 ppm.`} (A simple estimate of 3 °C for every doubling; the best guess is about 3, with a range of roughly 2.5 to 4, and the real ice ages were colder still because ice sheets and dust added to it.)`,
      };
    },
  },
  // 17 slots under the tala: a short pattern said three times with equal gaps, and where its last sound lands
  slots: {
    sliders: () => [
      ["sounds", "Sounds", [1, 6, 3], ""],
      ["gap", "Gap", [0, 10, 2], ""],
      ["start", "Start slot", [1, 9, 1], ""],
    ],
    draw(p, v, el) {
      const SYL = ["ta", "ta ka", "ta ki ta", "ta ka di mi", "ta dhin gi na tom", "ta ka di mi ta ka"],
        step = v.sounds + v.gap,
        last = v.start + 2 * step + v.sounds - 1,
        hit = last === 17,
        x = (n) => kitNum(6.5 + (n - 1) * 6.7),
        on = (n) => [0, 1, 2].some((k) => n >= v.start + k * step && n < v.start + k * step + v.sounds),
        calm = motionCalm();
      if (hit && el.dataset.hit !== "1") sfx("ring");
      el.dataset.hit = hit ? "1" : "";
      return {
        svg: `${Array.from({ length: 17 }, (_, i) => `<circle class="${on(i + 1) ? "cdgoal" : "cdc cdoff"}" cx="${x(i + 1)}" cy="26" r="${on(i + 1) ? 3.2 : 2.5}"/>`).join("")}<circle class="cdarrow cdfine" cx="${x(17)}" cy="26" r="${hit ? 5.4 : 4.6}"/>${[...Array(9).keys()].map((b) => `<text class="cdlab" data-fit="1" x="${x(b * 2 + 1)}" y="12" text-anchor="middle">${(b % 8) + 1}</text>`).join("")}${[0, 1, 2].map((k) => (v.start + k * step <= 17 ? `<text class="cdlab" data-fit="1" x="${kitNum((x(v.start + k * step) + x(v.start + k * step + v.sounds - 1)) / 2)}" y="43" text-anchor="middle">${k ? ["", "2nd", "3rd"][k] : SYL[v.sounds - 1]}</text>` : "")).join("")}${last > 17 ? `<path class="cdbad" d="M112 26H118M115.5 23.5L118 26L115.5 28.5"/>` : ""}${calm ? "" : `<circle class="cdx" cy="34" r="1.4"><animate attributeName="cx" values="${Array.from({ length: 17 }, (_, i) => x(i + 1)).join(";")}" calcMode="discrete" dur="4.25s" repeatCount="indefinite"/></circle>`}`,
        say: hit
          ? `Start on slot ${v.start}, then ${v.sounds} sound${v.sounds > 1 ? "s" : ""} three times with ${v.gap} empty between: the last sound is on slot 17, the landing on beat 1! Tapped ${3 * v.sounds} + untapped ${17 - 3 * v.sounds} = 17.`
          : last > 17
            ? `The last sound would fall on slot ${last}, ${last - 17} past the end of the row. Change the gap or the start.`
            : `The last sound falls on slot ${last}, ${17 - last} short of the landing. Tapped ${3 * v.sounds} + untapped ${17 - 3 * v.sounds} = 17.`,
      };
    },
  },
  // a drone: the Sa always sounds with 2 waves across; a second note above it, drawn and heard, locks or wobbles
  drone: {
    sliders: () => [
      ["up", "Upper note", [1.2, 9.2, 2], ""],
      ["loud", "Loudness", [1, 10, 5], ""],
    ],
    draw(p, v, el) {
      const wave = (n, amp, y) =>
          `M${Array.from({ length: 121 + Math.ceil(120 / n) }, (_, x) => `${x} ${kitNum(y - amp * Math.sin((2 * Math.PI * n * x) / 120))}`).join("L")}`,
        slide = (n) =>
          motionCalm()
            ? ""
            : `<animateTransform attributeName="transform" type="translate" from="0 0" to="${kitNum(-120 / n)} 0" dur="${kitNum(120 / n / 30)}s" repeatCount="indefinite"/>`,
        band = (n, amp, y) =>
          `<svg x="0" y="0" width="120" height="84" viewBox="0 0 120 84" overflow="hidden"><path class="cdpath" d="${wave(n, amp, y)}">${slide(n)}</path></svg>`,
        a = v.loud * 0.8,
        both = `M${Array.from({ length: 121 }, (_, x) => `${x} ${kitNum(70 - 0.55 * (8 * Math.sin((4 * Math.PI * x) / 120) + a * Math.sin((2 * Math.PI * v.up * x) / 120)))}`).join("L")}`,
        near = Math.round(v.up),
        locked = Math.abs(v.up - near) < 0.05,
        NAMES = {
          2: "the same note as Sa: 1 to 1",
          3: "3 to 2: Pa",
          4: "2 to 1: the Sa one octave above",
          5: "5 to 2: Ga, in the octave above",
          6: "3 to 1: Pa, in the octave above",
          7: "7 to 2: not one of the usual twelve notes, so it may sound a little off",
          8: "4 to 1: Sa, two octaves above",
          9: "9 to 2: Ri, in the octave above",
        };
      KITCHEN_SOUND.vals = v;
      if (el.dataset.hum) kitchenHumTune(v);
      return {
        svg: `<path class="cdthread" d="M0 20H120M0 45H120M0 70H120"/>${band(2, 8, 20)}${band(v.up, a, 45)}<path class="cdkolam" d="${both}"/><text class="cdlab" data-fit="1" x="3" y="9" text-anchor="start">Sa: 2 waves</text><text class="cdlab" data-fit="1" x="3" y="34" text-anchor="start">upper note</text><text class="cdlab" data-fit="1" x="3" y="59" text-anchor="start">both added</text><g data-act="drone"><rect class="${el.dataset.hum ? "cdgoal" : "cdc"}" x="36" y="79" width="48" height="11" rx="3"/><text class="cdlab" data-fit="1" x="60" y="87.4" text-anchor="middle">${el.dataset.hum ? "Stop" : "Hear it"}</text></g>`,
        say:
          `${v.up} waves across, against 2 for Sa. ` +
          (locked
            ? `${NAMES[near] ? NAMES[near][0].toUpperCase() + NAMES[near].slice(1) + ". " : ""}The waves fit together again and again: a steady, settled sound.`
            : "These waves do not fit with Sa: they slip against each other and the sound wobbles and roughens. Go nearer a whole number to hear it settle.") +
          (el.dataset.hum && !soundOn ? " (Sound is switched off in the app.)" : "") +
          " The lower line is one frozen moment of the two added.",
      };
    },
  },
  // a bowed string seen from above: two straight pieces and a corner that runs round a lens; the bow sticks, then slips back
  bow: {
    sliders: () => [
      ["press", "Bow pressure", [0, 100, 45], ""],
      ["near", "From the bridge", [4, 30, 15], " %"],
    ],
    draw(p, v) {
      const lo = 300 / v.near,
        hi = 15750 / v.near ** 2,
        mode = v.press < lo ? "light" : v.press > hi ? "heavy" : "good",
        ub = 1 - v.near / 100,
        xb = kitNum(10 + 100 * ub),
        h = 5 + 5 * kitBand((v.press - lo) / Math.max(1, Math.min(hi, 100) - lo), 0, 1),
        calm = motionCalm(),
        frame = (k) => {
          if (mode === "good") {
            const s = (2 * k) / 48,
              u = s < 1 ? s : 2 - s,
              sign = s < 1 ? 1 : -1,
              pull = u < ub ? u * (1 - ub) : (1 - u) * ub;
            return { pts: [[10 + 100 * u, 40 - sign * 4 * h * u * (1 - u)]], y: 40 - sign * 4 * h * pull };
          }
          const n = mode === "light" ? 3 : 5,
            amp = mode === "light" ? 1.2 : 6;
          return {
            pts: Array.from({ length: n }, (_, i) => [
              10 + (100 * (i + 1)) / (n + 1),
              40 + (kitRand(k * 9 + i) - 0.5) * 2 * amp,
            ]),
            y: 40 + (kitRand(k * 9 + 8) - 0.5) * amp,
          };
        },
        shape = (pts) => `M10 40${pts.map(([x, y]) => `L${kitNum(x)} ${kitNum(y)}`).join("")}L110 40`,
        count = mode === "good" ? 48 : mode === "light" ? 12 : 16,
        frames = Array.from({ length: count + 1 }, (_, k) => frame(mode === "good" ? k : k % count)),
        still = frames[Math.floor(count * 0.3)],
        stick = kitNum(ub / 2),
        slip = kitNum(1 - ub / 2),
        flip = (vals) =>
          calm
            ? ""
            : `<animate attributeName="opacity" values="${vals}" keyTimes="0;${stick};${slip}" calcMode="discrete" dur="2.4s" repeatCount="indefinite"/>`,
        tag = (word, vals, show) =>
          `<text class="cdlab" data-fit="1" x="60" y="78" text-anchor="middle" opacity="${show}">${word}${flip(vals)}</text>`,
        move = (attr, list) =>
          calm
            ? ""
            : `<animate attributeName="${attr}" values="${list}" dur="${mode === "good" ? 2.4 : mode === "light" ? 1.2 : 1.6}s" ${mode === "heavy" ? `calcMode="discrete" ` : ""}repeatCount="indefinite"/>`;
      return {
        svg: `${mode === "good" ? `<path class="cdthread" d="M10 40Q60 ${40 - 2 * h} 110 40M10 40Q60 ${40 + 2 * h} 110 40"/>` : ""}<rect class="cdc cdoff" x="${kitNum(xb - 2.2)}" y="20" width="4.4" height="40"/><path class="cdarrow" d="M${xb} 56V26M${xb - 2.5} 31L${xb} 26L${xb + 2.5} 31"/><path class="cdpath" d="${shape(still.pts)}">${move("d", frames.map((f) => shape(f.pts)).join(";"))}</path><circle class="cdgoal" cx="${xb}" cy="${kitNum(still.y)}" r="2">${move("cy", frames.map((f) => kitNum(f.y)).join(";"))}</circle><text class="cdlab" data-fit="1" x="${xb}" y="14" text-anchor="middle">bow</text><text class="cdlab" data-fit="1" x="10" y="66" text-anchor="middle">nut</text><text class="cdlab" data-fit="1" x="110" y="66" text-anchor="middle">bridge</text>${mode === "good" ? tag("sticks", "1;0;1", 1) + tag("slips back", "0;1;0", 0) : `<text class="cdlab" data-fit="1" x="60" y="78" text-anchor="middle">${mode === "light" ? "skating" : "scratching"}</text>`}`,
        say:
          (mode === "light"
            ? "Too light. The hair skates over the string without gripping it properly. The sound is thin, airy and whistly."
            : mode === "good"
              ? "The hair grips the string and carries it aside (it sticks). A sharp corner then races to one end and back, and when it passes under the bow the string slips back. This happens once in every shake: a clear, steady note. The corner traces the lens."
              : "Too heavy. The string cannot snap back on time. The grip holds too long and lets go at the wrong moments. The sound is a crunch or a scratch.") +
          ` ${v.near}% from the bridge, bowing works between about ${Math.round(lo)} and ${Math.min(100, Math.round(hi))}${hi > 100 ? " (and on past the end of the slider)" : ""}. (The numbers are made up; how the band moves is how a real violin behaves.)`,
      };
    },
  },
});
// pictures with buttons: the plate, and the melakarta builder
Object.assign(MOBTN, {
  // a plate filled by tapping foods: the part of the plate that is empty, and four bars of what is still short
  plate: {
    start: () => [],
    keys: () => [],
    act: (p, st, d) => (st.includes(+d.slice(1)) ? st.filter((i) => i !== +d.slice(1)) : [...st, +d.slice(1)]),
    draw(p, st) {
      const sum = [0, 1, 2, 3].map((c) => st.reduce((a, i) => a + KITCHEN_FOODS[i][2][c], 0)),
        part = (g) => st.filter((i) => KITCHEN_FOODS[i][1] === g),
        bars = ["Energy", "Protein", "Vitamins", "Fibre"],
        short = ["energy", "protein", "vitamins and minerals", "fibre"].filter((b, c) => sum[c] < KITCHEN_FULL[c]),
        empty = [
          ["grain", 17, 25],
          ["protein", 17, 47],
          ["veg & fruit", 45, 36],
        ].filter((w, g) => !part(g).length),
        plants = st.filter((i) => KITCHEN_FOODS[i][3]).length;
      return {
        svg: `<circle class="cdc" cx="31" cy="35" r="27"/><path class="cdthread" d="M31 8V62M4 35H31"/>${KITCHEN_PLATE.map(
          (slots, g) =>
            part(g)
              .map(
                (i, n) =>
                  `<circle class="${KITCHEN_FOODS[i][3] ? "cdgoal" : "cdf"}" cx="${slots[n][0]}" cy="${slots[n][1]}" r="3.6"/>`,
              )
              .join(""),
        ).join("")}${empty
          .map(([w, x, y]) => `<text class="cdlab" data-fit="1" x="${x}" y="${y}" text-anchor="middle">${w}</text>`)
          .join(
            "",
          )}${bars.map((b, c) => `<text class="cdlab" data-fit="1" x="66" y="${12 + c * 14}">${b}</text><rect class="cdc cdoff" x="66" y="${14 + c * 14}" width="50" height="4" rx="2"/><rect class="cdgoal" x="66" y="${14 + c * 14}" width="${kitNum(50 * Math.min(1, sum[c] / KITCHEN_FULL[c]))}" height="4" rx="2"/>`).join("")}${KITCHEN_FOODS.map(([name], i) => `<g data-act="mogo" data-do="f${i}"><rect class="${st.includes(i) ? "cdgoal" : "cdc"}" x="${kitNum(4 + (i % 6) * 19)}" y="${72 + ((i / 6) | 0) * 13}" width="18" height="11" rx="2"/><text class="cdlab" data-fit="1" x="${kitNum(13 + (i % 6) * 19)}" y="${80.3 + ((i / 6) | 0) * 13}" text-anchor="middle">${name}</text></g>`).join("")}`,
        say: st.length
          ? `${st.length} food${st.length > 1 ? "s" : ""} on the plate, ${plants} of them from plants (yellow dots; blue dots are egg, fish or curd, for families who eat them). ${empty.length ? "Still empty on the plate: " + empty.map((e) => e[0]).join(", ") + ". " : ""}${short.length ? "Bars still short: " + short.join(", ") + "." : "Every bar is full."} (Rough marks, not exact amounts.)`
          : "An empty plate. Tap a food to put it on, and tap it again to take it off.",
      };
    },
  },
  // the 72 parent scales: pick one Ri and Ga pair, a Ma and one Dha and Ni pair; its number and name show and fill a square
  mela: {
    start: () => kitchenMelaState(1, "0".repeat(72)),
    keys: () => [
      ["play", "Play it"],
      ["next", "Next scale"],
    ],
    act(p, st, d) {
      const [, key, rung] = /^(ri|ga|ma|dha|ni)(\d+)$/.exec(d) || [],
        x = +rung,
        pick = { ...st, [key]: x };
      if (key === "ri") pick.ga = Math.max(st.ga, x + 1);
      if (key === "ga") pick.ri = Math.min(st.ri, x - 1);
      if (key === "dha") pick.ni = Math.max(st.ni, x + 1);
      if (key === "ni") pick.dha = Math.min(st.dha, x - 1);
      const out = kitchenMelaState(d === "next" ? (kitchenMelaOf(st) % 72) + 1 : kitchenMelaOf(pick), st.found);
      KITCHEN_SOUND.scale = [1, out.ri, out.ga, out.ma, 8, out.dha, out.ni, 13].map(
        (r) => KITCHEN_SOUND.sa * 2 ** ((r - 1) / 12),
      );
      sfx("scale");
      return out;
    },
    draw(p, st) {
      const n = kitchenMelaOf(st),
        x = (r) => kitNum(12 + (r - 1) * 9),
        rows = [
          ["Ri", "ri", st.ri, [2, 3, 4], 2],
          ["Ga", "ga", st.ga, [3, 4, 5], 3],
          ["Ma", "ma", st.ma, [6, 7], 6],
          ["Dha", "dha", st.dha, [9, 10, 11], 9],
          ["Ni", "ni", st.ni, [10, 11, 12], 10],
        ],
        lit = [1, st.ri, st.ga, st.ma, 8, st.dha, st.ni],
        got = [...st.found].filter((c) => c === "1").length,
        low = [...st.found.slice(0, 36)].filter((c) => c === "1").length;
      return {
        svg: `${rows.map(([lab, key, now, rungs, first], i) => `<text class="cdlab" data-fit="1" x="2" y="${kitNum(12.3 + i * 9.5)}">${lab}</text>${rungs.map((r) => `<g data-act="mogo" data-do="${key}${r}"><circle class="${r === now ? "cdgoal" : "cdc cdoff"}" cx="${x(r)}" cy="${kitNum(9 + i * 9.5)}" r="3.8"/><text class="cdlab" data-fit="1" x="${x(r)}" y="${kitNum(12.3 + i * 9.5)}" text-anchor="middle">${r - first + 1}</text></g>`).join("")}`).join("")}${Array.from({ length: 12 }, (_, i) => `<circle class="${lit.includes(i + 1) ? "cdgoal" : "cdc cdoff"}" cx="${x(i + 1)}" cy="57" r="2.6"/>`).join("")}<text class="cdlab" data-fit="1" x="${x(1)}" y="68" text-anchor="middle">Sa</text><text class="cdlab" data-fit="1" x="${x(8)}" y="68" text-anchor="middle">Pa</text>${Array.from({ length: 72 }, (_, i) => `<rect class="${i + 1 === n ? "cdf" : st.found[i] === "1" ? "cdgoal" : "cdc cdoff"}" x="${kitNum(8 + ((i / 6) | 0) * 8.6)}" y="${73 + (i % 6) * 6}" width="7.6" height="5.2"/>`).join("")}<path class="cdthread" d="M59.1 71V110"/><text class="cdlab" data-fit="1" x="33" y="117" text-anchor="middle">lower Ma</text><text class="cdlab" data-fit="1" x="85" y="117" text-anchor="middle">higher Ma</text>`,
        say: `Scale ${n}, ${KITCHEN_MELAS[n - 1]}: Sa ${kitchenSwara("R", st.ri)} ${kitchenSwara("G", st.ga)} ${kitchenSwara("M", st.ma)} Pa ${kitchenSwara("D", st.dha)} ${kitchenSwara("N", st.ni)}. Found ${got} of 72, ${low} of the 36 with the lower Ma. (Played in the even steps of a keyboard; real Carnatic singing sits a little differently.)`,
      };
    },
  },
});
Object.assign(ACT, {
  drone(b) {
    const el = b.closest(".mosim"),
      k = KITCHEN_SOUND;
    clearTimeout(k.timer);
    if (el.dataset.hum) {
      kitchenHumStop();
      el.dataset.hum = "";
    } else {
      k.vals = motionVals(el);
      sfx("hum");
      el.dataset.hum = "1";
      k.timer = setTimeout(() => {
        el.dataset.hum = "";
        if (el.isConnected) motionPaint(el);
      }, 10000);
    }
    motionPaint(el);
  },
});
