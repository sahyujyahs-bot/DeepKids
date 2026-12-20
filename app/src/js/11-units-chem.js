// Chemistry pictures for a unit's charts: atoms with their electron shells, electrons moving from one atom to another,
// atoms sharing electrons, and equations. Each picture is drawn from the facts (the number of electrons), never pasted in.
const FXSHELL = [2, 8, 8, 18]; // how many electrons the first four shells hold (right for the first 20 elements)
function fxShells(n) {
  const out = [];
  for (const cap of FXSHELL) {
    if (n <= 0) break;
    out.push(Math.min(cap, n));
    n -= cap;
  }
  return out;
}
// "2 H2 + O2 → 2 H2O" and "Na^+" as written: numbers after a symbol drop below the line, charges rise above it
const fxFormula = (s) =>
  esc(s)
    .replace(/([A-Za-z)\]])(\d+)/g, "$1<sub>$2</sub>")
    .replace(/\^(\d*[+\u2212-])/g, "<sup>$1</sup>");
// one atom or ion, drawn as a nucleus with its shells; the outer shell's electrons are the ones that make bonds
function fxAtom(a) {
  const n = a.z - (a.charge || 0),
    sh = a.shells || fxShells(n),
    r = (i) => 25 + 14 * i,
    half = r(sh.length - 1) + 10,
    ring = sh.map((_, i) => `<circle class="fxring" cx="${half}" cy="${half}" r="${r(i)}"/>`).join(""),
    dots = sh
      .map((k, i) =>
        Array.from({ length: k }, (_, j) => {
          const t = (2 * Math.PI * j) / k - Math.PI / 2 + (i % 2) * (Math.PI / k);
          const outer = i === sh.length - 1;
          return `<circle class="${outer ? (j < (a.hi || 0) ? "fxev fxem" : "fxev") : "fxe"}" cx="${(half + r(i) * Math.cos(t)).toFixed(1)}" cy="${(half + r(i) * Math.sin(t)).toFixed(1)}" r="4.2"/>`;
        }).join(""),
      )
      .join(""),
    c = a.charge
      ? `<sup>${Math.abs(a.charge) > 1 ? Math.abs(a.charge) : ""}${a.charge > 0 ? "+" : "\u2212"}</sup>`
      : "";
  return `<div class="fxat"><svg viewBox="0 0 ${2 * half} ${2 * half}" role="img" aria-label="${esc(a.el)} with ${sh.join(", ")} electrons in its shells">${ring}<circle class="fxnuc" cx="${half}" cy="${half}" r="15"/><text class="fxnt" x="${half}" y="${half + 4}" text-anchor="middle">${a.z}+</text>${dots}</svg><p><b>${esc(a.el)}${c}</b> · shells ${sh.join(", ")}</p>${a.note ? `<p class="fxsm">${esc(a.note)}</p>` : ""}</div>`;
}
// atoms sharing electrons: only the outer shell of each atom is drawn; dots between two atoms are the shared pairs
function fxMolecule(c) {
  const S = 36,
    R = 23,
    A = c.atoms,
    kinds = [...new Set(A.map((a) => a.el))],
    colour = (i) => FXPAL[kinds.indexOf(A[i].el) % 8],
    P = A.map((a) => [a.x * S, a.y * S]),
    x0 = Math.min(...P.map((p) => p[0])) - R - 8,
    y0 = Math.min(...P.map((p) => p[1])) - R - 8,
    w = Math.max(...P.map((p) => p[0])) + R + 8 - x0,
    h = Math.max(...P.map((p) => p[1])) + R + 8 - y0,
    dot = (x, y, f) => `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="3.2" fill="${f}"/>`,
    cross = (x, y, f) =>
      `<path d="M${(x - 3).toFixed(1)} ${(y - 3).toFixed(1)}l6 6m0-6l-6 6" stroke="${f}" stroke-width="2" stroke-linecap="round"/>`;
  let out = "";
  A.forEach((a, i) => {
    out += `<circle cx="${P[i][0]}" cy="${P[i][1]}" r="${R}" fill="${colour(i)}" fill-opacity=".14" stroke="${colour(i)}" stroke-width="2"/><text class="fxmt" x="${P[i][0]}" y="${P[i][1] + 5}" text-anchor="middle">${esc(a.el)}</text>`;
  });
  const angles = A.map(() => []),
    shared = A.map(() => 0);
  (c.bonds || []).forEach(([i, j, n]) => {
    const t = Math.atan2(P[j][1] - P[i][1], P[j][0] - P[i][0]),
      m = [(P[i][0] + P[j][0]) / 2, (P[i][1] + P[j][1]) / 2];
    angles[i].push(t);
    angles[j].push(t + Math.PI);
    shared[i] += n;
    shared[j] += n;
    for (let k = 0; k < n; k++) {
      const o = (k - (n - 1) / 2) * 10;
      out += dot(m[0] - Math.sin(t) * o - Math.cos(t) * 4.5, m[1] + Math.cos(t) * o - Math.sin(t) * 4.5, colour(i));
      out += cross(m[0] - Math.sin(t) * o + Math.cos(t) * 4.5, m[1] + Math.cos(t) * o + Math.sin(t) * 4.5, colour(j));
    }
  });
  // the outer electrons an atom keeps to itself sit on the side facing away from its bonds, in pairs
  A.forEach((a, i) => {
    const own = (a.valence ?? fxShells(a.z).pop()) - shared[i],
      put = [];
    for (let k = 0; k < Math.ceil(own / 2); k++) {
      let best = 0,
        gap = -1;
      for (let d = 0; d < 360; d += 15) {
        const t = (d * Math.PI) / 180,
          g = Math.min(
            ...[...angles[i], ...put].map((u) => Math.abs(Math.atan2(Math.sin(t - u), Math.cos(t - u)))),
            Math.PI,
          );
        if (g > gap + 1e-6) [best, gap] = [t, g];
      }
      put.push(best);
    }
    put.forEach((t, k) => {
      const single = own % 2 && k === put.length - 1,
        px = P[i][0] + R * Math.cos(t),
        py = P[i][1] + R * Math.sin(t);
      for (const s of single ? [0] : [-1, 1])
        out += dot(px - Math.sin(t) * s * 4.5, py + Math.cos(t) * s * 4.5, colour(i));
    });
  });
  return `<div class="fxat fxmol"><svg viewBox="${x0} ${y0} ${w} ${h}" style="max-width:${Math.round(w * 1.5)}px" role="img" aria-label="${esc(c.formula || "molecule")}, atoms sharing electrons">${out}</svg>${c.formula ? `<p><b>${fxFormula(c.formula)}</b></p>` : ""}</div>`;
}
// a crystal of ions (plus and minus side by side, in rows) or a metal (plus ions in rows with free electrons between them)
function fxLattice(c) {
  const rows = c.rows || 3,
    cols = c.cols || 5,
    S = 44;
  let out = "";
  for (let r = 0; r < rows; r++)
    for (let k = 0; k < cols; k++) {
      const x = 30 + k * S,
        y = 30 + r * S,
        plus = c.type === "metal" || (r + k) % 2 === 0;
      out += `<circle cx="${x}" cy="${y}" r="${plus ? 13 : 18}" fill="${plus ? FXPAL[5] : FXPAL[0]}" fill-opacity=".25" stroke="${plus ? FXPAL[5] : FXPAL[0]}" stroke-width="2"/><text class="fxmt" x="${x}" y="${y + 5}" text-anchor="middle">${plus ? "+" : "\u2212"}</text>`;
      if (c.type === "metal" && r < rows - 1 && k < cols - 1)
        out += `<circle class="fxev" cx="${x + S / 2 + ((r * 7 + k * 5) % 9) - 4}" cy="${y + S / 2 + ((r * 3 + k * 11) % 9) - 4}" r="3.6"/>`;
    }
  return `<div class="fxat fxmol"><svg viewBox="0 0 ${60 + (cols - 1) * S} ${60 + (rows - 1) * S}" role="img" aria-label="${esc(c.title || "lattice")}">${out}</svg></div>`;
}
// a line of pictures under an equation: atoms or molecules in the order the equation names them, with "+" and "→" between
function fxPic(items) {
  return `<div class="fxatoms fxpic">${items
    .map((it) =>
      typeof it === "string" ? `<span class="fxop">${esc(it)}</span>` : it.atoms ? fxMolecule(it) : fxAtom(it),
    )
    .join("")}</div>`;
}
// an electron moving from one atom to another: the equation, the atoms before, the electron crossing, the ions after, and the count
function fxTransfer(c, T) {
  const n = c.n || 1,
    [f, t] = [c.from, c.to],
    out = (z) => fxShells(z).at(-1),
    eq = `${f.el} + ${t.el} \u2192 ${f.el}^${n > 1 ? n : ""}+ + ${t.el}^${n > 1 ? n : ""}\u2212`,
    count = (a, ch) =>
      `${a.el}: ${a.z} plus, ${a.z - ch} minus, so the charge is ${ch > 0 ? "+" : "\u2212"}${Math.abs(ch)}`;
  return `<figure class="fxchart">${T}<p class="fxeqf">${fxFormula(eq)}</p><p class="fxsm"><b>1. Before.</b> ${esc(f.el)} has ${out(f.z)} outer electron${out(f.z) > 1 ? "s" : ""} (ringed). ${esc(t.el)} has ${out(t.z)} and room for ${8 - out(t.z)} more.</p><div class="fxatoms fxtr">${fxAtom({ ...f, hi: n })}<span class="fxmove">${n} electron${n > 1 ? "s" : ""} move across \u2192</span>${fxAtom(t)}</div><p class="fxsm"><b>2. After.</b> The electron${n > 1 ? "s are" : " is"} now in the outer shell of ${esc(t.el)} (ringed). ${esc(f.el)} is left with a full outer shell of ${out(f.z - n)}.</p><div class="fxatoms fxtr">${fxAtom({ ...f, charge: n })}<span class="fxmove">plus and minus pull together</span>${fxAtom({ ...t, charge: -n, hi: n })}</div><p class="fxsm"><b>3. Count the charges.</b> ${esc(count(f, n))}. ${esc(count(t, -n))}.</p></figure>`;
}
// the pictures a chart of type atom, transfer, molecule, lattice, metal or equation draws
function fxChem(c) {
  const T = c.title ? `<p class="fxct">${esc(c.title)}</p>` : "";
  if (c.type === "atom")
    return `<figure class="fxchart">${T}<div class="fxatoms">${c.atoms.map(fxAtom).join("")}</div></figure>`;
  if (c.type === "transfer") return fxTransfer(c, T);
  if (c.type === "lattice" || c.type === "metal")
    return `<figure class="fxchart">${T}<div class="fxatoms">${fxLattice(c)}</div>${c.say ? `<p class="fxsm">${esc(c.say)}</p>` : ""}</figure>`;
  if (c.type === "molecule")
    return `<figure class="fxchart">${T}<div class="fxatoms">${fxMolecule(c)}</div>${c.say ? `<p class="fxsm">${esc(c.say)}</p>` : ""}</figure>`;
  return `<figure class="fxchart">${T}${c.rows.map((r) => `<div class="fxeq"><p class="fxeqf">${fxFormula(r.eq)}</p>${r.pic ? fxPic(r.pic) : ""}<p class="fxsm">${esc(r.say || "")}</p></div>`).join("")}</figure>`;
}
