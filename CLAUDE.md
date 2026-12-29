# DeepKids

A homeschool app for Indian families with children aged 6 to 10 (app.deepkids.in). This repository also holds the shop website files at the root (www.deepkids.in); the app lives in `app/` and its website build in `web/`.

## Live branch (read before pushing anything)
`claude/homeschooling-app-india-83y794` is the live branch: it deploys to app.deepkids.in. Finished work goes there, as a small change on top of it (cherry-pick your commit; never merge another branch in whole). After the cherry-pick, and before the push, run `cd app && npm run names` (about a minute) and the scene test for any scene you added on that live-based build: another session may have renamed a shared helper your branch still has, and your own branch cannot show it. Never push to `main`, `livefix` or the `backup/*` branches. The founder has said this overrides any default of staying on your own branch, but still tell her what you pushed.

## Where things are
- `app/src/`: the app's source. `index.html` is the page shell, `styles.css` is the one stylesheet, and `js/*.js` is the code, one file per feature (`07-day-plan.js`, `13-today.js`, `11-units.js`…), joined in file-name order into one script that shares one global scope.
  - Put a function in its feature's file. Functions can go anywhere; a `const` that is computed while the page loads must come after what it reads (the build order is the file order).
  - `22-startup.js` holds everything that runs at load (event listeners, timers, `boot()`), in the order it must run. Add new wiring there, with the handler written as a named function in its feature file.
- `app/content/`: lessons and units (JSON), plus the rules for writing them (`PHILOSOPHY.md`, `TRACKS.md`, `WRITING.md`, `DESIGN.md`, `units/SPEC_UNIT.md`).
- `app/build/`: Python scripts that turn content into `data.json`, and `build_app.py`, which builds the app.
- `app/tests/`: browser checks (Playwright).
- `web/`: the website build (`build_web.py`) and its platform layer (`web/src`).

