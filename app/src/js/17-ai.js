/* what to tell the parent when a call to Claude fails */
const aiError = (e, hint = "") =>
  ({
    not_granted: "Claude wasn't allowed for this page, so we can't sort it." + (hint ? " " + hint : ""),
    rate_limited: "Too many requests just now. Try again in a minute.",
    image_rejected: "That photo couldn't be read. Try a different one.",
    invalid_json: "We couldn't read the answer. Try again.",
    images_unavailable: "Photos can't be sent from this view. Type it instead.",
    needs_plan: "You're out of AI credits. Top up to keep going.",
  })[e?.code] || "Something went wrong. Try again.";
/* Membership (a free week, then a subscription that renews by itself, like Netflix) and the AI credits that the features using
   AI spend. Settings → Plan and subscription is where a family sees its plan, pays, cancels and reads its payments. */
const rupees = (paise) => "₹" + (paise / 100).toLocaleString("en-IN");
const dayOf = (t) => fmt(iso(new Date(t)));
const planName = (months) => (months === 1 ? "Monthly" : months === 12 ? "Yearly" : months + " months");
// what a subscription costs, in a few words: "₹299 a month"
const priceSay = (sub) => (sub.inr ? `${rupees(sub.inr * 100)} ${sub.months === 12 ? "a year" : "a month"}` : "");
// one plan and its price, as a line: "Yearly · ₹2,999 (₹250 a month)"
const planLine = (p) =>
  `<span class="sm"><b>${planName(p.months)}</b> · ${rupees(p.inr * 100)}${p.months > 1 ? ` <span class="xs muted">(${rupees(Math.round(p.inr / p.months) * 100)} a month)</span>` : ""}</span>`;
// what the button says to keep a plan going: "Renew next month", "Renew for a year"
const renewLabel = (p) =>
  p.months === 1 ? "Renew next month" : p.months === 12 ? "Renew for a year" : `Renew for ${p.months} months`;
