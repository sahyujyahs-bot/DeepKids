# The tired-mom dream reel: brief for the new chat (read this first)

Founder: she/her, not a programmer, pays per token. Short plain replies. No helpers/subagents without her yes (ask model, count, rough cost first). Never Opus for helpers. Read `app/content/video/VIDEO_BRIEF.md` (her golden rules: picture first, voice says the words, animation shows what is said at the moment it is said, show stills before building, slow enough to read) and `CLAUDE.md`. An earlier attempt in another chat "didn't come out well" (no files from it are in the repo). Start fresh.

## The story (her words, tidied)
1. **Day, dining table.** A tired mom sits at a dining table, books all around, laptop open, planning her homeschooling. Daylight.
2. **She falls asleep** on the chair, upper body sprawled on the table.
3. **Dream begins.** Dream scenes bleed into one another, one after another:
   - **a. DNA world:** she and her daughter experience a DNA world, awed.
   - **b. Rowing boat:** blends out of (a). They row a boat; a tree on the shore moves *backwards*, opposite to their rowing (relative motion, same idea as the speed unit).
   - **c. Giant 3D numbers:** they push the huge numbers around, throw them, laugh (Tom-and-Jerry slapstick joy).
   - **d. Chemistry:** lab coats and goggles; a chemical erupts like a volcano.
   - **e. IAm arrives** (the app's animated guru, see below) and says "Try app.deepkids.in".
4. **She wakes**, smiling, refreshed and pumped, pulls the laptop closer, **types app.deepkids.in**. End on the typed address.

## The look she wants
2D cartoon, "like our Tom and Jerry" (squash and stretch, bouncy, readable acting) **but the dream part a little trippy and bleeding into each other, like the film *Waking Life*** (wobbling "boiling" lines, painted flat colour that sloshes and drifts, scenes melting into the next one, objects turning into objects of the next scene). Real life (scene 1, 2, 4 end) is calmer and cleaner; the dream gets looser and wilder.
Format: **vertical 1080x1920, 30 fps (draw on twos = 15 drawings a second)**, about 60 to 75 seconds, music + sound effects, her own voice or an Indian-English voice only for IAm's last line (she will record if needed; do not invent her script).

## Is it possible? Honest answer to tell her
- The trippy, melting, boiling-line, bleeding-scenes look: **yes, very doable in code** (it is mostly motion, wobble and transitions).
- Tom-and-Jerry-grade character acting: **partly**. Expect charming limited animation, rigged flat-vector characters with squash and stretch, not hand-drawn feature quality. Keep acting simple and strong (big poses, holds, smears).
- Cheapest safe route: **prove the look on ONE still, then ONE 5-second test shot, get her yes, then build all scenes.**

## Tools you have (check what is actually connected in your session)
- **Our own pipeline (proven, in the repo):** `app/content/video/speed/` = `film_vertical.html` (three.js 0.187 toon "Ink and Toon" look, outlines, `seek(t)` driver, DOM labels), `renderv.js` (Playwright, 4 parallel workers, frames to jpg), audio scripts (`mkaudio8.sh`, `normlin.py` fixed-gain loudness, `music.py` original generated music with chimes), `mkvo2.py` (voices), `README.md`. Render: needs `npm i three playwright` next to the html, `python3 -m http.server 8801`, then 4 workers, then ffmpeg (15 fps frames -> 30 fps). Chromium is preinstalled. Loudness: use fixed-gain two-pass (`normlin.py`), never plain dynamic loudnorm on quiet starts (it boosts silence into noise).
- **Skill `anidoodle:anidoodle`:** code-drawn stills, films, explainers in 31 styles, keeps a character identical across shots (read its `character-consistency` and `drawing-process` notes via the skill). Likely the best base for the 2D cartoon characters and the wobbling "boiling" line.
- **The free plugin she found (GrowKaz Stickman Studio):** third-party, **no licence file, so do NOT copy it into this public repo**. She can re-upload it to your chat. Read-only look found it is a code-drawn stick-figure video pipeline (Whisper timing, three.js + canvas, rig2d character rig, 5 styles, generated music/SFX). **Use it only for ideas** (its rig and shot-planning approach); stick-figure look does not fit a cartoon mom and daughter.
- **Connectors seen in the previous session (use only if they are connected for you and only when they beat code):** Canva (`generate-image` then `create-design`/export; her monthly allowance, count unknown), OpenArt (Starter plan, only ~45 credits, a 5 s clip costs 25 to 40 credits, so images only, ask her first, and ask which project/folder), Unsplash (free photos and illustrations, no video), Figma (generate image / vector illustration), HyperFrames by HeyGen, Stewdio, Excalidraw, tldraw, Google Drive. Image/video generators cost her credits and drift between shots, so use code for anything that must stay consistent (the two characters, IAm).
- **IAm (animated guru):** `app/content/media/ui/iam.webp`, `iam-read/shift/glance/reach/lift.webp` (343x404 poses), `iam-blink.webp`, `iam-talk.webp`; overlay positions in `app/src/styles.css` (`.iamblink` left 40.46% top 12.24% width 18.68%; `.iammouth` left 43.08% top 21.66% width 14.01%); pose logic in `app/src/js/17-iam.js`. See `film_vertical.html` end scene for a working example (blink + talking mouth).
- **Look rules:** `app/content/DESIGN.md` (notebook and night sky; vibrant; must not look like a generic AI app). Philosophies apply (India first; women lead; no human-centred or patriarchal framing; living beings are never "it"). Mom and daughter should look Indian, warm and specific, not stock.
- Fonts/tools available in the container: ffmpeg, node 22, python3 with numpy/scipy, `faster-whisper` (pip), Piper, `edge-tts`, `gTTS` (edge-tts needs `HTTPS_PROXY` passed as `proxy=` and `SSL_CERT_FILE=/root/.ccr/ca-bundle.crt`).

## How to make the "bleed" (suggested techniques, all code)
- **Boiling line:** redraw every stroke each frame with small seeded noise offsets (re-seed every 2 frames) so lines wobble like rotoscope.
- **Painterly flat fills + paper grain**, colour drift: slow hue/lightness wander per shape; a soft "wet edge" darker outline on fills.
- **Scene-to-scene melts:** (1) shape morph: interpolate SVG paths so one object *becomes* the next (DNA ladder rungs become oars; the river lines become the number line; the numbers' bubbles become the flask bubbles); (2) liquid wipe: a noise-driven mask (feTurbulence + threshold, or a small WebGL shader) that spreads colour from one scene into the next; (3) shared element held on screen across the cut (the daughter's hand, a floating page).
- **Dream physics:** gravity wobbles, scale drifts, floating books, table wood-grain turning into DNA, laptop glow turning into the sun.
- **Camera:** slow drifts and dollies on a 2.5D multi-plane (layers at different depths), whip pans on transitions.
- **Sound:** real-life ambience (room tone, a clock) fades into airy dream music with bell chimes at each bleed; a soft "thud and breath" when she falls asleep; typing clicks at the end. Keep everything under -1.5 dBTP and about -16 LUFS final.

## Plan (small steps, ask before each spend)
1. One short paragraph to her: what you will draw and show first.
2. **Look test:** ONE still of scene 1 (tired mom at table, books, laptop) in the chosen style, plus ONE still of the dream (DNA world with mom and daughter). Show her; get a yes.
3. **Storyboard sheet** of all beats with start/end times, what melts into what, camera, sound. Wait for her OK.
4. **One 5 s test shot** of the first bleed (sleep to DNA world). Wait for her OK.
5. Build all scenes, render vertical, mux sound, send her the mp4 (`SendUserFile`) plus a contact sheet. Commit source under `app/content/video/dream/`; push only to branch `claude/homeschooling-app-india-83y794`, no pull requests.
6. Keep her token use low: short replies, do not re-read big files, render with the 4-worker method.
