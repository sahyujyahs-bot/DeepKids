# Building a 3D scene: brief for the builder

Read this whole page, then `app/src/js/12-sim-engine.js` (the engine, short) and `app/src/js/12-sims-sky.js` (a finished scene to copy the style from). Also read `CLAUDE.md` at the repo root: its code and content rules apply.

## First, get the right code
Your worktree may start on an old `main` that has no `app/` folder. Run `git reset --hard claude/admiring-edison-xz2zsf` first (your worktree is clean, nothing is lost). That branch has the engine, the tests and the 15 finished scenes. Then `cd app && npm ci`. Everything you write goes in files named in your task; commit on your own branch; do not push.

## The job
You are given scene names, each a numbered entry under a topic heading in one of `app/content/3d_sims/batchNN.md` (find it with `grep -n "### <topic id>" app/content/3d_sims/batch*.md`). Build those scenes so a child can play with them in the app, on a phone, with no AI, no network and no files except the code.

For each scene:
1. Read its entry (Shows, Child can, Teaches, Care) **and** the topic's lesson in `app/content/units/sci/<topic id>.L3.json` (look at `concepts`/`explanations`, `terms`, `experiments`, `misconceptions`/`challenging`) so the words match what the child is learning and the science is right. Where the entry and the lesson disagree, the lesson and true science win; say so in your report.
2. Write it as `SIMS["<id>"] = { title, run(S) { … } }` in **your own file** (named in your task, `app/src/js/12-sims-<name>.js`). Never edit another scene file. Do not edit `12-sim-engine.js`, `11-units.js` or `styles.css`: if you truly need something there, make a small helper inside your own file and tell me in your report what the engine should have.
3. Register it: add the topic to your own `app/content/sims/map-<name>.json`, same shape as `map-sky.json`: the key is the unit id without the level, with the `sci.` prefix (for example `"sci.sky.moon-phases"`), and the value is a list of `{id, title, why}`; `why` is one plain sentence a parent can read. Scene ids must be unique across the whole app: check with `grep -rn 'SIMS\["' app/src/js | grep '<your id>'`.

## What a good scene is
- **The child changes something and sees why.** Sliders, buttons, toggles, dragging to turn the view. One main idea per scene.
- **Say it under the picture** with `S.say(text)`, updated whenever something changes: plain words for ages 6 to 10, short sentences, the idea in the child's terms (no jargon without its plain meaning). Living beings, and cells and molecules that do life's work, are never "it".
- **Honest about what is not true to scale or simplified.** If sizes or distances are drawn wrong so the picture fits, the `say` text states it. Never reinforce a misconception named in the entry's **Care** line.
- **Names on things** with `S.label`. Colours that mean something are explained in the `say` text or a label, never by colour alone.
- **Phone first:** 360 px wide; touch drag turns the view (the engine does it); controls are big enough to tap. Keep it light: use `InstancedMesh` or `Points` for many small things; a few hundred meshes is fine, thousands need instancing; keep `mapSize` of shadows at 1024 to 2048.
- **Reduced motion:** nothing animates on its own when `S.calm` is true; the child steps it by sliders or buttons.
- **Start state is already interesting** (do not open on a blank or static picture), and "Start again" (the engine re-runs `run`) must give the same start.
- **Levels:** the same scene serves L1 to L5 of its topic; keep controls simple, and put anything for older children (numbers, a formula, a graph) behind an extra toggle, off at the start.
- **Do not copy** pictures or code from the web. Draw everything with three.js shapes, canvas textures drawn in code, and sprites.
- **India first where it comes naturally** (Indian places, objects, festivals, scientists), many views, no false simplifying.