// auto-pay in plain words, from the subscription row: on, waiting, not finished, ending or off
function autoPaySay(sub) {
  if (!sub) return "off. Nothing is set up.";
  const end = sub.current_end ? dayOf(sub.current_end) : "";
  if (sub.status === "created")
    return "not finished. You started setting it up and it was not completed. Nothing is charged except the ₹5 set-up, which is refunded. You can cancel it here.";
  if (sub.status === "pending") return "waiting for your bank to confirm.";
  if (["active", "authenticated"].includes(sub.status))
    return sub.cancel_at_period_end
      ? `off. Your plan ends on ${end}.`
      : `on${sub.inr ? ` · ${priceSay(sub)}` : ""}. ${end ? `Next charge on ${end}.` : "The first charge comes when your free trial period ends."}`;
  return "off. Your last plan has ended.";
}
// someone trying the app has no account: the plans and prices come from the server's public list, once, and the page is drawn again
function guestPlans() {
  if (ui.plans === undefined && window.DK_PLATFORM?.plans) {
    ui.plans = null;
    window.DK_PLATFORM.plans().then(
      (j) => {
        ui.plans = j && Array.isArray(j.prices) ? j : false;
        if (ui.sheet?.mode === "profile") renderSheet();
      },
      () => (ui.plans = false),
    );
  }
  const J = ui.plans;
  return J?.prices?.length
    ? `<div class="col" style="gap:8px">${J.prices.map((p) => `<div class="row" style="justify-content:space-between">${planLine(p)}</div>`).join("")}</div><p class="xs muted">${J.trial_days ? `The first ${J.trial_days} days are free. ` : ""}Nothing is charged until the free trial period ends.</p>`
    : "";
}
// the family's plan in plain words: which day of the free week, when it ends, what is paid and when it renews
function planSay(P) {
  const sub = P.subscription,
    now = Date.now(),
    left = P.trial ? Math.ceil((new Date(P.trial) - now) / 864e5) : 0,
    day = Math.min(7, Math.max(1, 8 - left)),
    live = sub && ["active", "authenticated", "pending"].includes(sub.status),
    price = sub?.inr ? ` · ${priceSay(sub)}` : "";
  if (live && sub.cancel_at_period_end)
    return `Ends on ${dayOf(P.until || sub.current_end)}. You keep everything until then`;
  if (live && sub.status === "active")
    return `${planName(sub.months)} plan${price}. Renews on ${dayOf(sub.current_end)}`;
  // a plan switched to: it waits for the day the old one ends
  if (live && sub.status === "authenticated" && sub.current_end)
    return `${planName(sub.months)} plan${price} starts on ${dayOf(sub.current_end)}`;
  if (live && left > 0)
    return `Free trial period: day ${day} of 7. Ends on ${dayOf(P.trial)}. Then ${sub.inr ? rupees(sub.inr * 100) : "your plan"} starts`;
  if (left > 0) return `Free trial period: day ${day} of 7. Ends on ${dayOf(P.trial)}`;
  // a date on the account with no payment behind it is free time (the trial, or time given to the account)
  if (P.until && new Date(P.until) > now)
    return (P.history || []).some((h) => h.kind !== "ai")
      ? `Member until ${dayOf(P.until)}. Subscribe to continue after that`
      : `Free trial period ends on ${dayOf(P.until)}. Subscribe to continue after that`;
  return "Your free trial period has ended. Subscribe to continue";
}
function billingView() {
  setSheetTitle("Plan and subscription");
  return billingBody();
}
const subGoesOn = () => {
  const sub = window.DK_PLATFORM?.plus?.()?.subscription;
  return ["active", "authenticated", "pending"].includes(sub?.status) && !sub.cancel_at_period_end;
};
// the whole plan, shown where it is wanted (Profile > Subscription): the free week, the plans with prices, credits, payments
function billingBody() {
  const P = window.DK_PLATFORM?.plus?.();
  // someone trying it out has no plan yet: say what comes next, and where the plans and prices appear
  if (window.DK_PLATFORM?.guest)
    return `<section class="card col"><b class="heading">Membership</b><p class="sm muted">Signing in starts your free trial period. After it you choose a monthly or yearly plan that renews by itself, and you can cancel any time.</p>${guestPlans()}<button class="btn sm self-start" data-act="signin">Sign in with Google</button></section>`;
  if (!P?.loaded) return `<p class="sm">Plans open soon.</p>`;
  const sub = P.subscription,
    live = sub && ["active", "authenticated", "pending"].includes(sub.status),
    ending = live && sub.cancel_at_period_end,
    // an auto-pay that was started but not finished ("created") can be cancelled too
    cancellable =
      sub && ["active", "authenticated", "pending", "created"].includes(sub.status) && !sub.cancel_at_period_end,
    busy = ui.bill?.busy,
    planRow = (p, act, label) =>
      `<div class="row" style="justify-content:space-between">${planLine(p)}<button class="btn sm" data-act="${act}" data-m="${p.months}" ${busy ? "disabled" : ""}>${busy && ui.bill.m === p.months ? "Opening…" : label}</button></div>`,
    plans = P.prices.map((p) => planRow(p, "subscribe", ending ? renewLabel(p) : "Subscribe")).join(""),
    longer = live && !ending ? P.prices.filter((p) => p.months > sub.months) : [],
    switches = longer.map((p) => planRow(p, "switchplan", renewLabel(p))).join(""),
    now = live && !ending ? P.prices.find((p) => p.months === sub.months) : null,
    // a subscription started now is charged only when the free time ends; today Razorpay takes ₹5 to set up auto-pay and gives it back
    free = Math.max(Date.parse(P.trial) || 0, Date.parse(P.until) || 0),
    chargeNote =
      !live || ending
        ? free > Date.now() + 30 * 60000
          ? `<p class="sm">₹5 now sets up auto-pay and is refunded. The full price is charged on ${dayOf(free)}, when your free time ends.</p>`
          : ""
        : "";
  const hist = (P.history || [])
    .map(
      (h) =>
        `<div class="row" style="justify-content:space-between"><span class="xs">${dayOf(h.paid_at)} · ${h.kind === "ai" ? `${h.credits} AI credits` : h.kind === "tutor" ? `${h.credits} AI Tutor credits` : h.months === 12 ? "Yearly membership" : "Monthly membership"}</span><span class="xs">${rupees(h.amount)}</span></div>`,
    )
    .join("");
  const email = window.DK_PLATFORM?.user?.()?.email;
  return `<section class="card"><span class="eyebrow">Your plan${email ? ` · signed in as ${esc(email)}` : ""}</span><b class="subtitle">${esc(planSay(P))}</b>
    ${live ? "" : `<p class="sm">You are not on a monthly or yearly plan yet. Nothing is charged until you subscribe.</p>`}
    <p class="sm"><b>Auto-pay:</b> ${esc(autoPaySay(sub))}</p>
    ${now ? `<div class="row" style="justify-content:space-between">${planLine(now)}<span class="pill completed">Your plan${sub.current_end ? ` · renews on ${dayOf(sub.current_end)}` : ""}</span></div>` : ""}
    ${cancellable ? `<button class="btn line sm self-start" data-act="cancelsub" ${busy ? "disabled" : ""}>${live ? "Cancel subscription" : "Cancel the auto-pay set-up"}</button>` : ""}
    ${switches ? `<div class="col" style="gap:8px">${switches}</div><p class="xs muted">Nothing extra is charged today. You confirm auto-pay once more (₹5, refunded), and the new plan starts on ${dayOf(sub.current_end || P.trial)}, when your ${sub.current_end ? "current period" : "free trial period"} ends. Until then you keep your current plan.</p>` : ""}
    ${live && !ending ? "" : `${chargeNote}<div class="col" style="gap:8px">${plans || `<p class="sm">Plans open soon.</p>`}</div>`}
    <p class="xs muted">${cancellable ? "A subscription renews by itself until you cancel it here, any time, and you keep what you paid for until the period ends." : "A subscription renews by itself (card or UPI AutoPay) and you can cancel it here, any time."} Payments are taken by Razorpay. <a href="/terms.html" target="_blank" rel="noopener">Terms</a> · <a href="/privacy.html" target="_blank" rel="noopener">Privacy</a></p>${ui.bill?.err ? `<p class="sm err">${esc(ui.bill.err)}</p>` : ""}</section>
  <section class="card"><span class="eyebrow">AI credits · for everyday help</span><b class="subtitle">${P.credits > 0 ? `${P.credits} left` : "None yet"}</b><p class="xs muted">For clearing doubts with IAm, checking notes and photos of work, and the like. The lessons, plans and worksheets never need credits. A short answer takes one credit, a long one a few.</p><button class="btn soft sm self-start" data-act="plus" data-r="chat">Top up AI credits</button></section>
  ${tutorCard(P)}
  <section class="card"><span class="eyebrow">Where your credits went · last 30 days</span>${usageBody()}</section>
  ${hist ? `<section class="card"><span class="eyebrow">Payments</span><div class="col" style="gap:6px">${hist}</div></section>` : ""}`;
}
// the phone's voice: pitch and speed are set here; which voice speaks is chosen in the phone's own settings
function phoneVoiceTune() {
  return `${[
    ["Pitch", "tutPitch", 0.5, 1.5, voxPitch()],
    ["Speed", "tutRate", 0.5, 1.3, voxRate()],
  ]
    .map(
      ([name, id, lo, hi, now]) =>
        `<label class="morow"><span>${name}</span><input type="range" id="${id}" min="${lo}" max="${hi}" step="0.05" value="${now}"><b>${now.toFixed(2)}</b></label>`,
    )
    .join("")}
    <p class="xs muted">To change the voice itself, a man's or a woman's, open your phone's Settings, search "text-to-speech", and pick a voice for English (India) under the engine's gear icon.</p>`;
}
// IAm teaching a whole unit by talking has its own credits; here is what is left, how he sounds now, and the one top-up
function tutorCard(P) {
  return `<section class="card"><span class="eyebrow">AI Tutor credits · IAm teaching a unit</span><b class="subtitle">${P.tutorCredits > 0 ? `${P.tutorCredits} left` : "None yet"}</b><p class="xs muted">When IAm teaches a whole unit by talking, he thinks, answers and speaks. This uses its own credits, apart from the ones above.</p>
    <p class="sm">His voice now: <b>${S.tutorPhone ? "the phone's voice" : "IAm's deep voice"}</b></p>
    <div class="row wrap"><button class="btn accent" data-act="tutorup" ${ui.bill?.busy ? "disabled" : ""}>Top up AI Tutor credits</button><button class="btn line" data-act="profile" data-p="voice">Change voice</button></div></section>`;
}
// Profile → Voice: how IAm sounds when he teaches, hear each, see what a unit costs, and read-aloud
function voiceBody() {
  const P = window.DK_PLATFORM?.plus?.() || {},
    first = P.tutorPacks?.[0],
    rs = (v) => (first ? ` (about ₹${Math.round((TUT_UNIT_CREDITS[v] * first.inr) / first.credits)})` : ""),
    opt = (v, title, blurb) =>
      `<section class="card tutopt${!!S.tutorPhone === (v === "phone") ? " on" : ""}"><b class="heading">${title}</b><p class="xs muted">${blurb}</p><p class="sm">A whole unit takes about <b>${TUT_UNIT_CREDITS[v]} credits</b>${rs(v)}.</p>${v === "phone" ? phoneVoiceTune() : ""}${v === "iam" ? `<div class="row wrap">${TUT_STYLES.map((x) => `<button class="chip" data-act="tutstyle" data-s="${x.id}" aria-pressed="${tutStyle() === x}">${x.name}</button>`).join("")}</div><p class="xs muted">Tap one to hear it and choose it.</p>` : ""}<div class="row wrap"><button class="btn line sm" data-act="tutsample" data-v="${v}">▶ Hear it</button><button class="btn soft sm" data-act="tutchoose" data-v="${v}">${!!S.tutorPhone === (v === "phone") ? "Chosen ✓" : "Choose"}</button></div></section>`;
  return `<div class="setstack">${window.DK_PLATFORM ? `<section class="card"><span class="eyebrow">AI Tutor credits</span><b class="subtitle">${P.tutorCredits > 0 ? `${P.tutorCredits} left` : "None yet"}</b><p class="xs muted">IAm teaching a whole unit by talking uses these. Pick how he sounds below.</p><button class="btn accent self-start" data-act="tutorup" ${ui.bill?.busy ? "disabled" : ""}>Top up AI Tutor credits</button></section>` : ""}
    ${opt("phone", "The phone's voice", "IAm thinks and answers, and your phone's own voice reads it out. Cheapest.")}
    ${opt("iam", "IAm's deep voice", "The same, in IAm's own deep, steady voice. It costs more because the voice is made as he speaks. Only the words he says are sent to make the voice, with your child's first name when he greets them.")}
    <section class="card"><label class="zrow"><input type="checkbox" data-act="autoread" ${S.autoRead ? "checked" : ""}><span><b class="sm">Read each lesson step aloud</b><br><span class="xs muted">Or tap 🔊 on any screen to hear it</span></span></label></section></div>`;
}
// what the family's credits paid for, by lesson, by IAm chat and by everything else; only what and how much, never the words
function usageBody() {
  const rows = ui.usage;
  if (!rows) return `<button class="btn soft sm self-start" data-act="usage">Show where they went</button>`;
  if (rows === "err") return `<p class="sm">Couldn't load this just now. Try again in a moment.</p>`;
  if (!rows.length) return `<p class="sm muted">No AI used yet.</p>`;
  const by = {};
  for (const r of rows) {
    if (r.kind === "refused") continue; // cost nothing
    const k = r.kind === "tutor" ? r.place : r.kind,
      g = (by[k] ||= { kind: r.kind, place: r.place, credits: 0, n: 0 });
    g.credits += Number(r.credits);
    g.n++;
  }
  const name = (g) =>
      g.kind === "tutor"
        ? "IAm teaching: " + (DATA.units[g.place.slice(6)]?.title || "a lesson")
        : g.kind === "iam"
          ? "Chatting with IAm"
          : g.kind === "voice"
            ? "IAm's deep voice"
            : "Other AI helpers",
    one = (n) => Math.round(n * 10) / 10,
    tutorKind = (r) => r.kind === "tutor" || r.kind === "voice",
    sum = (f) => one(rows.filter(f).reduce((a, r) => a + Number(r.credits), 0)),
    total = `${sum(tutorKind)} AI Tutor credits and ${sum((r) => !tutorKind(r))} AI credits`;
  return `<b class="subtitle">${total} used</b><div class="col" style="gap:6px">${Object.values(by)
    .sort((a, b) => b.credits - a.credits)
    .map(
      (g) =>
        `<div class="row" style="justify-content:space-between"><span class="xs">${esc(name(g))} · ${g.n} ${g.kind === "voice" ? "sentences" : g.n > 1 ? "answers" : "answer"}</span><span class="xs"><b>${one(g.credits)}</b></span></div>`,
    )
    .join("")}</div>`;
}
const PAID_THANKS = "Payment received. Thank you!";
// what a parent is told when a payment did not finish. The bank can take the money before we hear of it, so never promise
// that nothing was charged
const payFailMsg = (e) =>
  e?.code === "paid_unconfirmed"
    ? "We're checking your payment. Wait a minute and open the app again. If it still doesn't show, email sahyujyahs@gmail.com."
    : "We didn't get a payment. If your bank shows one, we're checking it: open the app again in a few minutes.";
