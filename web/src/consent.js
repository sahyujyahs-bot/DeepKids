/* Cookie choice. Google Analytics (and Google Ads on the shop) are not even loaded until a parent says yes.
   Load this before the page's own gtag lines. The answer is kept in this browser as "dk-consent" (yes or no). */
(function () {
  var KEY = "dk-consent",
    MODES = [
      "analytics_storage",
      "ad_storage",
      "ad_user_data",
      "ad_personalization",
    ];
  window.dataLayer = window.dataLayer || [];
  window.gtag =
    window.gtag ||
    function () {
      window.dataLayer.push(arguments);
    };
  function tell(kind, value) {
    var o = {};
    MODES.forEach(function (m) {
      o[m] = value;
    });
    window.gtag("consent", kind, o);
    // the shop's Meta Pixel (ads on Facebook and Instagram) follows the same answer
    if (window.fbq)
      window.fbq("consent", value === "granted" ? "grant" : "revoke");
  }
  function saved() {
    try {
      return localStorage.getItem(KEY);
    } catch (e) {
      return null;
    }
  }
  var loaded = false;
  function loadGoogle() {
    if (loaded) return;
    loaded = true;
    var t = document.createElement("script");
    t.async = true;
    t.src = "https://www.googletagmanager.com/gtag/js?id=G-GYJLZ0FVJE";
    document.head.appendChild(t);
  }
  tell("default", "denied");
  if (saved() === "yes") {
    tell("update", "granted");
    loadGoogle();
  }

  function choose(yes) {
    try {
      localStorage.setItem(KEY, yes ? "yes" : "no");
    } catch (e) {}
    tell("update", yes ? "granted" : "denied");
    if (yes) loadGoogle();
  }
  var CSS =
    ".b{position:fixed;left:0;right:0;bottom:0;z-index:2147483000;box-sizing:border-box;display:flex;flex-wrap:wrap;gap:12px 16px;align-items:center;justify-content:center;padding:14px 16px calc(14px + env(safe-area-inset-bottom));background:#fff6ec;color:#1f2440;border-top:2px solid #1f2440;font:15px/1.45 system-ui,sans-serif}" +
    "p{margin:0;max-width:560px}a{color:#c8402f}.r{display:flex;gap:10px;flex-wrap:wrap;justify-content:center}" +
    "button{font:600 15px system-ui,sans-serif;white-space:nowrap;padding:10px 18px;border-radius:999px;border:2px solid #1f2440;cursor:pointer;background:#fff;color:#1f2440}" +
    "button.y{background:#1f2440;color:#fff}";
  function ask() {
    var host = document.createElement("div"),
      root = host.attachShadow({ mode: "open" });
    root.innerHTML =
      "<style>" +
      CSS +
      '</style><div class="b" role="dialog" aria-label="Cookie choice"><p>We use cookies to count visits. <a href="/privacy">Privacy</a></p>' +
      '<div class="r"><button class="n">No thanks</button><button class="y">OK</button></div></div>';
    function done(yes) {
      choose(yes);
      host.remove();
      document.documentElement.style.paddingBottom = "";
    }
    root.querySelector(".n").onclick = function () {
      done(false);
    };
    root.querySelector(".y").onclick = function () {
      done(true);
    };
    document.documentElement.appendChild(host); // the root, so an app that rebuilds the body cannot wipe it
    // room at the end of the page for the bar, so what it covers can be scrolled clear of it
    document.documentElement.style.paddingBottom =
      root.querySelector(".b").offsetHeight + "px";
  }
  function start() {
    if (!saved()) ask();
    document.addEventListener("click", function (e) {
      if (e.target.closest && e.target.closest("[data-cookie-choices]")) {
        e.preventDefault();
        try {
          localStorage.removeItem(KEY);
        } catch (x) {}
        tell("update", "denied");
        ask();
      }
    });
  }
  if (document.readyState === "loading")
    document.addEventListener("DOMContentLoaded", start);
  else start();
})();
