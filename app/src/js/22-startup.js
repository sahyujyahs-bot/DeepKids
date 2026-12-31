/* Start-up: event wiring, timers and boot, in the order they must run */
try {
  soundOn = localStorage.getItem("dk-sound") !== "off";
} catch (e) {}
addEventListener("pagehide", () => {
  if (store && saveTimer) {
    clearTimeout(saveTimer);
    writeNow();
  }
});
addEventListener("pagehide", placeKeep);
document.addEventListener("visibilitychange", () => document.hidden && placeKeep());
window.addEventListener("dk-needs-credits", needsCredits);
window.addEventListener("online", backOnline);
document.addEventListener("error", unitPicFallback, true);
["pointerdown", "keydown", "scroll"].forEach((ev) =>
  document.addEventListener(ev, () => (lastTouch = Date.now()), { capture: true, passive: true }),
);
window.addEventListener("online", padsLater);
window.addEventListener("online", voicesSend);
document.addEventListener("visibilitychange", () => {
  if (document.visibilityState === "hidden" && store) {
    clearTimeout(saveTimer);
    writeNow();
  }
});
document.addEventListener("change", (e) => {
  const t = e.target;
  if (t.dataset?.fsel) {
    ui.fsel = { ...(ui.fsel || {}), [t.dataset.fk + t.dataset.fid]: t.value };
    renderSheet();
  }
});
document.addEventListener("change", (e) => {
  if (e.target.dataset?.invpic && e.target.files[0]) {
    const files = [...e.target.files];
    e.target.value = "";
    invPicture(e.target.dataset.invpic, files);
  }
  if (e.target.dataset?.selfpic && e.target.files[0]) setPhoto(e.target.files[0]);
  if (e.target.id === "wsPhoto") {
    aiCheckPhoto(e.target.dataset.k, [...e.target.files].slice(0, 4));
  }
});
document.addEventListener("visibilitychange", () => {
  if (document.hidden) {
    hiddenAt = Date.now();
    return;
  }
  if (hiddenAt && Date.now() - hiddenAt > 20000 && ui.tday) {
    ui.tday = null;
    render();
  }
  hiddenAt = 0;
});
SFX.chime = () => {
  tone(988, 0, 0.1, "sine", 0.07);
  tone(1319, 0.07, 0.16, "sine", 0.05);
};
document.addEventListener("click", (e) => {
  const m = e.target.closest?.(".mascot");
  if (!m || e.target.closest("button,a")) return;
  m.classList.remove("wig");
  void m.getBoundingClientRect();
  m.classList.add("wig");
  sfx("chime");
  const r = m.getBoundingClientRect();
  burst(r.left + r.width / 2, r.top, MTIPS[Math.floor(Math.random() * MTIPS.length)]);
});
/* the buttons that finish a piece of work: a chime, and a cheer bubble (below) */
const finishesWork = (b) => {
  const a = b.dataset.act;
  return (
    (a === "wkst" && b.dataset.to === "done") ||
    (a === "qz" && b.dataset.r === "1") ||
    a === "evsave" ||
    a === "iofin" ||
    a === "iodone" ||
    a === "drew"
  );
};
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest?.("[data-act]");
    if (b && finishesWork(b)) setTimeout(() => sfx("chime"), 120);
  },
  true,
);
document.addEventListener(
  "click",
  (e) => {
    lastTap = { at: Date.now(), x: e.clientX, y: e.clientY, el: e.target };
  },
  true,
);
document.addEventListener("input", motionInput);
document.addEventListener("input", jnyType);
document.addEventListener("input", fxNoteSave);
document.addEventListener("input", ideaType);
document.addEventListener("input", goalType);
document.addEventListener("change", ideaPhoto);
document.addEventListener("pointerdown", weekDrag);
document.addEventListener("change", jnyType);
document.addEventListener("input", (e) => {
  if (e.target.id === "dumpText") {
    const t = e.target;
    t.style.height = "auto";
    t.style.height = Math.min(160, t.scrollHeight) + "px";
  }
});
setInterval(() => {
  try {
    if (
      !S?.rem?.notif ||
      typeof Notification === "undefined" ||
      Notification.permission !== "granted" ||
      !document.hidden
    )
      return;
    if (Date.now() - lastNote < 2 * 36e5) return;
    const free = freeNow(),
      P = pendingWork().filter((p) => p.m <= free);
    if (free < 15 || !P.length) return;
    lastNote = Date.now();
    new Notification("DeepKids · " + hmin(free) + " free", {
      body: `Finish “${P[0].t}”? About ${hmin(P[0].m)}.`,
      tag: "dk-nudge",
    });
  } catch (e) {}
}, 5 * 6e4);
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest?.("[data-act]");
    if (!b) return;
    const a = b.dataset.act,
      done =
        a === "pdone" ||
        finishesWork(b) ||
        (a === "tlcheck" &&
          b.closest(".tr") &&
          !b.closest(".tr.done") &&
          !b.closest(".tr").querySelector('[data-id^="L-"]')) ||
        (a === "task" && !b.classList.contains("done"));
    if (!done) return;
    const r = b.getBoundingClientRect();
    burst(r.left + r.width / 2, r.top, "✓ " + CHEER[Math.floor(Math.random() * CHEER.length)]);
    try {
      navigator.vibrate?.(15);
    } catch (_) {}
  },
  true,
);
setTimeout(async () => {
  if (await window.DK_PLATFORM?.gcalReturned?.()) gcSync(true);
  else if (S?.cal?.on) gcSync(false);
}, 5000);
setInterval(() => {
  if (S?.cal?.on && !document.hidden && Date.now() - (S.cal.at || 0) > 15 * 6e4) gcSync(false);
}, 6e4);
document.addEventListener("pointerover", (e) => {
  const t = e.target.closest?.("[data-tip]");
  if (t) tipAt(t);
  else if (TIP) TIP.style.display = "none";
});
document.addEventListener("mouseover", orbitHover);
document.addEventListener("focusin", (e) => {
  const t = e.target.closest?.("[data-tip]");
  if (t) tipAt(t);
});
document.addEventListener(
  "scroll",
  () => {
    if (TIP) TIP.style.display = "none";
  },
  true,
);
document.addEventListener("keydown", fxBack);
document.addEventListener("keydown", (e) => {
  if (e.key === "Enter" && e.target.dataset?.qa !== undefined) {
    e.preventDefault();
    qSend();
  }
  if (e.key === "Enter" && e.target.id === "fq") {
    e.preventDefault();
    findTopic(e.target.value.trim());
  }
});
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest("[data-vox]");
    if (b) {
      e.preventDefault();
      e.stopPropagation();
      voxCtl(b.dataset.vox);
    }
  },
  true,
);
setInterval(() => {
  const e = document.getElementById("spent");
  if (e && sheet.open) e.textContent = mmss(stepSecs());
}, 1000);
document.addEventListener("change", (e) => {
  if (e.target.id === "invImg") {
    ui.idump = ui.idump || {};
    ui.idump.text = document.getElementById("invText")?.value || "";
    ui.idump.files = [...e.target.files].slice(0, 4);
    render();
  }
});
document.addEventListener("change", (e) => {
  if (e.target.id === "qkindSel") qaSetKind(e.target);
  if (e.target.id === "rcSel") {
    ui.rc = e.target.value;
    ui.rmore = 40;
    delete e.target.dataset.dirty;
    render();
  }
});
document.addEventListener("change", chipSelChange);
addEventListener("popstate", onPopState);
document
  .querySelector("header.top .wrap")
  .insertAdjacentHTML(
    "afterbegin",
    `<button class="iconbtn" id="backTop" aria-label="Back" hidden>${icon("back")}</button>`,
  );
