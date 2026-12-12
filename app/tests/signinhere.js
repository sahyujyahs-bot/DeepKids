/* A family trying the app (not signed in) taps "Sign in with Google" and goes straight to Google, not to the welcome
   screen; coming back signed in, they are on the screen they left. */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    bad = [];
  const p = await b.newPage({ viewport: { width: 400, height: 900 } });
  p.on("pageerror", (e) => bad.push("page error: " + e.message.slice(0, 160)));
  await p.addInitScript(
    (state) => {
      if (sessionStorage.getItem("dk-t")) return;
      sessionStorage.setItem("dk-t", "1");
      localStorage.setItem("dk-acct", "919876543210");
      localStorage.setItem("dk-state-919876543210", JSON.stringify(state));
    },
    {
      setup: true,
      board: "combined",
      boards: [],
      child: "B",
      age: 8,
      subjects: ["sci"],
      levels: { sci: 3 },
      picked: { sci: 1 },
    },
  );
  await p.goto(URL);
  await p.waitForFunction("typeof S !== 'undefined' && S && S.setup", null, { timeout: 15000 });
  await p.evaluate(() => {
    S.guide = { on: false };
    document.getElementById("guide")?.remove();
    window.__calls = [];
    window.DK_PLATFORM = {
      guest: true,
      plus: () => ({ on: false }),
      guestLeft: () => 2,
      signIn: async () => window.__calls.push("signIn"),
      signOut: async () => window.__calls.push("signOut"),
    };
    ui.prof = "sub";
    openSheet({ mode: "profile" });
  });
  await p.waitForSelector('[data-act="signin"]');
  await p.click('[data-act="signin"]');
  const calls = await p.evaluate("window.__calls");
  if (calls.join() !== "signIn") bad.push("the button did not go straight to Google sign-in: " + calls);
  // back from Google, signed in
  await p.evaluate(() => {
    sheet.close?.();
    ui.sheet = null;
    ui.prof = "";
    tab = "today";
    window.DK_PLATFORM = { guest: false, plus: () => ({ on: true }) };
    signInReturn();
  });
  const at = await p.evaluate("({ mode: ui.sheet?.mode, prof: ui.prof })");
  if (at.mode !== "profile" || at.prof !== "sub")
    bad.push("after signing in they are not back on Subscription: " + JSON.stringify(at));
  await b.close();
  console.log(bad.length ? "signinhere FAIL\n" + bad.join("\n") : "signinhere ok");
  process.exit(bad.length ? 1 : 0);
})();
