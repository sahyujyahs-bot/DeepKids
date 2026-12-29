/* What every tap does (onAct) and the event dialog */
function playItem(it, toExperiment) {
  // a DeepKids-track unit opens as the unit itself, where the family left off (or at its first experiment)
  if (it.u.board === "unit") return toExperiment ? fxOpenExperiment(it.u.c.unit) : fxOpen(it.u.c.unit, true);
  setTimeout(autoRead, 100);
  track("Lesson: " + it.u.k);
  const st = stepState(it),
    exp = st.findIndex((x) => x.sec === "lab" && x.kind === "exp"),
    lab = exp >= 0 ? exp : st.findIndex((x) => x.sec === "lab");
  openSheet({
    mode: "player",
    s: it.s,
    k: it.u.k,
    n: it.n,
    tot: it.tot,
    bonus: it.bonus,
    i:
      toExperiment && lab >= 0
        ? lab
        : Math.max(
            0,
            st.findIndex((x) => !x.ok),
          ),
  });
}
// logging out: on the website it signs out of Google; in the app it forgets the log-in on this device. The family's
// plan stays with its account
// a family trying the app signs in right where they are: Google opens at once, and they come back to the same screen
function signInHere() {
  try {
    localStorage.setItem(
      "dk-return",
      JSON.stringify({ tab, prof: ui.prof, sheet: ui.sheet ? { mode: ui.sheet.mode, p: ui.sheet.p } : null }),
    );
  } catch (e) {}
  sfx("tap");
  if (window.DK_PLATFORM?.signIn) window.DK_PLATFORM.signIn();
  else window.DK_PLATFORM?.signOut?.(); // no direct sign-in here: the welcome screen has it
}
// back from Google, signed in: the screen they were on is shown again
function signInReturn() {
  let r = null;
  try {
    r = JSON.parse(localStorage.getItem("dk-return") || "null");
    localStorage.removeItem("dk-return");
  } catch (e) {}
  if (!r || window.DK_PLATFORM?.guest || !S.setup) return;
  if (r.tab) tab = r.tab;
  if (r.prof) ui.prof = r.prof;
  if (r.sheet?.mode) openSheet(r.sheet);
  else render();
}
function logOutNow() {
  sheet.close();
  if (window.DK_PLATFORM?.signOut) {
    writeNow()
      .catch(() => {})
      .then(() => window.DK_PLATFORM.signOut());
    return;
  }
  logout().then(() => {
    ui.saved = null;
    toast("Logged out");
  });
}
function onAct(e) {
  if (ob) {
    const d = ob.d,
      t = e.target.closest(
        "[data-ob],button[data-age],button[data-cls],button[data-b],button[data-s],button[data-mode]",
      );
    if (!t) return;
    obKeepName();
    sfx("tap");
    if (t.dataset.ob === "next") return obNext();
    if (t.dataset.age) d.age = +t.dataset.age;
    if (t.dataset.cls) d.cls = +t.dataset.cls;
    if (t.dataset.b) {
      track("Board: " + t.dataset.b + (t.dataset.way ? " (" + t.dataset.way + ")" : ""));
      const was = d.board;
      d.board = t.dataset.b;
      d.unschool = t.dataset.way === "unschool";
      if (d.board === "none") d.plus = true;
      if (d.board === "waldorf") {
        d.mode = "books";
        d.subjects = ["wml", "hin", "wart", "sci"];
        d.days = { ...DEF_DAYS, ...(d.days || {}), hin: [1, 2, 3, 4, 5] };
      } else if (was === "waldorf") {
        d.subjects = ["math", "eng", "hin", "sci"];
        d.mode = "booksplus";
      } else d.subjects = d.subjects.filter((s) => !WFS.includes(s));
      // the DeepKids track teaches only the subjects written for it
      if (d.board === "combined") d.subjects = [...DK_OPEN];
    }
    if (t.dataset.mode) d.mode = t.dataset.mode;
    if (t.dataset.s && subjOpen(d.board, d.boards, t.dataset.s)) {
      const s = t.dataset.s;
      d.subjects = d.subjects.includes(s)
        ? d.subjects.filter((x) => x !== s)
        : [...d.subjects, s].sort((a, b) => SUBJ_KEYS.indexOf(a) - SUBJ_KEYS.indexOf(b));
    }
    return render();
  }
  const b = e.target.closest("[data-act]");
  if (!b) return;
  const a = b.dataset.act,
    k = b.dataset.k;
  // every tap answers: a handler that plays no sound of its own gets the soft tap
  const heard = sfxCount;
  ACT[a]?.(b, e, a, k);
  if (ACT[a] && sfxCount === heard) sfx("tap");
}
/* Buttons whose data-act is built at run time, so they have no one home file */
Object.assign(ACT, {
  track(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "track" });
  },
  school(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "school" });
  },
  ioskipday(b, e, a, k) {
    const date = b.dataset.date,
      it = dayPlan(date).find((i) => i.id === b.dataset.id),
      act = b.dataset.act;
    if (!it) return;
    const key = date + "|" + it.id;
    if (act === "iofin") {
      if (it.u.board === "unit") unitMarked(it.u.c.unit);
      const whole = logSession(it.u, "plan", it.n) || it.u.board === "unit";
      whole ? celebrate() : smallWin();
      toast("Marked as done");
    } else if (act === "ioskip") {
      logSession(it.u, "skipped", it.n);
      sfx("flip");
      toast(`Skipped`);
    } else if (act === "iosnz") {
      S.snz = { ...(S.snz || {}), [key]: nowMin() + 60 };
      sfx("flip");
      toast("Okay, later today");
    } else if (act === "iodone") {
      S.tl[key] = Date.now();
      sfx("ok");
    } else {
      S.tl[key] = "skip";
      sfx("flip");
      toast("Skipped " + (date === today ? "today" : "that day"));
    }
    if (ui.sheet?.mode === "iopts") goBack();
    commit();
  },
  qgame(b, e, a, k) {
    openSheet({ mode: "qgame", u: b.dataset.u, g: b.dataset.g });
  },
});
ACT.delprofile = ACT.delprofileno;
ACT.iofin = ACT.ioskipday;
ACT.ioskip = ACT.ioskipday;
ACT.iosnz = ACT.ioskipday;
ACT.iodone = ACT.ioskipday;
/* event dialog */
const pick = document.getElementById("pick");
function openPicker() {
  document.getElementById("pickList").replaceChildren(
    htmlToEl(
      // what could have been explored: the chapters of the family's boards, or on the DeepKids and Unschooling tracks the DeepKids topics
      everyUnit()
        .filter((u) => (onBoardTrack() ? u.board !== "combined" : u.board === "combined"))
        .map(
          (u) =>
            `<button class="unit ${subjClass(u.subj)}" style="grid-template-columns:44px 1fr" data-k="${u.k}"><span class="no">${/^\d+$/.test(u.n) ? u.n : esc(SUBJ[u.subj][0])}</span><span><b>${esc(u.title)}</b><br><span class="xs muted">${SUBJ[u.subj]} · Level ${u.level}</span></span></button>`,
        )
        .join(""),
    ),
  );
  sfx("tap");
  pick.showModal();
}
// Enter and the space bar press what looks like a button and is not one of the browser's own (a row that opens, a bead)
function keyPress(e) {
  if ((e.key !== "Enter" && e.key !== " ") || !e.target.matches?.('[role="button"]:not(button)')) return;
  e.preventDefault();
  e.target.dispatchEvent(new MouseEvent("click", { bubbles: true, cancelable: true }));
}