## Build, check, ship
```
python3 app/build/trim_art.py          # after adding unit pictures: measures them so the app shows each whole, without margins
python3 app/build/combined/build.py   # content -> data.json (after changing units)
python3 app/build/build_app.py        # app/src -> app/index.html + app/build/template.html
python3 web/build_web.py              # -> web/public (deployed to app.deepkids.in on push)
cd app && npm run lint                # ESLint (0 problems) + Prettier check
sh app/tests/run.sh                   # every family type, every button, and a unit worked through, in a real browser
```
- A change to how anything looks or behaves: run `sh app/tests/run.sh snapshot /tmp/before` before the change and the same with `/tmp/after` afterwards, then compare the folders. Screens are reproducible to the pixel, so any difference is real.
- `app/index.html` and `app/build/data.json` are built files kept out of git (over Cloudflare Pages' 25 MiB file limit, which fails the www.deepkids.in deploy). Rebuild them with the commands above; never commit them.
- Never commit live user data, keys or phone numbers.

## How to write the code
- **One source.** Change `app/src`, never the built files (`app/index.html`, `app/build/template.html`, `web/public`). Don't patch code by string replacement in a build script, and don't wrap or reassign a function to change it: edit the function itself.
- **Button labels never wrap.** `.btn` and `.link` are `white-space: nowrap`: write short labels, and stack buttons in a column when the space is narrow.
- **CSS in one place.** All styles go in `app/src/styles.css`, using the tokens in `:root`. Don't add `<style>` blocks or CSS strings in JS (printable documents that open in their own window are the one exception). Prefer a class over a long inline `style=""`.
- **Say it once.** Before writing a helper, search for one that exists (`esc`, `icon`, `blob`, `toast`, `sfx`, `unitBy`, `fxSt`, `dayPlan`…). If the same logic appears twice, make it one function and call it from both places.
- **Simple and surgical.** Change only what the task needs. No speculative options or abstractions. Remove anything your change leaves unused: functions, variables, CSS rules.
- **Tests first for behaviour.** When fixing a bug, reproduce it in the browser first (a short Playwright script), then fix it, then show the check passing.
- **Every button does what it says.** After UI changes, `clickall.js` must report nothing new.
- **Names:** say what a thing is or does (`lessonsGoing`, `fxWeekList`). The `fx` prefix marks the newer DeepKids-track layer.
- Match the surrounding style. Prettier formats everything (`npm run format`, 120 columns).
- **Nothing dead.** `npm run lint` also runs `app/build/check_dead.py`: a function, constant, CSS class or button action that nothing uses fails the build. Remove it rather than silence the check.
- **Sizes come from the steps.** Text uses a role (`--t-*`), a corner uses `--r-sm … --r-card` or `--r-pill`, a gap is one of 0 2 4 6 8 10 12 14 16 20 24 32 56. `npm run lint` refuses any other.
- **One rule per selector.** Define a CSS selector once, in one place; don't add a second `.btn { … }` lower down to override the first. If a rule needs to differ in one screen, give that screen a class (`.fxdlg .btn`), not a copy.

## How the app fits together (read before changing behaviour)
- **Screens:** `tab` (today, plan, library, progress…) is drawn by `render()` in `20-navigation.js`; each screen is one `*View()` function in its feature file returning HTML. A sheet (`ui.sheet`, `openSheet`) or the unit dialog (`fxDialog()` in `11-units.js`) sits on top.
- **Buttons:** every button carries `data-act="name"`; its handler is `ACT.name(b, e, a, k)`, added by the feature file that draws the button (`Object.assign(ACT, {...})` at the end of the file). The one click listener in `21-actions.js` looks the name up; aliases (`ACT.x = ACT.y`) sit there too. Data the handler needs goes in `data-*` on the button, never in global variables. Unit-dialog buttons use `data-fx` and `fxClick` instead.
- **State:** `S` is the family (saved by `commit()`; `save()` writes without redrawing), `ui` is what's open on screen (never saved), `DATA` is the content bundle. Progress on DeepKids units lives in `S.fx` through `fxSt()`; lesson progress in `S.progress` through `statusOf(key)` and `rank`.
- **Days:** `dayPlan(date)` in `07-day-plan.js` is the one place that decides what a day holds; everything else (Today, Plan, reminders, the first-week guide) reads it. It is cached per render (`_planMemo`), so call it freely. Work outside a drawing that reads it many times (a tap, the bell) goes in `readOnce()`, or it is worked out again each time and the tap is slow.
- **The order of lessons** (`06-order.js`) is decided once: `plannedUnits(s)` gives what the family put first (`S.next`), then the child's own level with their interests in between, then harder, then easier, and never a lesson before one it builds on (`links.pre`, from `prerequisites` in `app/content/curriculum/*.json`; fill it in for every new unit). For Unschooling, `uwDays()` in `13-today-widgets.js` works out the next 14 days of cards. Today, prep, shopping, Coming up and the calendar all read these; never work out an order anywhere else. A lesson of another level carries `highTag()`.
- **One action, one function, called from everywhere:** a lesson goes into Up next through `planLesson`, `qPlace` (first, soon, last) or `qFront` (several), and out through `qOut`; a chapter is finished by `chapterMark`, a part of a unit by `partMark`, a worksheet by `wkMark`, any other work by `workMark`; `isDone(k)` says whether a lesson is finished. Never write `S.next`, `S.progress` or `S.fx.done` from a screen. All of it must work for any subject: `tests/newsubject.js` opens a made-up one.
- **Things that take days** (projects, experiments, stream builds; `14-checkins.js`): the family starts one, `checkIns(date)` gives each day's step and what to look at, a missed step waits, and the last one finishes it (done, and in History). Every screen draws them with `checkRows()` or `runCard()`.
- **Lists follow the plan:** Shopping, prep and the bell read the day's lessons through `upcoming()` and `sideSessions(date)`; anything new a day can hold must be in one of the two. `tests/listsfollow.js` lives eight days on every track and compares them.
- **Two tabs open at once** share one family: every save goes through `hereWrite()`, and what another tab wrote is joined by `otherTab()` (`05-storage.js`, `tests/twotabs.js`).
- **Main track and level:** `S.main[subject]` is what the plan follows; it changes only in Profile (`pathSync()`) or when a level is finished (`levelUp()`). Earlier ones wait in `S.mains` with their own order. Shuffle is a step in `S.step`, for today only, and Back undoes one.
- **Typed plans** are read in `07-plan-reader.js` (dates, ranges, every other week, cancelled, moved). `offDays()` are the days a trip, a holiday or an unwell day pauses; lessons move forward. After any change to it, add the sentence to `tests/planread.js`.
- **Before any change to the plan:** `tests/families.js` lives ten days with eleven pretend families and fails on a wrong level, a lesson out of order, or a day that is not what the evening before showed. Add a family when a new kind of choice appears.
- **Search results** and matches for something added come from `levelGroups()` and `contentGroups()`, drawn by `hitFolds()`: the child's level, higher, lower, then streams, lens, questions, games, trivia, journeys, papers.
- **Streams:** the fifth tab (`12-stream.js`; the code still says `stream`), things to make by hand apart from lessons. Origami is first: `app/content/stream/origami.json` holds each build as a list of folds (a line and the corner that moves), and the app folds the paper itself to draw every step. Add a build by writing its folds; never paste in a picture of steps. Every other stream (`coding.json`, `codes.json`…) gives each picture as what it shows (a grid and its path, cards, beads, Morse letters, a cipher wheel) and `codePic` draws it. A new stream is one content file, its name in `app/build/combined/build.py`, and one entry in `STREAMS`.
- **AI:** go through `SAMPLE.json(prompt, { modelTier })` only; tiers are `quick` (Haiku) and `default` (Sonnet). The server (`web/supabase/functions/claude`) checks the sign-in, Plus, and the 80-calls-a-day cap. When it fails, show `aiError(e)`.
- **Redrawing:** `render()` and `renderSheet()` give the whole screen as HTML, and `redraw()` (`20-redraw.js`) changes only the parts that differ, so what is left alone keeps its place, its animation and its video. A row that must be told apart from its neighbours needs an `id` or a `data-*` of its own.
- **Sharing** (`12-share.js`): `shareBtn(key, title)` sends a thing's public page under `/learn/` (written by `web/*_pages.py`), and that page's button (`/?open=<key>`) opens that very thing in the app, for someone not signed in too: they get that one thing in full with a bar to sign in (`VISIT`), and it opens again after sign-in and set-up (`linkOpen`). A new kind of thing needs its key in `keyInfo`, its address in `SHAREPATH` and its pages; `tests/share.js` checks every address. After adding a stream build, run `node app/build/stream_covers.js` for its picture.
- **Reactions:** `smallWin()` (a chime and sparks at the finger) for a small thing done; `celebrate()` (confetti) only for a whole lesson or unit. Check `motionOff()` before moving anything from code.
- **Content comes in parts** on the website (`app/build/parts.py` splits, `02-parts.js` puts back): first a light list of everything, then the family's own class, then the rest. A lesson not here yet has `c.p.part` and empty days; `partsWait()` holds a screen until what it needs is in, so views need no checks of their own. A new screen that reads inside streams, journeys or book lessons must be known to `partsOfScreen()`; a field a list needs before that goes in `LIGHT`.
- **3D scenes** (`12-sims-*.js`) are built into a file of their own, loaded by `scenesLoad()` when the first scene opens; nothing outside those files may call into them at start. Their shared helpers are in `12-sims-00-shared.js`.
- **Answers:** every quiz, unit question and refresher answer is saved by `qRecord()` in `S.qa`, and nowhere else.
- **What we know about the child** (`15-learner.js`) is worked out each time from what was done, never stored: `kidLines()` for the page, `kidSay()` for IAm (without the name), `whyNext(u)` for the reason beside a lesson, `weekNote()` for the weekend. Only the family's corrections are saved (`S.kidNo`).
- **Goals** (`14-goals.js`): one of each kind at a time in `S.goals` (`learn`, `habit`, `grow`; the ones that are over in `past`). A learning goal is a list of lessons and a date: setting it only puts them at the front of `S.next`, so the day plan needs no rules of its own (`goalPlace`, `goalUnplace`); a habit is a row of the day (`habitItem`, ticked in `S.tl`); what a parent noticed is in `S.goalNotes`.
- **Refresher:** `S.rfm[lesson]` holds how many days went well and how long to wait; `rfBack()` says when a lesson is due. Mastered is 5 right on two different days.
- **Fonts** are our own files in `app/content/media/fonts`; no page asks Google for them.
- **Helpers you should already know:** `esc` (always, for any text put in HTML), `icon`, `toast`, `sfx`, `newId`, `setSheetTitle`, `unitBy`, `fmt`/`iso`/`parse`/`addDays`, `subjClass(subject)` for the subject colour class.

## Content and product rules
- **Writing, reviewing or rewriting a unit? Read `app/content/WRITER_BRIEF.md` and nothing else.** It holds every rule (philosophy, writing, play-test, file format, required and optional parts, roots). The older long docs and the cards in `app/content/writer/parts/` are detail only; open one only if the brief sends you there.
- **Reviewing a unit? Read `app/content/REVIEW_BRIEF.md`.** One thorough reviewer, who also fixes what is wrong, using `python3 app/build/review_packet.py <unit id>`. No chain of checkers and rewriters. The writer uses the same tests first.
- Models to learn the feel from, one per level: `app/content/writer/EXAMPLES.md`.
- Run `python3 app/build/validate_unit.py <file>` as you write: it checks most rules (no age-gating, no false simplifications, perspectives and open questions, sizes) and says what to fix.
- Two tracks: the DeepKids track (topic-led) and the board track (chapter-led, with the DeepKids layer). Waldorf is a teaching style, not a board. See `app/content/TRACKS.md`.
- **Every science unit is tagged with the interests it suits** in `app/content/interest_units.json` (interest → topics, subtopics or single units, most fitting first). A new subtopic needs adding there: the build names any unit with no interest, and `kidlevel.js` fails. A child is served their own level first, then the nearest; a higher one carries `highTag()`.
- **Every Streams activity is tagged too**, in `st` in `app/content/interests.json` (a whole stream, or `stream.activity`), and is served by level in the same way (`uwMakePool`, `aboveTag()`). Lenses go by interest only, never by level: `for` in the lens or journey names its interests, and so does `for` on each why question (`app/content/seo/howandwhy.json`).
- Units are full depth: roots with a `deep_truth`, and required, recommended and optional parts (`app/build/validate_unit.py` must pass).
- Plain writing that a parent and child understand; no poetry where understanding is needed (`app/content/WRITING.md`).
- **Our philosophies apply to everything we make or say**: units, lessons written for families on request (`app/content/writer/LIVE_BRIEF.md`), IAm chat, notifications and emails, videos, and anything an AI writes for us. Living beings, and the cells and molecules that do life's work (RNA, DNA, viruses), are never "it". Not human-centred, not patriarchal, India first, underdogs credited, many views, no false simplifying, no age-gating.
- Images must be free (never paid) and carry a credit: public domain, CC0, CC BY, or a free-licence photo site that allows use in an app (Unsplash, Pixabay, Pexels, Wikimedia Commons, Openverse, iNaturalist, NASA, Cleveland Museum of Art). The photographer's name and the site are named wherever the picture is shown. Never share-alike or non-commercial pictures. AI-made pictures are fine, credited as such. Ask every picture site politely: one request at a time, a pause between requests (`app/build/free_images.py` does this for its sources). Non-commercial or share-alike books are reference only: never copy their text. Copyrighted books go in the private books repository. Personal essays are not published.
- Design: the notebook and night sky look in `app/content/DESIGN.md`. Universal and vibrant first, Indian touches only where they come naturally. It must not look like a generic AI app.
- **Membership and credits.** The whole app is a membership: a free first week, then a subscription that renews by itself (`app/src/js/17-ai.js`). AI credits are a separate top-up, only for the AI features. Public pages (website, search) show a free preview of a unit and send people to try the full app for the free week; the full unit and the day plan are for members.
- **Without AI first.** Every feature works on the phone without AI for every family, paid or not (word matching, the activity library, the phone's own reading). AI only for what truly needs it (reading photos, checking worksheets, chat, writing new material), and then the cheapest model that does the job well, sending only what's needed.
- The founder is not a programmer: keep replies short and plain.

## Spending (the founder pays for every token)
- Helpers (agents, workflows) never use Opus. Use Haiku for simple checks and lookups, Sonnet for writing, drawing and review. Set the model on every helper explicitly.
- Before starting any helper job, of any size, ask the founder which model to use (suggest one), and say how many helpers and a rough cost. Wait for her answer.
- Run big jobs in small batches (about 10 units at a time) so they can be stopped.
- Prefer one combined preview over many screenshot rounds.
- **When a new subject opens (Maths, History…): revisit the Unschooling Today board.** It is built for Science only: two interests a day, one unit each, one paper, one project, one new idea (see `app/src/js/13-today-widgets.js`). Ask the founder how it should work with several subjects, and remind her of this.
