/* A search no lesson matches shows what the web says (found without AI) and a way to go on with IAm; a search that
   finds a lesson shows neither. */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    bad = [];
  const open = async () => {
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
        unschool: true,
      },
    );
    await p.goto(URL);
    await p.waitForFunction("typeof S !== 'undefined' && S && S.setup", null, { timeout: 15000 });
    await p.evaluate("S.guide = { on: false }; document.getElementById('guide')?.remove(); tab = 'today'; render()");
    return p;
  };
  const stub = (p, withWeb) =>
    p.evaluate((withWeb) => {
      window.__asked = [];
      window.__web = 0;
      window.DK_PLATFORM = {
        plus: () => ({ on: true }),
        ...(withWeb
          ? {
              websearch: async () => {
                window.__web++;
                return {
                  results: [1, 2, 3].map((i) => ({
                    title: "Vinegar page " + i,
                    snippet: "What vinegar is used for in the kitchen and at home, in plain words, part " + i,
                    link: "https://example.org/v" + i,
                    site: "example.org",
                  })),
                };
              },
            }
          : {}),
      };
      window.claude = {
        use: async (n) =>
          n === "sample" ? async (input) => (window.__asked.push(input), { text: "stub answer" }) : null,
      };
    }, withWeb);

  // 1. nothing matches: web pages, then the way to IAm
  {
    const p = await open();
    await stub(p, true);
    await p.evaluate("findTopic('zzqxv plorbnik')");
    await p.waitForSelector(".webans .webrow", { timeout: 8000 }).catch(() => bad.push("no web results were shown"));
    const n = await p.evaluate("document.querySelectorAll('.webans .webrow').length");
    if (n !== 3) bad.push("expected 3 web results, saw " + n);
    if (
      !(await p.evaluate(
        "[...document.querySelectorAll('.webrow')].every((a) => a.target === '_blank' && a.rel.includes('noopener'))",
      ))
    )
      bad.push("a web result does not open safely in its own tab");
    if (!(await p.$("[data-act=iamask]"))) bad.push("no way to go on with IAm");
    else {
      await p.evaluate("document.querySelector('[data-act=iamask]').click()");
      await p
        .waitForFunction(
          "document.getElementById('fxChat')?.open && document.querySelector('#fxChat .fxm.ai:last-child')?.innerText.includes('stub answer')",
          null,
          { timeout: 8000 },
        )
        .catch(() => bad.push("IAm did not take the question on"));
      const sent = await p.evaluate("window.__asked[0] || ''");
      if (!sent.includes("zzqxv plorbnik")) bad.push("IAm was not given the question");
      if (!sent.includes("Vinegar page 1")) bad.push("IAm was not told what the web search showed");
    }
    await p.close();
  }

  // 2. no web search on this platform: still the way to IAm, and nothing broken
  {
    const p = await open();
    await stub(p, false);
    await p.evaluate("findTopic('zzqxv plorbnik')");
    await p.waitForTimeout(300);
    if (await p.$(".webans")) bad.push("web results shown with no web search");
    if (!(await p.$("[data-act=iamask]"))) bad.push("no way to IAm without web results");
    await p.close();
  }

  // 3. a lesson matches: no web search, no IAm offer
  {
    const p = await open();
    await stub(p, true);
    await p.evaluate("findTopic('fractions')");
    await p.waitForTimeout(500);
    // the web and IAm are only a closed "Not quite what you wanted?" when lessons were found
    if (await p.$(".webans, details.moreopts[open]"))
      bad.push("a search that found lessons still opened the web or IAm");
    if (await p.evaluate("window.__web")) bad.push("the web was searched although a lesson matched");
    await p.close();
  }
  await b.close();
  console.log(bad.length ? "websearch FAIL\n" + bad.join("\n") : "websearch ok");
  process.exit(bad.length ? 1 : 0);
})();