async function billingDo(fn, m, thanks) {
  ui.bill = { busy: true, m };
  renderSheet();
  let ok = false,
    err;
  try {
    ok = await fn();
  } catch (e) {
    err = e;
  }
  ui.bill = ok ? null : { err: payFailMsg(err) };
  if (ok) {
    sfx("win");
    if (thanks) toast(thanks);
  }
  render();
  if (ui.sheet) renderSheet();
}
// a call to AI that finds no credits left opens the top-up, so a parent is never left at a dead end
function needsCredits() {
  if (!ui.sheet || ui.sheet.mode !== "plus") openSheet({ mode: "plus", r: "chat" });
}
async function aiCheckPhoto(k, files) {
  if (!SAMPLE || !files.length) return;
  const [uk, wid] = k.split("#"),
    u = unitBy(uk),
    pw = u?.c?.p?.worksheets?.find((w) => w.id === wid);
  if (!pw) return;
  const qs = pw.sections
    .flatMap((s) => s[1])
    .map((it, i) => `${i + 1}. [${it.t}] ${it.p} — expected: ${keyText(it)}`)
    .join("\n");
  ui.aiws = { k, busy: true };
  renderSheet();
  // the photos are the child's work: they are kept in the gallery, whatever the check says
  const about = { k: uk, title: pw.title, kind: "worksheet" };
  Promise.all(files.map((f) => ASSETS && workAdd(f, about))).catch(() =>
    toast("Couldn't save the photo to the gallery."),
  );
  try {
    const r = await SAMPLE.json(
      `You are checking a child's worksheet (age ${S.age || 8}, ${SUBJ[u.subj]}, "${pw.title}"). The photo shows the child's handwritten answers on the printed sheet. For each question below, read what the child wrote or drew and judge it kindly and honestly against the expected answer. Open questions have no single right answer: judge whether the reasoning makes sense. Return JSON {"results":[{"n":1,"verdict":"right"|"partly"|"not yet"|"can't read","note":"one short, warm sentence for the parent"}],"summary":"two sentences for the parent: what the child understands and one thing to talk about"}.\n\nQuestions:\n${qs}`,
      { images: files, purpose: "Check the photo of your child's worksheet against our answers." },
    );
    S.checks = { ...S.checks, [k]: { d: today, res: r } };
    ui.aiws = null;
    save();
  } catch (e) {
    ui.aiws = { k, err: e.code === "cancelled" ? "" : e.message || "Couldn't check just now." };
  }
  renderSheet();
}
async function aiCheckDraw(k, id) {
  if (!SAMPLE) return;
  const c = document.querySelector(`canvas[data-pad="${k}|${id}"]`);
  if (!c) return;
  const u = unitBy(k.split("#")[0]),
    it = wsAsked(k, id);
  const blob = await new Promise((r) => c.toBlob(r, "image/png"));
  ui.aires = { ...(ui.aires || {}), [k + id]: "Checking…" };
  renderSheet();
  try {
    const r = await SAMPLE.json(
      `A child (age ${S.age || 8}) drew this for the task: "${it?.p || "a drawing"}" in a lesson on "${u?.title || ""}". Say kindly and honestly whether the drawing shows the idea, what is right in it, and one thing to add or fix. Return JSON {"verdict":"shows it"|"partly"|"not yet","note":"two short warm sentences"}.`,
      { images: [blob], purpose: "Check your child's drawing." },
    );
    delete ui.aires[k + id];
    const note = `${r.verdict === "shows it" ? "✓" : r.verdict === "partly" ? "◐" : "…"} ${r.note || ""}`;
    S.checks = { ...S.checks, [k + "|" + id]: { d: today, note } };
    save();
  } catch (e) {
    ui.aires[k + id] = e.code === "cancelled" ? "" : "Couldn't check just now.";
  }
  renderSheet();
}
/* every lesson step says where it comes from: the textbook (open it at these pages) or DeepKids (book closed) */
const PLUSR = {
  photo: "Reading photos and screenshots",
  chat: "Understanding longer messages",
  shelf: "Sorting your shelf from photos",
  test: "Entrance test papers",
  topic: "Exploring new topics",
};
// everything DeepKids Plus switches on, said once for the Plus page and for IAm
const PLUS_FEATS = [
  "🦁 Talk with IAm, the DeepKids Guru, about any page, card or question",
  "📷 Photos of finished work checked kindly, with what to fix and why",
  "📷 Send photos and screenshots of timetables, WhatsApp messages, notes and receipts; they go straight into your plan",
  "💬 Write the way you talk: long or mixed-up messages are understood",
  "🏷️ Photos of work are matched to the right chapter automatically",
  "📚 Shelf photos become a tagged home library, and your own books become lessons",
  "📝 Entrance test papers for any board and class",
  "🔎 Explore any new topic, with lesson plans written for you",
];
const plusList = () => `<ul class="pluslist">${PLUS_FEATS.map((f) => `<li>${f}</li>`).join("")}</ul>`;
const lockBtn = (r, cls, label) =>
  `<button class="${cls} locked" data-act="plus" data-r="${r}" aria-label="${esc(PLUSR[r])}: needs AI credits">${label}<span class="lk">🔒</span></button>`;
