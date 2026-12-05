// Settings > Reading voice: the list shows the phone's voices (Indian first), picking one / speed / pitch is saved
// and used when reading aloud.
//   node app/tests/voice.js http://127.0.0.1:8765/app.html
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    p = await (await b.newContext({ viewport: { width: 400, height: 860 } })).newPage(),
    errs = [],
    out = [],
    check = (name, ok, extra) => out.push({ name, ok: !!ok, extra });
  p.on("pageerror", (e) => errs.push(e.message));
  await p.addInitScript(() => {
    window.__u = [];
    const s = window.speechSynthesis,
      V = [
        { name: "Samantha", lang: "en-US", voiceURI: "sam" },
        { name: "Microsoft Ravi Online", lang: "en-IN", voiceURI: "ravi" },
        { name: "Microsoft Neerja Online", lang: "en-IN", voiceURI: "neerja" },
        { name: "Google Hindi", lang: "hi-IN", voiceURI: "hi" },
      ];
    s.speak = (u) => window.__u.push({ text: u.text, v: u.lang, r: u.rate, pi: u.pitch });
    s.getVoices = () => V;
  });
  await p.goto(URL);
  await p.waitForTimeout(300);
  await p.fill("#lgPhone", "81234 56789");
  await p.fill("#lgName", "S");
  await p.click('[data-act="login"]');
  await p.waitForTimeout(300);
  await p.fill("#obName", "Liri");
  await p.click('[data-age="8"]');
  await p.click('[data-b="combined"]');
  for (let i = 0; i < 8; i++) {
    const n = await p.$('[data-ob="next"]');
    if (!n) break;
    await n.click();
    await p.waitForTimeout(150);
  }
  await p.evaluate(() => {
    S.guide = { on: false };
    ui.guide = null;
    document.getElementById("guide")?.remove();
    ui.sopen = "voice";
    ui.sheet = { mode: "settings" };
  });
  const opened = await p.evaluate(() => {
    try {
      openSheet({ mode: "settings" });
    } catch (e) {
      return String(e);
    }
    return "ok";
  });
  await p.waitForTimeout(400);
  const opts = await p.$$eval("#voxVoice option", (o) => o.map((x) => x.textContent));
  check(
    "only English voices listed, Indian English first",
    opts.length === 3 && /Neerja|Ravi/.test(opts[0]),
    opts.concat(opened),
  );
  check("gender shown", opts.some((t) => /female/.test(t)) && opts.some((t) => /male/.test(t) && !/female/.test(t)));
  await p.selectOption("#voxVoice", "ravi");
  await p.selectOption("#voxSpeed", "1");
  await p.selectOption("#voxPitch", "0.8");
  await p.waitForTimeout(100);
  const u = await p.evaluate(() => window.__u.pop());
  check(
    "preview uses the new voice, speed and pitch",
    u && u.v === "en-IN" && u.r === 1 && Math.abs(u.pi - 0.8) < 0.01,
    u,
  );
  const saved = await p.evaluate(() => [S.voiceName, S.voiceRate, S.voicePitch]);
  check("saved", saved.join() === "ravi,1,0.8", saved);
  check("no page errors", !errs.length, errs);
  out.forEach((o) => console.log((o.ok ? "ok   " : "FAIL ") + o.name + (o.ok ? "" : " " + JSON.stringify(o.extra))));
  await p.screenshot({ path: process.env.TMPDIR ? process.env.TMPDIR + "/voice.png" : "/tmp/voice.png" });
  await b.close();
  process.exit(out.every((o) => o.ok) ? 0 : 1);
})();
