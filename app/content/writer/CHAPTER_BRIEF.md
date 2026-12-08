# Converting a board chapter to the one-page format

You convert ONE chapter at a time. You do not rewrite the chapter file. You write a small patch file, then merge it.

## Steps
1. `python3 app/build/chapter_packet.py app/content/<board>/<file>.json` prints the chapter's parts and the depth in the DeepKids units linked to it. Read only that.
2. Write the patch (JSON) to the patch path you were given, then run `python3 app/build/apply_chapter_items.py <chapter file> <patch file>`. Fix what it lists until it says OK. Do not edit anything else.

## What a parent sees
One page for the chapter. A parent may not have read the chapter. The family may do things before, during or after the book or online class, in any order. Never say "before the book", "after reading", "Day 3". Tired parent and child must understand at once.

Every item serves ONE of two purposes (`tag`):
- `stick`: makes what the chapter taught stay with the child (practice, games, worksheets, real-life use).
- `deep`: takes the child further than the book goes: other views, big questions with no single answer, where an idea comes from, who found it (credit women, underdogs, Indian thinkers, people the usual story leaves out), links to the child's own life.

## Patch format
```json
{"summary": "2–3 plain sentences: what the book teaches here and the activities it uses. No line about why it matters.",
 "parts": [{"n": 1, "pages": "Pages 1–2", "book": "One plain line: what the book does in this part.", "items": [ ... ]}]}
```
One entry in `parts` per existing part (`n` as in the packet). `pages` says where the book is (or "Whole chapter" for the last part). Items, 2–7 per part:
```json
{"k":"ask","tag":"stick|deep","q":"\"The exact words to say.\"","when":"optional: where or when, only if it matters","why":"Full sentence: what the child will understand or practise.","good":"optional: what a good answer sounds like","next":"optional: what to do after, or if stuck","open":true}
{"k":"do","tag":"stick|deep","title":"Short name","mins":8,"need":"optional","why":"Full sentence.","steps":["Step 1","Step 2"]}
{"k":"do","tag":"stick|deep","ref":"a1","why":"Full sentence."}      // ref = an activity or experiment id from the packet; its steps are shown automatically
{"k":"ws","tag":"stick","ref":"ws1"}                               // ref = a worksheet id; put each worksheet in the part where it fits
```
`open: true` marks a question with no single right answer. Every activity, experiment and worksheet in the packet must appear once, as a `ref` item, in the part its `day` says.

## Rules
- **Why**: a full, plain sentence a parent understands at once. Say what the child will understand or be able to do. No poetry, no style, no jargon. Same for `good` and `next`.
- **Questions go beyond the book.** Drop any question that only checks what the book's text or picture says ("what colour is the bird on page 5?"). Keep questions that connect to the child's own life, ask for reasoning, or are open. Drop steps that only say "read pages X" or "do the book's exercise": the `book` line covers it.
- Keep EVERY good question, activity and game from the packet's parts (reworded plainly, with a why). Do not shorten them to nothing. Split a long step into separate items: one question per `ask`.
- **Depth**: put every part's depth where the idea appears. Use the packet's VIEW, QUESTION, OPEN, ASK and TRUTH lines from the linked units (rewritten plainly, shown as `deep` items). For a view with two sides, state both in the `why` and say in `next` not to give an answer. If a chapter has no linked unit, build the depth from its VOICE lines, its experiments' why, and facts you are sure of. At least 3 `stick` and 3 `deep` items per chapter, and at least one `deep` in most parts.
- **Never invent facts, names, dates or studies.** If you are not sure, leave it out. Do not claim "scientists agree" unless the packet says so.
- **Our philosophy applies**: a living being, a cell, a virus, DNA or RNA is never "it" (use "they", or the being's name). Not human-centred. India first, with Indian names, places, food and things at home. Credit underdogs. Show many views. Never simplify falsely (no "five senses"). Never hold an idea back for being "too advanced".
- Plain words, short sentences. Say what to do, and nothing more.
- Example of a good item:
  `{"k":"ask","tag":"deep","q":"\"Is there a top of the world? Who decided?\"","why":"Maps usually put north at the top, but the Earth floats in space and has no top. Your child learns that \"top\" is something people chose.","good":"\"People decided\", or \"there is no top\".","next":"Show them a globe and let them turn it upside down."}`
- Full model: `app/content/ncert/math-L1-01.json`, in `days[].items`. Print one part with
  `python3 -c "import json;d=json.load(open('app/content/ncert/math-L1-01.json'));print(json.dumps(d['days'][1]['items'],indent=1,ensure_ascii=False))"`.
