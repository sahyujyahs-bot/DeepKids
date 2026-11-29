# Adding board points into an existing unit (read all of this, it is short)

You are adding a few missing points into units that are already written and good. Be a careful editor, not a rewriter. Never remove or shorten what is there.

## Tools (run with Bash from /home/user/DeepKids)
- `python3 /home/user/DeepKids/app/content/writer/pipeline/unit_peek.py digest <unit id>` shows the unit's map: explanation cards by number, terms, quiz, worksheets, hands-on parts.
- `python3 /home/user/DeepKids/app/content/writer/pipeline/unit_peek.py show <unit id> <path>` prints one part in full (for example `explanations.3`, `quiz.2`, `worksheets.0.items.2`, `story`). Read only what you need; units are very long. Never print a whole unit.
- Write your changes as a patch file `/home/user/DeepKids/app/content/writer/pipeline/patch/<unit id>.json`, then run `python3 /home/user/DeepKids/app/content/writer/pipeline/apply_patch2.py /home/user/DeepKids/app/content/writer/pipeline/patch/<unit id>.json`. It applies the patch, runs the unit checker, and restores the unit if the checker fails. Read its message, fix the patch, run again. The format is at the top of apply_patch2.py (insert / append_text / set, plus "dropped" and "leftover" lists).

## For each unit
1. Run digest. Then for each point on the edit list decide: **fits** (belongs in this unit's topic and level), **already there** (check with `show` on the likely cards; if the fact is already taught, drop it and say where), or **does not fit** (goes in `leftover` with a one-line reason; do not force it).
2. A fitting point goes **in the right spot**: next to the card that already teaches the neighbouring idea, so the order of ideas still flows (what comes before it prepares it; what comes after still follows). Prefer a few sentences added to an existing card (`append_text` on its description, or a new example in its `examples` list) when it is one fact or example. Add a new card only when it is a real idea of its own; then copy the shape of the neighbouring card (concept, status, definition, description, examples, perspectives, art).
3. **Every added point must reach the quiz and the worksheets.** Add at least one quiz question for it (copy the shape of the unit's own questions: t, p, opts, a, why, outcome; reuse the nearest existing outcome number). Add one item to the worksheet where it fits best (core, stretch or challenge; use the unit's own item types). Several small points that sit together may share one question. A new word gets a flashcard in `terms` (term, meaning, example, art) in a sensible place.
4. A hands-on point (an activity or a test) goes as extra steps in an existing activity or experiment when it fits. If it needs a new activity, add one with an id like the unit's other ids, with materials a family can get; list anything to buy in the unit's `buy` list in the same shape.
5. If the point is about something science has no final definition of (energy, time, space, life, consciousness, matter, gravity), say so in one plain sentence.

## How to write (these decide whether your work is kept)
- Plain words a tired parent and a child can follow at the first read. Every word a child may not know is explained the first time. Say what a thing is before using it. No poetry where understanding is needed.
- One idea per sentence. Real facts, names, numbers with units, and the era for any date. No abstract nouns doing the work of facts.
- Do not repeat what is already in the unit. Do not add filler.
- Keep the unit's voice and level (the class number in the unit id). India first, with Indian examples and foods and places; many views where there are many; underdogs credited; no age-gating; living beings and cells are never "it".
- Do not invent facts. If you are not sure of a number, leave it out or say "about". For the board's dated facts (old counts of moons and so on), teach the idea, not the count.
- Quiz answers must be certain. Wrong options must be believable but clearly wrong for a reason the `why` explains.

## Finish
- When the checker says APPLIED, re-read what you added once, as a tired parent would, and fix anything unclear with a second patch.
- Reply with one line per unit: `<unit id>: added N points, dropped N, leftover N` and then the leftover points with reasons. Nothing else.

## Lessons from the first batch (follow these)
- Put an example in the card it actually belongs to. Read the card first. If no card is a good home, put it in `leftover`.
- Never copy the same question into the quiz and a worksheet. The worksheet item must ask in a different way (fill, match, sort, write, order) or about a different detail.
- Every question must test the new idea itself, not a general fact like "who uses science". Wrong options must teach something in the `why`.
- Write nicely: warm, concrete, a real child's world (a tulsi on the balcony, a bus to the market), not dry lists. Short sentences. Make each addition worth reading.
- If a unit has no good place for a point, say so in `leftover`. Dropping a point is better than forcing it.