## Pieces already built that you should reuse (do not write them again)
All files are in `app/src/js/`; their functions are global, so just call them. Read the header comment of each before using it.
- `12-sims-00-shared.js`: the small pieces every scene uses (`simClamp`, `simEase`, `simMat`, `simRod`, `simTube`, `simArrow`, `simSheet`, `simPicture`, `simDrag`…). Look here first.
- `12-sims-matter.js`: `particleBox` / `particleGas` (real particle physics in a glass box: temperature, plunger, pressure; for solids, liquids, gases, dissolving, diffusion, entropy).
- `12-sims-magnets.js`: `mag*` functions (field of a bar magnet or a current, field-line tracer, compass needles).
- `12-sims-light.js`: `ray*` functions (reflect, refract, trace between mirrors, draw rays) and `LIGHT_MATERIALS`.
- `12-sims-life.js`: `labelledViewer` (turn a thing, tap a part for its name and job) and small helpers (`lifeFlow` moving dots, `lifeMat`, `lifeMesh`, `lifeButtons`).
- `12-sims-mechanics.js`: `pendulum*`, `beam*`, `gear*`, `mechText` (a text panel that can change).
- `12-sims-seasons.js` and `12-sims-sky.js`: Earth, Sun and Moon drawing and orbit helpers.
- Batch 2 added: `12-sims-waves.js` (wave engine: `wave*`), `12-sims-electric.js` (circuit builder: `circuitSolve`, `circuitDraw`), `12-sims-atoms.js` (`ELEMENTS`, `moleculeBuild`, `latticeBuild`, `atomTap`), `12-sims-earth.js`, `12-sims-body.js` (`bodyDots`, `bodyHold`), `12-sims-plants.js` (`plantFlower`), `12-sims-heat.js`, `12-sims-bones.js`. Read the header comment of the file before using a piece.
- Use `mktemp -d` for your own screenshot and scratch files; the shared scratchpad is wiped by other helpers. Do not commit built files (`app/build/template.html`, `app/units/*.json`, `web/public`); commit only your own two files (`12-sims-<group>.js`, `content/sims/map-<group>.json`).
- On a phone the picture is only about 268 px wide: draw big, keep names short, keep on-screen text to 2 or 3 short sentences (children aged 6 to 10).
If you need to change one of these, do not edit it: copy what you need into your own file, and tell me in your report.

## The engine in short (`12-sim-engine.js`)
`S.T` (three.js), `S.scene`, `S.camera`, `S.orbit` (set `target`, `minDistance`, `maxDistance`), `S.gl`, `S.sun` and `S.ambient` (the two lights; you may add your own), `S.calm`, `S.say(text)`, `S.frame((dt, t) => …)`, `S.slider(label, [min, max, start, step], unit, onChange)` (returns `{set}`), `S.buttons([[label, fn(button)], …])` (returns the button elements), `S.toggle(label, startOn, onChange)` (returns its button), `S.label(text, [x, y, z], size)` (returns the sprite; `sprite.userData.set("new words")` changes its words; names near the edge are kept in view for you), `S.inset(camera, label, [x, y, size])` (a second small view). The three.js build only has the classes named in `app/build/three/entry.js` (about 80 common ones plus `OrbitControls`). If you need one that is missing, tell me which and use another way meanwhile; do not rebuild the library.
Controls are added in the order you call them. `run` is called once; set your start state inside it.

## Checking it (do this, do not skip)
Work in your own worktree/checkout. First time only: `cd app && npm ci`.
- Build and check your scenes in a real browser: `ONLY=<id1>,<id2> SHOTS=<an empty folder you made with mktemp -d> sh app/tests/sims.sh` (takes a minute or two; it makes its own data and server). It checks that each scene draws, that each slider changes the picture, that it fits 360 px, that "Start again" works, and that nothing throws.
- **Look at the pictures** (read the PNG files with the Read tool). Check at several slider values and in the states that matter for the teaching (for example, extremes), not just the start. A scene that "passes" but looks wrong, empty, cut off or confusing is not done. Check the science with your own numbers (for example sign of a direction, which side is lit).
- If you want pictures of states other than the start, copy `app/tests/sims.js`'s startup into your own throwaway script in a temp folder (not in the repo).
- `cd app && npm run lint` must pass (ESLint, Prettier, no dead code: every function or constant you add must be used). `npx prettier --write src` formats.
- The test moves each slider to the end it is furthest from, so a slider may start anywhere; every scene needs at least one slider.
- Names and text must be read whole at 360 px: look for labels cut at the edges and for text over the controls or over other text.
- Do not run the full `sh app/tests/run.sh` (it takes 10 minutes; I run it).
- Use your own temp folder (`mktemp -d`) for anything you write outside the repo. Never write to a shared path.

## Handing back
Commit on your branch with a plain message listing the scenes, no model names. Do not push. Reply with: the files you changed, one line per scene (what it does, size you really spent, anything wrong or unfinished), anything in the Care lines you could not honour, anything you want from the engine, and any science question a person should check. Be honest about what you did not test.