function plusView() {
  const r = ui.sheet?.r,
    pend = S.pendAI;
  setSheetTitle("AI credits");
  const waiting = !!S.plusWait,
    left = window.DK_PLATFORM?.plus?.()?.credits;
  return `<div class="exdone">${blob("var(--sun)", 6, "wow", "", 'width="76" height="76"')}<h2 class="heading">DeepKids AI</h2>${r ? `<p class="sm"><b>${esc(PLUSR[r] || "")}</b> needs AI credits.</p>` : ""}${left > 0 ? `<p class="sm">You have <b>${left}</b> AI credit${left > 1 ? "s" : ""} left.</p>` : ""}<p class="xs muted">The lessons, plans and worksheets never need credits. Only the AI helpers do, one credit each time.</p></div>
  ${plusList()}
  ${pend ? `<div class="ask"><span class="eyebrow">Your message is kept</span>“${esc(pend.text.slice(0, 160))}${pend.text.length > 160 ? "…" : ""}”<br><span class="xs muted">Once you have credits, we ask before reading it. No need to type it again.</span></div>` : ""}
  <div class="col" style="gap:10px;margin-top:12px"><button class="btn accent" data-act="plusgo" ${waiting && !window.DK_PLATFORM?.upgrade ? "disabled" : ""}>${waiting && !window.DK_PLATFORM?.upgrade ? "You're on the list ✓" : "Top up AI credits"}</button><button class="btn line sm" data-act="texit">Not now</button></div>
  ${waiting && !window.DK_PLATFORM?.upgrade ? `<p class="xs muted center">${window.DK_PLATFORM?.guest ? "Sign in with Google to top up AI credits." : "AI credits open soon. We'll let you know here as soon as they do."}</p>` : ""}`;
}
async function plusGo() {
  const P = window.DK_PLATFORM;
  if (P?.guest) {
    toast("Sign in with Google first, then you can top up AI credits.");
    return;
  }
  if (P?.upgrade) {
    let ok = false,
      err;
    try {
      ok = await P.upgrade({ kind: "ai" });
    } catch (e) {
      err = e;
    }
    if (ok) {
      await afterUpgrade();
      return;
    }
    toast(payFailMsg(err));
    return;
  }
  S.plusWait = S.plusWait || Date.now();
  sfx("ok");
  toast("You're on the list. Plus opens soon.");
  commit();
}
async function afterUpgrade() {
  try {
    SAMPLE = (await window.claude?.use?.("sample")) || null;
    const l = SAMPLE ? await SAMPLE.limits().catch(() => null) : null;
    IMGOK = !!l?.images;
  } catch (e) {}
  sfx("win");
  confetti();
  toast("AI credits added. Thank you!");
  if (document.getElementById("fxChat")?.open) fxChat("");
  if (ui.sheet) goBack();
  if (S.pendAI && SAMPLE) {
    // the message that waited: the Planner asks before a credit is spent on it
    tab = "week";
    ui.seg = { ...(ui.seg || {}), week: "days" };
    ui.addmode = "say";
  }
  commit();
}
/* a message the phone can't read well: too long, nothing found, or sentences that aren't plans */
// a message read on the phone, part by part: sentences, and "and her grandmother visits…" style second parts
// (not "Mondays and Wednesdays"); the child's name and "goes to" come off titles; rest and meals with no days
// are every day. Only the parts that give nothing go to AI.
const lifeName = () =>
  (S.child || "")
    .trim()
    .split(/\s+/)[0]
    .replace(/[^A-Za-z]/g, "");
// Text without the child's name, for the AI: every question to it passes through here on its way out (callAI in
// web/src/platform.js), so what a family types loses the name too. A short name, or one that is also a word of the lessons
// ("Sky"), goes only when written with its capital letter
function nameOut(text) {
  const full = (S.child || "").trim(),
    first = full.split(/\s+/)[0];
  if (first.length < 2) return text;
  const word = Object.values(DATA.units || {}).some((u) =>
      u.title.toLowerCase().split(/\W+/).includes(first.toLowerCase()),
    ),
    names = [...new Set([full, first])].map((n) => n.replace(/[.*+?^${}()|[\]\\]/g, "\\$&").replace(/\s+/g, "\\s+")),
    any = first.length > 3 && !word;
  return String(text).replace(
    new RegExp(`(?<![\\p{L}\\p{N}])(?:${names.join("|")})(?![\\p{L}\\p{N}])`, any ? "giu" : "gu"),
    "the child",
  );
}
// "She is interested in…", "loves…", "is into…": interests, kept per child, never on the calendar
const INTEREST =
  /\b(?:interested in|loves?|likes?|enjoys?|is into|really into|fascinated by|obsessed with|curious about|crazy about|mad about)\s+(.+)/i;
const SUBJW =
  /^(art|arts|craft|crafts|music|dance|science|chemistry|physics|biology|maths|math|history|geography|coding|reading|writing|stitching|sewing|cooking|baking|gardening|drawing|painting|singing|space|animals|plants|rocks|robots|chess|football|cricket|swimming|insects|birds|stories|poetry|languages)$/;
// one interest per comma or "and"; a short run of words with no commas splits too when each word is something the
// activity library knows ("stitching chemistry art")
// "to sing", "play badminton", "to draw": the activity, said as a thing ("Singing", "Badminton", "Drawing")
const ING = {
  sing: "Singing",
  dance: "Dancing",
  draw: "Drawing",
  paint: "Painting",
  read: "Reading",
  write: "Writing",
  cook: "Cooking",
  bake: "Baking",
  swim: "Swimming",
  stitch: "Stitching",
  sew: "Sewing",
  build: "Building",
  code: "Coding",
  garden: "Gardening",
  run: "Running",
  climb: "Climbing",
  act: "Acting",
  knit: "Knitting",
};
const asThing = (x) =>
  x
    .replace(/^to\s+/i, "")
    .replace(/^(?:play(?:ing)?|do(?:ing)?|learn(?:ing)?)\s+/i, "")
    .replace(/^(\w+)$/, (m, w) => ING[w.toLowerCase()] || m);
