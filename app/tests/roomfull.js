/* A phone with no room left, and internet that keeps failing. What is done still shows and is kept as long as there is any way
   to keep it; the app says so when there is none; nothing saved before is lost; and once there is room, or the internet is back,
   everything is saved by itself.   node roomfull.js <app url> */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
(async () => {
  const b = await chromium.launch(),
    p = await b.newPage({ viewport: { width: 400, height: 860 } }),
    bad = [];
  p.on("pageerror", (e) => bad.push("page error " + e.message.slice(0, 200)));
  await p.route(
    (u) => u.hostname !== "127.0.0.1",
    (r) => r.abort(),
  );
  const ready = () => p.waitForFunction("typeof S !== 'undefined' && DATA?.units");
  await p.goto(URL);
  await ready();
  await p.evaluate(() => {
    lsSet("dk-acct", "t");
    ACC = "t";
    S = {
      ...fresh(),
      board: "combined",
      subjects: ["sci"],
      levels: { sci: 3 },
      child: "Anu",
      setup: true,
      start: today,
    };
    Object.assign(S, { guide: { on: false }, welcomed: 1 });
    S.todos = [{ id: "one", title: "before the phone was full", made: today }];
    commit();
  });
  await p.waitForTimeout(1200);
  // the phone fills up to the last letter
  const filled = await p.evaluate(() => {
    let size = 1 << 20,
      n = 0;
    while (size >= 1) {
      try {
        localStorage.setItem("zz" + n, "x".repeat(size));
        n++;
      } catch (e) {
        size = Math.floor(size / 2);
      }
    }
    return n;
  });
  if (!filled) bad.push("the phone could not be filled");
  await p.evaluate(() => {
    S.todos.push({ id: "two", title: "done while the phone was full ".repeat(400), made: today });
    commit();
  });
  await p.waitForTimeout(1500);
  const full = await p.evaluate(() => ({
    here: S.todos.length,
    kept: JSON.parse(lsGet("dk-state-t") || "{}").todos?.length || 0,
    says: document.body.innerText.match(/[^\n]*(no room|storage|space|is full)[^\n]*/i)?.[0] || "",
  }));
  if (full.here !== 2) bad.push("what was just done went from the screen");
  if (!full.kept) bad.push("what was saved before the phone was full is gone");
  if (full.kept < 2 && !full.says) bad.push("the last work could not be kept, and the app does not say so");
  console.log(
    `roomfull: ${full.kept} of 2 kept on the full phone${full.says ? `, and it says “${full.says.slice(0, 90)}”` : ""}`,
  );
  // room again: saved by itself, and there after opening again
  await p.evaluate(() => {
    Object.keys(localStorage)
      .filter((k) => k.startsWith("zz"))
      .forEach((k) => localStorage.removeItem(k));
    commit();
  });
  await p.waitForTimeout(1500);
  await p.reload();
  await ready();
  const after = await p.evaluate("S.todos?.map((t) => t.id).join()");
  if (after !== "one,two") bad.push("with room again and the app opened again there is only: " + after);
  // the internet comes and goes while the family works
  for (let i = 0; i < 6; i++) {
    await p.context().setOffline(i % 2 === 0);
    await p.evaluate((i) => {
      S.todos.push({ id: "n" + i, title: "to-do " + i, made: today });
      commit();
    }, i);
    await p.waitForTimeout(250);
  }
  await p.context().setOffline(false);
  await p.waitForTimeout(800);
  await p.reload();
  await ready();
  const n = await p.evaluate("S.todos.length");
  if (n !== 8) bad.push(`after the internet came and went ${n} of 8 to-dos are left`);
  await b.close();
  console.log(bad.length ? "roomfull FAIL\n" + bad.join("\n") : "roomfull ok");
  process.exit(bad.length ? 1 : 0);
})();
