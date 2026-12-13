/* Profile > Subscription, in every state a family can be in: what plan they are on, whether auto-pay is on, what the
   buttons say, and where the cancel button is. Nothing says "free week" or "free membership". */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
const PRICES = [
  { months: 1, inr: 299 },
  { months: 12, inr: 2999 },
];
const day = (n) => new Date(Date.now() + n * 864e5).toISOString();
const STATES = {
  "nothing, trial over": {
    plus: {},
    want: ["Your free trial period has ended", "Auto-pay: off"],
    buttons: ["Subscribe"],
    cancel: false,
  },
  "in the trial": {
    plus: { trial: day(3.5) },
    want: ["Free trial period: day 4 of 7", "not on a monthly or yearly plan"],
    buttons: ["Subscribe"],
    cancel: false,
  },
  "free time on the account, no payment": {
    plus: { until: day(19) },
    want: ["Free trial period ends on"],
    buttons: ["Subscribe"],
    cancel: false,
  },
  "auto-pay started, not finished": {
    plus: { subscription: { status: "created", months: 1, inr: 299, current_end: null } },
    want: ["Auto-pay: not finished"],
    buttons: ["Subscribe"],
    cancel: "Cancel the auto-pay set-up",
  },
  "on the monthly plan": {
    plus: { subscription: { status: "active", months: 1, inr: 299, current_end: day(20) } },
    want: ["Monthly plan", "Auto-pay: on", "Your plan"],
    buttons: ["Renew for a year"],
    gone: ["Renew next month"],
    cancel: "Cancel subscription",
  },
  "on the yearly plan": {
    plus: { subscription: { status: "active", months: 12, inr: 2999, current_end: day(200) } },
    want: ["Yearly plan", "Auto-pay: on", "Your plan"],
    buttons: [],
    gone: ["Renew next month", "Renew for a year"],
    cancel: "Cancel subscription",
  },
  "auto-pay set up during the trial": {
    plus: { trial: day(3.5), subscription: { status: "authenticated", months: 1, inr: 299, current_end: null } },
    want: ["Free trial period: day 4 of 7", "Auto-pay: on", "first charge comes when your free trial period ends"],
    buttons: ["Renew for a year"],
    cancel: "Cancel subscription",
  },
  "waiting for the bank": {
    plus: { subscription: { status: "pending", months: 1, inr: 299, current_end: day(2) } },
    want: ["Auto-pay: waiting for your bank"],
    buttons: [],
    cancel: "Cancel subscription",
  },
  "paid member, plan ended": {
    plus: {
      until: day(10),
      history: [{ kind: "member", months: 1, amount: 29900, paid_at: day(-20) }],
      subscription: { status: "cancelled", months: 1, inr: 299, current_end: day(10) },
    },
    want: ["Member until", "Auto-pay: off"],
    buttons: ["Subscribe"],
    cancel: false,
  },
  "payment failed, plan halted": {
    plus: { subscription: { status: "halted", months: 1, inr: 299, current_end: day(-3) } },
    want: ["Your free trial period has ended", "Auto-pay: off"],
    buttons: ["Subscribe"],
    cancel: false,
  },
  "monthly plan cancelled, running out": {
    plus: { subscription: { status: "active", months: 1, inr: 299, current_end: day(20), cancel_at_period_end: true } },
    want: ["Ends on", "Auto-pay: off"],
    buttons: ["Renew next month", "Renew for a year"],
    cancel: false,
  },
};
(async () => {
  const b = await chromium.launch(),
    bad = [];
  const p = await b.newPage({ viewport: { width: 400, height: 1000 } });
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
  await p.evaluate("S.guide = { on: false }; document.getElementById('guide')?.remove()");
  for (const [name, X] of Object.entries(STATES)) {
    await p.evaluate(
      ([plus, prices]) => {
        window.__cancelled = 0;
        window.confirm = () => true;
        window.DK_PLATFORM = {
          plus: () => ({ loaded: true, credits: 0, history: [], prices, packs: [], until: null, trial: null, ...plus }),
          user: () => ({ email: "me@example.com" }),
          subscribe: async () => true,
          switchPlan: async () => true,
          cancelSubscription: async () => (window.__cancelled++, true),
        };
        ui.prof = "sub";
        openSheet({ mode: "profile" });
      },
      [X.plus, PRICES],
    );
    await p.waitForSelector("#main, #sheetBody");
    const txt = await p.evaluate(
      () => (document.querySelector("#sheet[open] #sheetBody") || document.querySelector("#main")).innerText,
    );
    X.want.forEach((w) => txt.includes(w) || bad.push(`${name}: the page does not say "${w}"`));
    (X.gone || []).forEach((w) => txt.includes(w) && bad.push(`${name}: the page should not say "${w}"`));
    if (!txt.includes("me@example.com")) bad.push(`${name}: it does not say which account this is`);
    if (/free week|free membership/i.test(txt)) bad.push(`${name}: still says "free week" or "free membership"`);
    const labels = await p.evaluate(() =>
      [...document.querySelectorAll("[data-act=subscribe],[data-act=switchplan]")].map((e) => e.innerText.trim()),
    );
    X.buttons.forEach((w) => labels.includes(w) || bad.push(`${name}: no "${w}" button (saw ${labels})`));
    const cancel = await p.evaluate(() => document.querySelector("[data-act=cancelsub]")?.innerText.trim() || "");
    if (X.cancel ? cancel !== X.cancel : cancel)
      bad.push(`${name}: cancel button is "${cancel}", expected "${X.cancel || "none"}"`);
    if (X.cancel) {
      await p
        .evaluate("document.querySelector('[data-act=cancelsub]').click()")
        .catch(() => bad.push(`${name}: the cancel button went away when tapped`));
      await p.waitForTimeout(150);
      if ((await p.evaluate("window.__cancelled")) !== 1) bad.push(`${name}: the cancel button did not cancel`);
    }
  }
  // tapping one Subscribe: only that plan says "Opening…" and both wait, while the payment window opens
  await p.evaluate(
    ([prices]) => {
      window.DK_PLATFORM = {
        plus: () => ({ loaded: true, credits: 0, history: [], prices, packs: [], until: null, trial: null }),
        user: () => ({ email: "me@example.com" }),
        subscribe: () => new Promise(() => {}),
      };
      ui.prof = "sub";
      openSheet({ mode: "profile" });
    },
    [PRICES],
  );
  await p.evaluate("document.querySelector('[data-act=subscribe][data-m=\"12\"]').click()");
  const busyLabels = await p.evaluate(() =>
    [...document.querySelectorAll("[data-act=subscribe]")].map((e) => e.innerText.trim() + (e.disabled ? "*" : "")),
  );
  if (busyLabels.join("|") !== "Subscribe*|Opening…*")
    bad.push("billing: the buttons while opening should read Subscribe*|Opening…*, saw " + busyLabels.join("|"));
  // someone who has not signed in sees the plans and prices, and signs in on the spot
  await p.evaluate(() => {
    ui.plans = undefined;
    window.DK_PLATFORM = {
      guest: true,
      plus: () => ({ on: false }),
      guestLeft: () => 2,
      plans: async () => ({
        prices: [
          { months: 1, inr: 299 },
          { months: 12, inr: 2999 },
        ],
        packs: [],
        trial_days: 7,
      }),
      signIn: async () => {},
    };
    ui.prof = "sub";
    openSheet({ mode: "profile" });
  });
  await p
    .waitForFunction("document.body.innerText.includes('₹2,999')", null, { timeout: 5000 })
    .catch(() => bad.push("signed out: the prices are not shown"));
  const t = await p.evaluate("document.body.innerText");
  if (process.env.DBG) console.log(t.slice(0, 900));
  if (!t.includes("₹299") || !t.includes("first 7 days")) bad.push("signed out: plan details are missing");
  if (!(await p.$("[data-act=signin]"))) bad.push("signed out: no sign-in button");
  if (/free week|free membership/i.test(t)) bad.push("signed out: still says free week or free membership");
  await b.close();
  console.log(bad.length ? "subscription FAIL\n" + bad.join("\n") : "subscription ok");
  process.exit(bad.length ? 1 : 0);
})();