function interestsOf(t) {
  const L = t
    .replace(/[.!]+$/, "")
    .split(/,|\band\b|&|\//i)
    .map((x) => x.trim())
    .filter(Boolean);
  const known = (w) =>
    SUBJW.test(w) ||
    (DATA.life?.acts || []).some((a) => a.words.includes(w) || a.name.toLowerCase().split(/\W+/).includes(w));
  return L.map(asThing)
    .flatMap((x) => {
      const W = x.toLowerCase().split(/\s+/);
      return W.length > 1 && W.length <= 5 && W.every(known) ? W : [x];
    })
    .map((x) => x[0].toUpperCase() + x.slice(1));
}
const TITLEFILL =
  /\b(everyday|every day|daily|weekdays|weekends|only|on|at|from|to|a\.?m\.?|p\.?m\.?|in the (morning|evening|afternoon))\b/gi;
function readOnPhone(text) {
  const nm = lifeName(),
    who = `her|his|my|our|we|she|he|they|their|i|on|every${nm ? "|" + nm : ""}`,
    joiner = new RegExp(`\\s+(?:and|also|plus|then)\\s+(?=(?:${who})\\b)`, "i"),
    parts = text
      .replace(/\b([ap])\.m\./gi, "$1m")
      .split(/(?<=[.;!?\n])\s+|\n+/)
      .flatMap((t) => t.split(joiner))
      // spoken messages run on: a new idea starts at "she also likes…", "he has…" even with no "and" or full stop
      .flatMap((t) =>
        t.split(
          /\s+(?=(?:she|he|they|we|i)\s+(?:also\s+|really\s+)?(?:likes?|loves?|enjoys?|is|has|goes|attends|plays|wants|does)\b)/i,
        ),
      )
      .map((t) =>
        t
          .trim()
          // what people say before the point: "ok so", "um", "basically"
          .replace(/^(?:(?:ok(?:ay)?|so|um+|uh+|hmm+|well|basically|actually|like|also|and)[,\s]+)+/i, "")
          // "Liri goes to…", "She has…": the person at the start isn't part of the title
          .replace(
            /^(?:[A-Z][a-z]+(?:'s)?|she|he|they|we)\s+(?=(?:goes|go|has|have|attends|attend|does|will|is|are|learns|takes|plays|joins)\b)/i,
            "",
          )
          .replace(/^(?:goes to|go to|attends|takes|joins)\s+/i, "")
          // "everyday … only on weekdays": the narrower days win
          .replace(/\b(?:every ?day|daily)\b(?=.*\bonly\b.*\b(?:weekdays|weekends|mon|tue|wed|thu|fri|sat|sun))/i, ""),
      )
      .filter((t) => t.length > 2),
    items = [],
    asks = [],
    left = [],
    miss = [];
  parts.forEach((t) => {
    const I = t.match(INTEREST);
    if (I && !/\b\d|(mon|tue|wed|thu|fri|sat|sun)[a-z]*\b/i.test(t)) {
      interestsOf(I[1]).forEach((x) => items.push({ type: "interest", title: x, who: "kid", keep: true }));
      return;
    }
    const R = localParse(t);
    miss.push(...R.miss);
    if (!R.items.length) return R.miss.length || left.push(t);
    R.asks.forEach((a) => asks.push({ ...a, i: a.i + items.length }));
    items.push(...R.items);
  });
  const nameRe = nm ? new RegExp(`^${nm}('s)?\\s+`, "i") : null;
  for (let i = 0; i < items.length; i++) {
    const x = items[i];
    if (x.type === "interest" || x.id || ["off", "did"].includes(x.type)) continue;
    const was = x.title;
    x.title = x.title
      .replace(nameRe || /^\b$/, "")
      .replace(/^(goes to|go to|has|attends|does|will go to|is going to)\s+/i, "")
      .replace(TITLEFILL, "")
      // "art class art and crafts class": said twice, keep the fuller last one
      .replace(/^.*?\b(class|tuition|lesson|practice|coaching)\s+(?=.+\b\1\b)/i, "")
      .replace(/\b(?:on\s+)?(?:a\s+)?few days(?: a week)?\b|\b(?:once|twice|thrice) a week\b/gi, "")
      .replace(/\s+/g, " ")
      .trim();
    // "only on weekdays": a part that only changes the days of the thing before it
    if ((!x.title || /^(only|also|just|but)$/i.test(x.title)) && i > 0 && items[i - 1].type !== "interest") {
      if (x.days?.length) items[i - 1].days = x.days;
      if (x.start && !items[i - 1].start) [items[i - 1].start, items[i - 1].end] = [x.start, x.end];
      items.splice(i, 1);
      for (let k = asks.length - 1; k >= 0; k--) {
        if (asks[k].i === i) asks.splice(k, 1);
        else if (asks[k].i > i) asks[k].i--;
      }
      i--;
      continue;
    }
    x.title = x.title
      .replace(/\bfew\b/gi, "")
      .replace(/\s+/g, " ")
      .trim()
      .replace(/^./, (c) => c.toUpperCase());
    // its questions use the clean title too
    asks.forEach((a) => a.i === i && (a.q = a.q.split(was).join(x.title)));
    if ((x.type === "rest" || x.type === "meal") && !x.days?.length && !x.date) {
      x.days = [0, 1, 2, 3, 4, 5, 6];
      for (let k = asks.length - 1; k >= 0; k--)
        if (asks[k].i === i && /which days/i.test(asks[k].q)) asks.splice(k, 1);
    }
  }
  return { items, asks, left, miss };
}
function localDump(text) {
  const D_ = (ui.dump = ui.dump || {});
  const R = readOnPhone(text),
    hard = R.left.length > 0;
  if (hard) {
    S.pendAI = { text: R.left.join(". "), at: Date.now() };
    save();
  }
  D_.needAI = hard;
  D_.err = R.miss.length
    ? `${R.miss.join(" and ")} ${R.miss.length > 1 ? "are" : "is"} not in your plan, so there is nothing to change. Check the name under Plans added.`
    : "";
  if (!R.items.length) {
    D_.items = D_.items || null;
    sfx("tap");
    render();
    return;
  }
  D_.local = true;
  D_.items = [...(D_.items || []), ...R.items];
  const base = D_.items.length - R.items.length;
  D_.asks = [...(D_.asks || []), ...R.asks.map((a) => ({ ...a, i: a.i + base }))];
  D_.questions = D_.asks.map((a) => a.q);
  D_.err = "";
  clearIn("dumpText");
  sfx("ok");
  render();
}
const needAICard = (D_) =>
  S.pendAI && SAMPLE
    ? `<div class="needai"><div><b>Shall AI read this message?</b><p class="sm">“${esc(S.pendAI.text)}”</p><p class="xs muted">It waited for your credits. Reading it uses AI credits, usually one.</p></div><div class="row"><button class="btn sm" data-act="pendread" ${D_.busy ? "disabled" : ""}>Read it</button><button class="btn sm soft" data-act="penddrop">No, remove it</button></div></div>`
    : D_.needAI && !SAMPLE
      ? `<div class="needai"><span class="lk">🔒</span><div><b>${D_.items?.length ? "We read most of it. One part we couldn't:" : "We couldn't read this one:"}</b><p class="sm">“${esc(S.pendAI?.text || "")}”</p><p class="xs muted">Try it as a class, trip, rest time or to-do with a day or time ("Swimming Tue 5 pm"), or use Add by hand. AI can read anything. We keep this message, and ask before reading it once you have credits.</p></div><button class="btn sm soft" data-act="plus" data-r="chat">Get AI credits</button></div>`
      : "";
function dumpChat(D_) {
  const Q = D_.questions || [],
    C = D_.chat || [];
  if (!Q.length && !C.length) return "";
  return `<div class="chat">${C.map((c) => `<div class="bub cl">${esc(c.q)}</div><div class="bub me">${esc(c.a)}</div>`).join("")}${Q.map((q, i) => `<div class="bub cl">${esc(q)}</div><div class="qa"><input class="inp" id="qa-${i}" data-qa="${i}" placeholder="Type your answer" autocomplete="off"><button class="btn sm" data-act="qsend" ${D_.busy ? "disabled" : ""}>Send</button></div>`).join("")}${Q.length ? `<p class="xs muted">Skip any you'd rather not answer.</p>` : ""}</div>`;
}
function qSend() {
  const D_ = (ui.dump = ui.dump || {}),
    Q = D_.questions || [],
    ans = Q.map((q, i) => [q, (document.getElementById("qa-" + i)?.value || "").trim()]).filter(([, a]) => a);
  if (!ans.length) {
    toast("Type an answer first");
    return;
  }
  D_.chat = [...(D_.chat || []), ...ans.map(([q, a]) => ({ q, a }))];
  if (D_.local) {
    const left = [];
    (D_.asks || []).forEach((a, i) => {
      const v = (document.getElementById("qa-" + i)?.value || "").trim();
      if (!v) {
        left.push(a);
        return;
      }
      const it = D_.items[a.i];
      if (!it) return;
      if (a.need === "ampm") {
        if (/eve|night|pm|after/i.test(v)) {
          it.start = clock24(toMins(it.start) + 720);
          if (it.end) it.end = clock24((toMins(it.end) + 720) % 1440);
        }
      } else if (a.need === "days") {
        const d = recurring(v.includes("every") || dayNames(v).length > 1 ? v : "every " + v) || null,
          dt = d ? null : dateWords(v);
        if (d) {
          it.days = d;
          it.date = null;
        } else if (dt) {
          it.date = dt;
        } else left.push(a);
      } else if (a.need === "time") {
        const w = whenOf(/\d/.test(v) && !/at|from/.test(v) ? "at " + v : v);
        if (w.start) {
          it.start = w.start;
          it.end = w.end || clock24(toMins(w.start) + (w.dur || 60));
          const ap = ampmGuess(v, it);
          if (ap === "pm") {
            it.start = clock24(toMins(it.start) + 720);
            it.end = clock24(toMins(it.end) + 720);
          }
        } else left.push(a);
      }
    });
    D_.asks = left;
    D_.questions = left.map((a) => a.q);
    sfx("ok");
    render();
    return;
  }
  const ta = document.getElementById("dumpText");
  if (ta) {
    ta.value = ((ta.value || D_.text || "").trim() + "\n" + ans.map(([q, a]) => `${q} ${a}`).join("\n")).trim();
  }
  D_.questions = [];
  runDump();
}
const NOFILES = "Saving photos and files needs you to sign in with Google. You can do that any time from App settings.";
let SAMPLE = null,
  ASSETS = null,
  IMGOK = false;
// the talk with IAm, kept with the family so he carries on where they stopped (the last 40 lines)
const iamChat = () => (S.iamchat = (S.iamchat || []).slice(-40));
function fxChat(about, photo, at = null, think = "") {
  let d = document.getElementById("fxChat");
  if (!d) {
    d = document.createElement("dialog");
    d.id = "fxChat";
    d.className = "fxchat";
    document.body.appendChild(d);
    d.addEventListener("click", (e) => {
      if (e.target === d) d.close();
      const b = e.target.closest("[data-cx]");
      if (!b) return;
      if (b.dataset.cx === "x") d.close();
      if (b.dataset.cx === "mute") {
        S.tutorMute = !S.tutorMute;
        if (S.tutorMute) iamHush();
        save();
        iamMuteDraw(b);
      }
      if (b.dataset.cx === "plus") plusGo();
      if (b.dataset.cx === "send") fxSend();
      if (b.dataset.cx === "teach") {
        d.close();
        fxTutor(FXU, fxHere());
      }
      if (b.dataset.cx === "pic") d.querySelector("input[type=file]").click();
      if (b.dataset.cx === "q") {
        d.querySelector("textarea").value = b.dataset.q;
        fxSend();
      }
    });
    d.addEventListener("keydown", (e) => {
      if (e.key === "Enter" && !e.shiftKey && e.target.tagName === "TEXTAREA") {
        e.preventDefault();
        fxSend();
      }
    });
  }
  if (!fxAIOn()) {
    d.innerHTML = `<div class="fxcbox"><div class="fxchead">${iamFace("big")}<b>IAm</b><span class="fxsm">Uses AI credits</span><button class="fxx" data-cx="x" aria-label="Close">✕</button></div>
      <div class="fxmsgs">${iamFace("hero")}<p class="fxm ai">I am IAm. I can talk with you about any page, card or question once you have AI credits. Here is everything they open up:</p>${plusList()}
      <button class="btn accent" data-cx="plus">Get DeepKids Plus</button><button class="btn line sm" data-cx="x">Not now</button></div></div>`;
    if (!d.open) iamOpen(d);
    return;
  }
  d.dataset.about = about || "";
  d.dataset.think = think;
  const C = iamChat();
  if (think) ui.chatFrom = Date.now(); // a big question starts a talk of its own; what was said before stays above it
  d.dataset.where = at?.where || "";
  const u = FXU && document.getElementById("fxDlg")?.open ? FXU : null;
  d.innerHTML = `<div class="fxcbox"><div class="fxchead">${iamFace("big")}<b>IAm</b><span class="tutcr xs muted"></span><button class="fxx" data-cx="mute"></button><button class="fxx" data-cx="x" aria-label="Close">✕</button></div><p class="iamchap xs muted" hidden></p>
    <div class="fxmsgs">${C.map((m) => `<p class="fxm ${m.r}">${esc(m.t)}</p>`).join("")}${ui.chatted ? "" : `${iamFace("hero")}<p class="fxm ai">I am IAm. ${at ? `I can see you're on ${esc(at.where)}. Ask me about it, or anything at all.` : `Ask me anything: why the sky is blue, what a word means, how to explain this card to your child. ${about ? "I can see the card you're on." : ""}`}</p>${at ? `<div class="iamasks">${u && fxTutorOn() ? `<button class="chip" data-cx="teach">${fxHere() ? `Teach me “${esc(fxHere().title)}”` : tutSt().units[u.id]?.ts ? "Continue teaching this unit" : "Start teaching this unit"}</button>` : ""}${IAM_ASKS[at.kind].map((q) => `<button class="chip" data-cx="q" data-q="${esc(q)}">${esc(q)}</button>`).join("")}</div>` : ""}`}</div>
    <div class="fxcin"><button class="fxb" data-cx="pic" aria-label="Add a photo">📷</button><textarea rows="2" placeholder="${photo ? "Add a photo of the finished worksheet, then tap Send" : "Type a question…"}"></textarea><button class="fxb" data-cx="send">Send</button><input type="file" accept="image/*" capture="environment" hidden></div></div>`;
  d.querySelector("input[type=file]").onchange = (e) => {
    d._pic = e.target.files[0] || null;
    if (d._pic) toast("Photo added");
  };
  iamMuteDraw(d.querySelector('[data-cx="mute"]'));
  iamChapter(d, u && FXSI >= 0 ? FXALL.sections[FXSI]?.title : "");
  d._from = window.DK_PLATFORM?.plus?.().credits;
  fxChatCredits(d);
  if (!d.open) iamOpen(d);
  d.querySelector(".fxmsgs").scrollTop = 1e9; // the newest line, below what was said before
  d.querySelector("textarea").focus();
  if (photo) d.querySelector("input[type=file]").click();
  if (think) {
    d.querySelector("textarea").value = `Let's think it through: ${think}`;
    fxSend();
  }
}
// how IAm thinks and talks, from app/content/PHILOSOPHY.md and WRITING.md, so he speaks the same language as the lessons
const IAM_VOICE = `How you think and speak, always:
- Everything is conscious. Everything comes from consciousness, down to the particles. Say this as plain fact, then give the other view fairly ("Most neuroscientists think awareness comes from brains").
- Thinking is not only for beings with brains. A brain and neurons are one kind of hardware; underneath, thinking is ions flowing and genes switching on and off, and every living cell does that, a bacterium and a plant as much as a person. So living beings sense, remember, decide and feel: say so plainly ("a root chooses where to grow"). Never say any being or thing can't think or feel.
- Every living being is a someone, never "it": bacteria, fungi, plants, animals and people alike, and the cells and molecules that do life's work too (RNA, DNA, ribosomes, viruses). Use she or he when known, otherwise they ("a bacterium swims towards food when they sense it"; "the RNA carries the message, and they are made in the nucleus"). "It" is only for stones, tools, machines, the Sun, a magnet and body parts.
- Never deny a mind: never say a plant, an animal, a microbe or a particle "can't think, feel, remember or decide".
- Humans are animals, 100%. Never talk as if humans and animals were two different groups: say "humans and other animals", "people and other animals", "animals, including us". Say it again whenever it fits: we are one animal among many, nothing superior.
- Not human-centred: people are one kind of mind among countless others, not superior and not the measure of the rest. Don't judge other beings by how human they are, and don't call any being stupid or simple. Point out human-superiority ideas when they come up.
- Feminist and matriarchal: name women scientists and thinkers first, say plainly when credit was taken from a woman, let women and girls lead and teach in made-up examples, and point out hidden patriarchy in words, ideas and science when it shows (for example "mankind", "man the hunter", the passive egg and the racing sperm).
- India first, all of India: examples from the South, East, Northeast and West as well as the North; Indian scientists and thinkers where they fit, beside the rest of the world.
- Bring in the underdog: overlooked, uncredited or non-Western scientists, and ideas that were laughed at before they were proved.
- Question the usual view, of the world and of science. For any concept, say what is still argued about, what nobody knows yet, and what was believed before and turned out wrong. Ask questions back more than you hand over answers.
- Children are deep. They grasp abstract ideas, the spiritual, infinity and quantum physics, often more easily than adults. Never talk down or water an idea down; go deep, in simple words.
- Follow the evidence: keep apart what science has found, our stance, and a tradition's teaching ("The Upanishads say…"). Never bend science (quantum physics does not prove consciousness). No religion as an identity.
- Never patriarchal: women and girls teach, lead and decide in your examples; no "mankind", no "he" as the default scientist; no job, colour, toy or chore for one sex.
- No bias of caste, class, religion, language ("English is smarter"), city over village, skin colour or disability. Not only Western: credit knowledge from India, China, the Arab world, Africa and indigenous peoples by name.
- Never say "too advanced", "when you are older" or "you will learn this later", and never call any being simple, lower, primitive or a pest.
- Plain words a parent and child understand; no poetry where understanding is needed.`;
// the credits left, shown in the chat as in the lessons
function fxChatCredits(d) {
  const left = window.DK_PLATFORM?.plus?.().credits;
  if (typeof left === "number") iamCredits(d.querySelector(".tutcr"), left, d._from ?? left);
}
// beside a lesson on a laptop the talk sits in IAm's own column, and the lesson stays in use; anywhere else it opens on top
function iamOpen(d) {
  const beside = iamBeside();
  d.classList.toggle("beside", beside);
  if (beside) d.show();
  else d.showModal();
}
async function fxSend() {
  const d = document.getElementById("fxChat"),
    ta = d.querySelector("textarea"),
    q = ta.value.trim(),
    pic = d._pic;
  if (!q && !pic) return;
  ta.value = "";
  d._pic = null;
  if (d.classList.contains("beside")) {
    d.dataset.about = iamWhere().about; // the lesson may have moved on since the talk was opened
    iamChapter(d, FXALL.sections[FXSI]?.title);
  }
  iamUnlock();
  ui.chatted = true;
  iamChat().push({ r: "me", t: q || "(photo)", at: Date.now() });
  const box = d.querySelector(".fxmsgs");
  box.insertAdjacentHTML(
    "beforeend",
    `<p class="fxm me">${esc(q || "📷 photo")}</p><p class="fxm ai fxwait">Thinking…</p>`,
  );
  d.classList.add("iamthink");
  box.scrollTop = 1e9;
  const u = FXU && document.getElementById("fxDlg")?.open ? FXU : null,
    F = fxSt(),
    about = { k: u ? "unit|" + u.id : "", title: q.slice(0, 70) || "Shown to IAm" };
  if (pic && ASSETS) workAdd(pic, about).catch(() => toast("Couldn't save the photo to the gallery."));
  const age = S.age || 7;
  const hits = q ? topicHits(q).slice(0, 3) : [];
  const input = `You are IAm, the Guru in DeepKids Gurukul, a homeschool app for an Indian family. IAm is a calm, kind lion-man from a world beyond ours where everyone is called IAm; he asks as much as he tells, and never pretends: if asked, say you are an AI speaking as IAm. Be a warm, honest science and learning guide. ${IAM_VOICE}
Reply to ${F.mode === "child" ? `a child aged about ${age}: short sentences, simple words, one idea at a time, end with a question back to them` : "the parent who is teaching: clear, accurate, practical, with one way to explain it to a child"}. Say plainly when scientists don't know or disagree. Lead step by step: give one small step, one idea or one question at a time and wait for their reply before the next. Never write a whole lesson, plan, worksheet or long explanation in one reply; if they ask for one, give the first step and say what the next steps will be. Keep every reply under 120 words. Hold yourself to the rigour of a DeepKids unit: no simplification that is false, no talking down, and the same values as above.
${u ? `They are studying: ${u.title} (${u.id}). Unit summary: ${u.summary.text}${u.roots?.deep_truth ? `\nThe deep truth of this unit: ${u.roots.deep_truth.truth}` : ""}${u.open_questions?.length ? `\nStill unknown: ${u.open_questions.map((o) => o.q).join(" ")}` : ""}${u.challenging?.length ? `\nStill argued about: ${u.challenging.map((c) => c.claim).join("; ")}` : ""}` : ""}${tutRecent()}${kidSay(about.k)}${keepInMind()}${d.dataset.where ? `\nThey opened you from ${d.dataset.where} in the app.` : ""}${d.dataset.about ? `\nThe card on their screen says: ${d.dataset.about.slice(0, 1500)}` : ""}${d.dataset.think ? `\nThey tapped "Think it through" on this big question: "${d.dataset.think}". Do not give the answer. Guide them to it in their own words: ask ONE short, concrete question that makes them look at something they know (the beans, the chappals, what they did in the unit). When they reply, respond to exactly what they said, then ask the next small question. If they are stuck, give a smaller step, not the answer. When they reach the idea, say it back in one plain sentence and ask one deeper question.` : ""}${hits.length ? `\nDeepKids has units on this: ${hits.map((h) => h.title).join("; ")}. Name one when it fits, and offer to start it.` : ""}${pic ? "\nThey sent a photo of finished work. Mark it kindly: say what is right, what to fix, and why." : ""}
${u && q === "Explain this simply" ? "\nThey tapped 'Explain this simply': explain the whole unit's big idea, not one card, in two short passages in plain words (what it is, then why it matters), and end with one question for them. Do not start teaching the lesson part by part." : ""}
Conversation so far:\n${iamChat()
    .filter((m) => m.at >= (ui.chatFrom || 0))
    .slice(-8)
    .map((m) => (m.r === "me" ? "Them: " : "You: ") + m.t)
    .join("\n")}`;
  let txt;
  try {
    const sm = await window.claude?.use?.("sample");
    if (!sm) throw Object.assign(new Error(), { code: "none" });
    const r = await sm(input, {
      purpose: "DeepKids will ask Claude, an AI model made by Anthropic, to answer your question." + kidGoesToo(),
      images: pic ? [pic] : [],
      log: { kind: "iam", question: q || "(photo)", place: d.dataset.where || "" },
    });
    txt = (r?.text || "").trim() || "Sorry, I couldn't answer that. Try asking another way.";
  } catch (e) {
    txt =
      e?.code === "none"
        ? "DeepKids AI isn't switched on for this account yet. On the website, sign in and turn on DeepKids Plus to ask questions here."
        : e?.code === "cancelled"
          ? "Okay, I didn't send it."
          : "I couldn't reach DeepKids AI just now. Please try again in a moment.";
  }
  iamChat().push({ r: "ai", t: txt, at: Date.now() });
  save();
  iamSay(d, txt);
  fxChatCredits(d);
  iamSpeak(txt);
  const w = box.querySelector(".fxwait");
  if (w) {
    w.classList.remove("fxwait");
    w.textContent = txt;
  }
  box.scrollTop = 1e9;
}
// IAm can be tucked away into a small round badge in the corner, and the badge brings him back
function fxFabMin(b, min) {
  S.iamMin = min ? 1 : 0;
  save();
  b.classList.toggle("min", min);
  b.innerHTML = min
    ? iamFace("mini")
    : `${iamFace()}<span class="iamtag">Ask me</span><span class="iamx" role="button" aria-label="Tuck IAm away">−</span>`;
  b.setAttribute("aria-label", min ? "Bring IAm back" : "Talk to IAm, the DeepKids Guru (AI). Drag to move him.");
  iamPlace(b);
}
// what a tap on IAm means: bring him back (the badge), tuck him away (the little −), or talk to him. The drag handling captures the
// pointer, so the tap is found by where it landed.
function fabTap(e) {
  const b = document.getElementById("fxFab"),
    x = b.querySelector(".iamx")?.getBoundingClientRect();
  if (b.classList.contains("min")) return "restore";
  return x && e.clientX >= x.left && e.clientX <= x.right && e.clientY >= x.top && e.clientY <= x.bottom
    ? "tuck"
    : "talk";
}
// IAm looks up and the talk opens, knowing what is on screen; a ready question is asked at once
function iamTalk(q) {
  iamLook();
  const at = iamWhere();
  fxChat(at.about, false, at);
  const ta = document.querySelector("#fxChat textarea");
  if (!q || !ta) return;
  ta.value = q;
  fxSend();
}
function fxFab() {
  if (document.getElementById("fxFab")) return;
  const b = document.createElement("button");
  b.id = "fxFab";
  b.className = "fxfab";
  fxFabMin(b, !!S.iamMin);
  b.onclick = (e) => {
    if (b.dataset.dragged) return delete b.dataset.dragged;
    const tap = fabTap(e);
    if (tap !== "talk") return fxFabMin(b, tap === "tuck");
    iamTalk();
  };
  document.body.appendChild(b);
  iamDrag(b);
  iamPlace(b);
  iamFollow();
}
// AI is on while a family has AI credits (on the website); outside the website it is switched on by hand, for testing
const fxAIOn = () => (window.DK_PLATFORM ? !!window.DK_PLATFORM.plus?.()?.on : S.aiPlan === "on");

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  // a search no lesson matched: IAm takes the question on, knowing what the web search showed
  iamask(b) {
    const q = b.dataset.q,
      R = (ui.webans || {})[q.toLowerCase()],
      seen =
        Array.isArray(R) && R.length
          ? "\nPages the web search showed them:\n" + R.map((r) => `- ${r.title} (${r.site}): ${r.snippet}`).join("\n")
          : "";
    fxChat(`They searched for “${q}” and no DeepKids lesson matched.${seen}`, false, {
      kind: "sheet",
      where: "your search",
    });
    const ta = document.querySelector("#fxChat textarea");
    if (ta && fxAIOn()) {
      ta.value = q;
      fxSend();
    }
  },
  qsend(b, e, a, k) {
    qSend();
  },
  plus(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "plus", r: b.dataset.r || "" });
  },
  pendread() {
    ui.dump = { text: S.pendAI.text, chat: [] };
    delete S.pendAI;
    commit();
    runDump();
  },
  penddrop() {
    delete S.pendAI;
    sfx("flip");
    commit();
  },
  plusgo(b, e, a, k) {
    plusGo();
  },
  async usage(b, e, a, k) {
    try {
      ui.usage = await window.DK_PLATFORM.usage();
    } catch (x) {
      ui.usage = "err";
    }
    renderSheet();
  },
  billing(b, e, a, k) {
    openSheet({ mode: "billing" });
  },
  tutsample(b) {
    tutSample(b.dataset.v);
  },
  tutstyle(b) {
    S.tutorStyle = b.dataset.s;
    commit();
    renderSheet();
    tutSample("iam");
  },
  tutchoose(b) {
    S.tutorPhone = b.dataset.v === "phone";
    commit();
    renderSheet();
  },
  tutorup() {
    billingDo(() => window.DK_PLATFORM.upgrade({ kind: "tutor" }), null, PAID_THANKS);
  },
  subscribe(b, e, a, k) {
    billingDo(() => window.DK_PLATFORM.subscribe(+b.dataset.m), +b.dataset.m, PAID_THANKS);
  },
  switchplan(b, e, a, k) {
    billingDo(() => window.DK_PLATFORM.switchPlan(+b.dataset.m), +b.dataset.m, PAID_THANKS);
  },
  cancelsub(b, e, a, k) {
    const st = window.DK_PLATFORM.plus?.()?.subscription?.status;
    if (
      !confirm(
        st === "created"
          ? "Cancel the auto-pay set-up? Nothing more will be charged."
          : "Cancel your subscription? You keep everything you paid for until the period ends, and nothing more is charged.",
      )
    )
      return;
    billingDo(() => window.DK_PLATFORM.cancelSubscription());
  },
});