document.getElementById("backTop").onclick = goBack;
document.getElementById("guideBtn").onclick = onGuideBtn;
addEventListener("resize", guideResize);
addEventListener("resize", iamReplace);
addEventListener("resize", () => codeFitText());
// drag to reorder: the Up next queue and today's list
initDrag();
addEventListener("input", ptitleInput);
document.addEventListener("change", (e) => {
  if (e.target.id === "mbFile") onMyBookFiles(e.target);
  if (e.target.id === "tutPitch" || e.target.id === "tutRate") {
    voxTune(e.target.id === "tutPitch" ? "pitch" : "rate", +e.target.value);
    e.target.nextElementSibling.textContent = (+e.target.value).toFixed(2);
    tutSample("phone");
  }
});
document.addEventListener(
  "input",
  (e) => {
    if (e.target.id) e.target.dataset.dirty = "1";
  },
  true,
);
document.addEventListener(
  "change",
  (e) => {
    if (e.target.id) e.target.dataset.dirty = "1";
  },
  true,
);
/* uploads, night inputs, alarm and the clock */
document.addEventListener("change", async (e) => {
  const t = e.target;
  if (t.id === "sMode") {
    S.mode = t.value;
    S.plus = t.value !== "books";
    sfx("tick");
    commit();
    return;
  }
  if (t.dataset.tsel) {
    const T = tSetup();
    T[t.dataset.tsel] = t.value;
    sfx("tap");
    commit();
    return;
  }
  if (t.dataset.zip) {
    const Z = zipSel();
    t.checked ? Z[t.dataset.zip].add(t.value) : Z[t.dataset.zip].delete(t.value);
    ui.zip = null;
    render();
    return;
  }
  if (t.dataset.evf) {
    const e = (S.events || []).find((x) => x.id === t.dataset.id);
    if (e) {
      e[t.dataset.evf] = t.value || (t.dataset.evf === "title" ? e.title : null);
      save();
    }
    return;
  }
  if (t.id === "importFile" && t.files?.[0]) {
    const f = t.files[0];
    t.value = "";
    dataImport(f);
    return;
  }
  if (t.id === "upFiles" && t.files?.length) {
    const F = [...t.files];
    t.value = "";
    upFiles(F);
    return;
  }
  if (t.dataset.upk !== undefined) {
    const w = (S.work || []).find((x) => x.id === t.dataset.upk);
    if (w) {
      w.k = t.value;
      sfx("tap");
      commit();
    }
    return;
  }
  if (t.dataset.upt) {
    const w = (S.work || []).find((x) => x.id === t.dataset.upt);
    if (w) {
      w.title = t.value.trim();
      save();
    }
    return;
  }
  if (t.dataset.sch) {
    S.school = { ...(S.school || {}), [t.dataset.sch]: t.value };
    save();
    return;
  }
  if (t.id === "icsFile" && t.files?.[0]) {
    let items = [];
    try {
      items = parseICS(await t.files[0].text());
    } catch (err) {}
    ui.dump = { items, questions: [], text: "", err: items.length ? "" : "No upcoming events found in that file." };
    sfx(items.length ? "ok" : "no");
    render();
    setTimeout(() => document.querySelector(".dump")?.scrollIntoView({ behavior: "smooth", block: "start" }), 50);
    return;
  }
  if (t.id === "dumpImg") {
    ui.dump = ui.dump || {};
    ui.dump.text = document.getElementById("dumpText")?.value || "";
    ui.dump.files = [...t.files].slice(0, 4);
    render();
    return;
  }
  if (t.dataset.upload && t.files?.length) {
    if (!ASSETS) {
      toast(NOFILES);
      return;
    }
    const k = t.dataset.upload,
      u = unitBy(k);
    toast("Saving photo…");
    try {
      for (const f of [...t.files].slice(0, 4)) {
        await workAdd(f, { k, title: u?.title || "" });
      }
      sfx("ok");
      toast("Photo saved to the gallery");
      commit();
    } catch (err) {
      toast(
        {
          too_large: "That photo is too big (20 MB limit)",
          unsupported_type: "Use a JPG, PNG or WebP photo",
          quota_or_state: "Photo storage is full",
        }[err?.code] || "Couldn't save the photo. Try again.",
      );
    }
    return;
  }
  if (t.dataset.alarm) {
    S.alarm = {
      ...(S.alarm || { on: false, time: "06:30" }),
      [t.dataset.alarm]: t.type === "checkbox" ? t.checked : t.value,
    };
    S.updatedAt = Date.now();
    save();
    return;
  }
  if (t.dataset.over) {
    S.dayOver = {
      ...(S.dayOver || {}),
      [t.dataset.over]: { ...((S.dayOver || {})[t.dataset.over] || {}), [t.dataset.of || "start"]: t.value },
    };
    S.updatedAt = Date.now();
    save();
    return;
  }
});
setInterval(remTick, 30000);
setInterval(() => {
  const nm = nowMin();
  if (nm === lastMin) return;
  lastMin = nm;
  const al = S.alarm;
  if (al?.on && clock24(nm) === daySettings(today).wake && !rang[today]) {
    rang[today] = 1;
    let n = 0;
    const ring = () => {
      if (n++ < 6) {
        sfx("win");
        setTimeout(ring, 1600);
      }
    };
    ring();
    toast(greetWord() + (pname() ? ", " + pname() : "") + "! Time to get up");
  }
  const busy = document.activeElement && /INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName);
  // a moving picture the child is working in (sliders, buttons) would start over, so the clock waits
  const playing = !!document.querySelector(".mosim");
  if (!busy && !filePickerOpen() && !(ui.sheet && sheet.open) && (rollDay() || (tab === "today" && !playing))) render();
}, 20000);
// a phone's file picker takes the page away; the file box must still be on the page when the choice comes back
const filePickerOpen = () => Date.now() - (ui.picking || 0) < 120000;
document.addEventListener(
  "click",
  (e) => {
    if (rollDay()) setTimeout(render); // left open overnight: the first tap belongs to the new day
    if (e.target.type === "file") {
      ui.picking = Date.now();
      sessionStorage.setItem("dk-picking", ui.picking); // survives if the phone closes the page while the picker is open
    }
  },
  true,
);
document.addEventListener("visibilitychange", () => {
  if (document.visibilityState === "visible" && !(ui.sheet && sheet.open) && !filePickerOpen()) {
    rollDay();
    render();
  }
});
document.getElementById("hello").onclick = () => {
  if (ACC && !ob && S.setup) {
    sfx("flip");
    openSheet({ mode: "parent" });
  }
};
(async () => {
  try {
    DBH = (await window.claude?.use?.("db")) || null;
    const us = await window.claude?.use?.("user");
    UID = us ? await us.id().catch(() => null) : null;
    if (us) {
      const me = await us.me().catch(() => null);
      ACCT =
        String(me?.name || "")
          .trim()
          .split(/\s+/)[0] || "";
      ACCT = ACCT ? ACCT[0].toUpperCase() + ACCT.slice(1) : "";
      render();
    }
    if (DBH) {
      const sn = await DBH.collection("topics")
        .limit(500)
        .get()
        .catch(() => null);
      if (sn)
        SHARED.topics = sn.docs
          .map((d) => {
            const g = d.data() || {};
            return { ...g, id: d.id, level: Math.min(5, Math.max(1, +g.level || 1)), hours: +g.hours || 3 };
          })
          .filter((g) => g.name && SUBJ[g.subj]);
      _all = null;
    }
  } catch (e) {}
  try {
    SAMPLE = (await window.claude?.use?.("sample")) || null;
    ASSETS = (await window.claude?.use?.("assets")) || null;
    SHOWCASE = (await window.claude?.use?.("showcase")) || null;
    padsLater(); // drawings that never reached the account go now
    voicesSend(); // and recordings
    if (SAMPLE) {
      const l = await SAMPLE.limits().catch(() => null);
      IMGOK = !!l?.images;
    }
  } catch (e) {}
  render();
})();
document.getElementById("sheetClose").onclick = () => {
  sfx("tap");
  goBack();
};
sheet.addEventListener("close", () => {
  if (sheet.open) return;
  sheet.className = "sheet";
  if (!isPage()) ui.sheet = null; // a page opened from a sheet stays; the sheet only closed under it
  render();
  updBack();
});
document.getElementById("nav").addEventListener("click", (e) => {
  const b = e.target.closest("button[data-tab]");
  if (!b) return;
  fxClose(); // on a big screen a unit sits beside this bar: choosing a section leaves the unit
  if (tab !== b.dataset.tab || isPage() || ui.strmOpen) navPush();
  if (isPage()) ui.sheet = null; // a page (Quick quiz, Progress detail…) is left by choosing a section, never kept on top
  tab = b.dataset.tab;
  ui.strmOpen = null; // the Stream tab opens on its list, not on the thing last looked at
  sfx("tap");
  render();
  scrollTo(0, 0);
  playEnter();
});
document.getElementById("snd").onclick = () => {
  soundOn = !soundOn;
  try {
    localStorage.setItem("dk-sound", soundOn ? "on" : "off");
  } catch (e) {}
  sfx("tick");
  render();
};
document.getElementById("remBtn").onclick = openReminders;
TWOMQ.addEventListener("change", render);
PEEKMQ.addEventListener("change", render);
WIDEMQ.addEventListener("change", () => ui.sheet?.mode === "profile" && renderSheet()); // the Profile is a menu with a page beside it on a wide screen
document.getElementById("me").onclick = () => {
  sfx("tap");
  ui.prof = "";
  openSheet({ mode: "profile" });
};
document.getElementById("main").addEventListener("click", onAct);
document.getElementById("nav").addEventListener("click", onAct); // the open page's own sections, on a laptop
document.getElementById("sheetBody").addEventListener("click", onAct);
document.getElementById("sheetExtra").addEventListener("click", onAct); // the heart and the read-aloud button in a sheet's header
document.addEventListener("input", (e) => {
  const t = e.target;
  if (!t.dataset.ans) return;
  const [k, id, sub] = t.dataset.ans.split("|");
  if (sub === undefined) setA(k, id, t.value);
  else if (sub.includes(".")) {
    const v = { ...(answerOf(k, id) || {}) };
    v[sub] = t.value;
    setA(k, id, v);
  } else {
    const v = [...(answerOf(k, id) || [])];
    v[+sub] = t.value;
    setA(k, id, v);
  }
  S.updatedAt = Date.now();
  save();
});
document.addEventListener("change", (e) => {
  const t = e.target;
  if (t.dataset.dg && ui.dg) {
    const v = t.type === "time" ? t.value : +t.value;
    if (!v && t.type === "time") return;
    ui.dg.t[t.dataset.dg] = v;
    return;
  }
  if (t.dataset.dgalarm !== undefined && ui.dg) {
    ui.dg.alarm = t.checked;
    return;
  }
  if (t.dataset.rfe) {
    S.rfs = { ...(S.rfs || {}), [t.dataset.rfe]: { ...((S.rfs || {})[t.dataset.rfe] || {}), every: +t.value } };
    delete (S.rfp || {})[today];
    sfx("tap");
    commit();
    renderSheet();
    return;
  }
  if (t.id === "rfmins") {
    S.rfs = { ...(S.rfs || {}), mins: +t.value };
    delete (S.rfp || {})[today];
    sfx("tap");
    commit();
    renderSheet();
    return;
  }
  if (t.dataset.dayset) {
    S.day = { ...dayDefaults(), [t.dataset.dayset]: t.type === "time" ? t.value : +t.value };
    sfx("tap");
    commit();
    return;
  }
  if (t.matches("select[data-hpd]")) {
    const s = t.dataset.hpd,
      v = +t.value;
    sfx("tap");
    if (ob) ob.d.hpd = { ...(ob.d.hpd || DEF_HPD), [s]: v };
    else {
      S.hpd = { ...(S.hpd || DEF_HPD), [s]: v };
      commit();
    }
    return;
  }
  if (ob && t.matches("#obPlus")) {
    ob.d.plus = t.checked;
    sfx("tap");
    return;
  }
  if (ob && t.matches("select[data-s]")) {
    ob.d.levels[t.dataset.s] = +t.value;
    sfx("tap");
  }
});
document.getElementById("pickList").addEventListener("click", (e) => {
  const b = e.target.closest("button");
  if (!b) return;
  const u = unitBy(b.dataset.k);
  if (u) {
    logSession(u, "free");
    pick.close();
    sfx("ok");
    toast("Logged");
    commit();
  }
});
document.getElementById("pickClose").onclick = () => pick.close();
try {
  EDITS = JSON.parse(localStorage.getItem("dk-edits") || "{}") || {};
} catch (e) {
  EDITS = {};
}
setTimeout(editsInit, 0);
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest?.(".dkedb");
    if (b) {
      e.preventDefault();
      e.stopPropagation();
      EDITING = !EDITING;
      editBtn();
      applyAll();
      toast(EDITING ? "Edit mode: tap any text to change it" : "Edit mode off");
      return;
    }
    if (!EDITING || e.target.closest?.("#dkEditDlg")) return;
    e.preventDefault();
    e.stopPropagation();
    const n = textAt(e.clientX, e.clientY, e.target);
    if (n) openEditor(n);
    else toast("Tap right on the words");
  },
  true,
);
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest?.("[data-act=fxopen]");
    if (b) {
      e.stopPropagation();
      if (PEEKMQ.matches && b.matches(".libbody .fxopenbtn")) return ACT.peek(b);
      fxOpen(b.dataset.u, b.dataset.go === "continue", "", b.dataset.part);
    }
  },
  true,
);
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest?.("[data-act=fxsong]");
    if (b) {
      e.stopPropagation();
      fxOpenSong(b.dataset.s);
    }
  },
  true,
);
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest('[data-act="fxq"]');
    if (!b) return;
    e.preventDefault();
    e.stopPropagation();
    const s = b.dataset.s,
      k = b.dataset.k;
    ui.qs = s; // Plan > Up next opens on this subject
    ui.tq = "les";
    qPut("les", s, "les:" + k, b.dataset.front ? "first" : "last");
    smallWin();
    toast(
      b.dataset.front
        ? "Added to the plan. It comes next in " + SUBJ[s] + "."
        : "Added to the plan, at the end of " + SUBJ[s] + ".",
      5000,
    );
    render();
  },
  true,
);
document.addEventListener(
  "click",
  async (e) => {
    const b = e.target.closest('[data-act="fxpart"]');
    if (!b) return;
    e.preventDefault();
    e.stopPropagation();
    await fxOpen(b.dataset.u, false, "", "", b.dataset.p);
  },
  true,
);
/* units are ordinary lessons in DATA.items (board "unit", key "unit|<id>"), so search, browse and related links find them;
   opening one shows its feed instead of a chapter sheet */
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest?.('[data-act="chapter"][data-k^="unit|"]');
    if (b) {
      e.stopImmediatePropagation();
      e.preventDefault();
      fxOpen(b.dataset.k.slice(5), fxUnitSt(b.dataset.k) === "learning");
    }
  },
  true,
);
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest?.("[data-act=fxpractise]");
    if (b) {
      e.stopImmediatePropagation();
      fxPractise(b.dataset.u);
    }
  },
  true,
);
/* unit parts join the app's Started, Pending and History lists */
/* hooks: stamp the date a part is finished; note the first day of a multi-day experiment or project */
/* paper work: a parent can mark a worksheet done when it was done on paper */
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest('[data-fx="paper"],[data-fx="did"]');
    if (!b || !FXU) return;
    e.preventDefault();
    e.stopPropagation();
    const D = (fxSt().done[FXU.id] = fxSt().done[FXU.id] || {}),
      id = b.dataset.id,
      undo = D["man:" + id];
    if (undo) {
      delete D["man:" + id];
      delete D["sec:" + id];
      delete triedSt().done["game:" + FXU.id + "|" + id];
    } else {
      D["man:" + id] = 1;
      D["sec:" + id] = 1;
      // a game played counts on Today too: that game is not offered again
      if (DATA.units?.[FXU.id]?.games?.some((g) => g.id === id)) triedSt().done["game:" + FXU.id + "|" + id] = today;
      fxStamp(FXU.id);
    }
    save();
    b.textContent = undo ? "Mark as done" : "✓ Done";
    b.classList.toggle("green", !undo);
    b.classList.toggle("soft", !!undo);
    b.setAttribute("aria-pressed", String(!undo));
    b.closest(".fxpart")?.classList.toggle("done", !undo);
    // folded rows: draw the page again so the tick and the "n of m done" counts follow (it keeps its place)
    if (FXSI < 0 && b.closest(".fxpart")) fxDraw(-1, "");
    const clk = document.querySelector("#fxDlg .fxclock");
    if (clk) clk.textContent = fxClock(FXU);
    toast(undo ? "Marked as not done" : "Marked as done");
  },
  true,
);
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest("[data-fxprac]");
    if (b) {
      e.preventDefault();
      e.stopPropagation();
      fxPractise(b.dataset.fxprac);
      return;
    }
    const r = e.target.closest("[data-fxrev]");
    if (r) {
      const R = (S.fxRev = S.fxRev || {}),
        o = R[r.dataset.fxrev] || { n: 0 };
      R[r.dataset.fxrev] = { n: o.n + 1, at: today };
      save();
    }
  },
  true,
);
document.addEventListener(
  "change",
  (e) => {
    const c = e.target.closest("[data-fxtick]");
    if (!c) return;
    S.prep = { ...S.prep, [c.dataset.fxtick]: c.checked ? today : 0 };
    save();
  },
  true,
);
document.addEventListener(
  "change",
  (e) => {
    const b = e.target.closest("[data-fxbought]");
    if (b) fxBuyTick(b);
  },
  true,
);
document.addEventListener(
  "click",
  (e) => {
    const a = e.target.closest("[data-fxai]");
    if (a) {
      e.preventDefault();
      e.stopPropagation();
      S.aiPlan = fxAIOn() ? "" : "on";
      commit();
      render();
    }
  },
  true,
);
document.addEventListener(
  "click",
  (e) => {
    if (fxAIOn()) return;
    // the buttons that open an AI feature open IAm's Plus page instead; the chat's own buttons are never blocked
    const b = e.target.closest('[data-fx="askcard"],[data-fx="thinkcard"],[data-fx="photo"],.fxfab');
    if (!b || (b.id === "fxFab" && fabTap(e) !== "talk")) return; // tucking IAm away or bringing him back needs no AI
    e.preventDefault();
    e.stopPropagation();
    fxChat("");
  },
  true,
);
new MutationObserver(() => document.body.classList.toggle("ai-locked", !fxAIOn())).observe(document.body, {
  childList: true,
});
document.body.classList.toggle("ai-locked", !fxAIOn());
// IAm follows into whichever panel opens or closes
new MutationObserver(iamFollow).observe(document.body, { subtree: true, attributes: true, attributeFilter: ["open"] });
// IAm reads on his own until something needs the family
iamIdle();
document.addEventListener(
  "click",
  (e) => {
    if (!ob) return;
    const d = ob.d,
      t = e.target;
    if (t.closest("[data-obtrack],[data-obb],[data-obint],[data-obcat],[data-obintadd]")) obKeepName();
    const tr = t.closest("[data-obtrack]");
    if (tr) {
      e.preventDefault();
      e.stopPropagation();
      d.unschool = false;
      d.boards = d.boards?.length ? d.boards : ["ncert"];
      d.board = d.boards[0];
      d.subjects = obBoardSubjects(d);
      render();
      return;
    }
    const it = t.closest("[data-obint]");
    if (it) {
      e.preventDefault();
      e.stopPropagation();
      obToggleInterest(it.dataset.obint);
      return;
    }
    const cat = t.closest("[data-obcat]");
    if (cat) {
      e.preventDefault();
      e.stopPropagation();
      // the set above closes as this one opens: keep the header where the finger was
      const top = cat.getBoundingClientRect().top;
      ob.set = +cat.dataset.obcat;
      render();
      const now = document.querySelector(`[data-obcat="${ob.set}"]`);
      if (now) scrollBy({ top: now.getBoundingClientRect().top - top, behavior: "instant" });
      return;
    }
    if (t.closest("[data-obintadd]")) {
      e.preventDefault();
      e.stopPropagation();
      obAddInterest();
      return;
    }
    const bb = t.closest("[data-obb]");
    if (bb) {
      e.preventDefault();
      e.stopPropagation();
      const k = bb.dataset.obb;
      d.boards = [k]; // one board: the plan follows it
      d.board = k;
      d.subjects = obBoardSubjects(d);
      render();
      return;
    }
    const qz = t.closest("[data-obquiz]");
    if (qz) {
      e.preventDefault();
      e.stopPropagation();
      const s = qz.dataset.obquiz;
      ob.quiz = lvqNew(s, d.levels[s] || obCls(d));
      render();
      return;
    }
    const a = t.closest("[data-obqa]");
    if (a) {
      e.preventDefault();
      e.stopPropagation();
      const Q = ob.quiz,
        v = a.dataset.obqa;
      if (v === "stop") {
        ob.quiz = null;
        render();
        return;
      }
      const lvl = lvqStep(Q, v === "1");
      if (!lvl) {
        render();
        return;
      }
      d.levels[Q.s] = lvl;
      d.picked = { ...(d.picked || {}), [Q.s]: 1 };
      ob.quiz = null;
      toast(`${SUBJ[Q.s]}: starting at ${obLvlWord(ob.d)} ${lvl}. You can change it.`, 5000);
      render();
    }
  },
  true,
);
document.addEventListener(
  "click",
  (e) => {
    if (!ob) return;
    const b = e.target.closest("[data-oblvl]");
    if (!b) return;
    e.preventDefault();
    e.stopPropagation();
    const [x, l] = b.dataset.oblvl.split(":");
    ob.d.levels[x] = +l;
    ob.d.picked = { ...(ob.d.picked || {}), [x]: 1 };
    render();
  },
  true,
);
document.addEventListener(
  "change",
  (e) => {
    if (!ob) return;
    const t = e.target.closest("select[data-hpd]");
    if (!t) return;
    ob.d.hpd = { ...(ob.d.hpd || DEF_HPD), [t.dataset.hpd]: +t.value };
  },
  true,
);
document.addEventListener(
  "scroll",
  (e) => {
    const c = e.target;
    if (!(c instanceof Element) || c.id !== "fxintro") return;
    const i = Math.round(c.scrollLeft / c.clientWidth);
    document.querySelectorAll(".fxdots i").forEach((d, j) => d.classList.toggle("on", i === j));
  },
  true,
);
document.addEventListener(
  "click",
  (e) => {
    const l = e.target.closest("#fxlogo");
    if (l) {
      e.preventDefault();
      e.stopPropagation();
      fxHome();
      return;
    }
    const cr = e.target.closest("[data-crumb]");
    if (cr) {
      e.preventDefault();
      e.stopPropagation();
      navPush();
      CRUMBGO[+cr.dataset.crumb]?.();
      return;
    }
    const b = e.target.closest("#backTop");
    if (!b) return;
    if (document.getElementById("fxDlg")?.open) {
      // a unit on a big screen is not a pop-up: back closes it, and the sheet it was opened from comes back
      e.preventDefault();
      e.stopPropagation();
      FXSI >= 0 && !FXDIRECT ? fxMap() : fxExit(true);
      return;
    }
    if (ob?.quiz) {
      e.preventDefault();
      e.stopPropagation();
      ob.quiz = null;
      render();
      scrollTo(0, 0);
      return;
    }
  },
  true,
);
/* Today: no separate date bar; the greeting already says the date */
/* opening a part counts as started straight away (it goes to Plan > To finish > Started) */
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest("[data-fxsee]");
    if (!b) return;
    e.preventDefault();
    e.stopPropagation();
    ui.qs = b.dataset.fxsee;
    ui.tq = "les";
    ui.seg = { ...(ui.seg || {}), week: "next" };
    ui.flash = b.dataset.k;
    tab = "week";
    render();
    scrollTo(0, 0);
  },
  true,
);
/* "Later today" visibly moves the item: it shows at its new time with a note, and sorts there */
/* empty inputs say what to do instead of doing nothing */
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest('[data-act="tfind"],[data-act="invnew"]');
    if (!b) return;
    const id = b.dataset.act === "tfind" ? "tq" : "invName",
      v = (document.getElementById(id)?.value || "").trim();
    if (!v && !(id === "tq" && ui.libq)) {
      e.preventDefault();
      e.stopPropagation();
      sfx("no");
      toast(
        b.dataset.act === "tfind" ? "Type a topic to search for, like volcanoes" : "Type the name of the thing first",
      );
      document.getElementById(id)?.focus();
    }
  },
  true,
);
document.addEventListener("input", (e) => {
  if (e.target.id === "fq" || e.target.id === "tq") findBoxTyped(e.target);
});
document.addEventListener("visibilitychange", trackVisibleTime);
document.addEventListener("visibilitychange", tutVisible);
/* History: every finished part, named clearly (lesson parts of board chapters too, not only whole chapters) */
// To finish: units show all parts and the core path separately
tab = savedTab();
boot().then(() => {
  signInReturn();
  ui.booted = true;
  placeBack();
  linkOpen();
  pickerLost();
  newUnitsFromLink();
  loadReady();
  playEnter();
});

// remember which folds are open, so a tap inside one does not close it when the page is drawn again
document.addEventListener(
  "toggle",
  (e) => {
    const d = e.target;
    if (d?.matches?.("details[data-fold]")) (ui.folds = ui.folds || {})[d.dataset.fold] = d.open;
  },
  true,
);

// the Save button of the parent page comes alive on the first change
document.addEventListener("input", (e) => {
  if (e.target.closest?.(".pform") && !ui.dg) {
    ui.pdirty = true;
    document.querySelector('[data-act="psave"]')?.removeAttribute("disabled");
  }
});

// back where the family was, at once when it is kept on this device (else when its account has opened, above)
placeBack();
