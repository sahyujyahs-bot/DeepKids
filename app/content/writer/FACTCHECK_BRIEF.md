# Fact-checking a board chapter's new items

You check ONE chapter file at a time (the files you are given). Only the text in `summary` and in `days[].items` and `days[].book` is yours to check. Do not touch `steps`, titles, or anything else.

## What to check
Read every `ask`, `do` (inline steps), `why`, `good`, `next`, `book`, and the `summary`. For each factual claim (a name, date, place, number, event, story, science statement, "who found it", "scientists say"):
1. Is it true and exactly worded? Use the linked units (`python3 app/build/chapter_packet.py <file>` shows them) and what you are certain of.
2. If you are not sure, or it is wrong, or it is a story you cannot vouch for: fix it to what is certain, or remove that sentence/item (keep at least 3 `stick` and 3 `deep` items per chapter, and every ref item).
3. Invented "open questions" are fine if the question itself makes no false claim. A `good` answer must not state something false or settled when it is open.
4. Check for false simplifying (e.g. "five senses", "scientists agree" on open matters), living beings or cells/viruses/DNA called "it", and human-centred or one-sided framing. Fix it.
5. A `good` answer or `why` that contradicts the activity's own steps: fix it.
6. Pages and `book` lines: you cannot see the book, so leave them unless clearly inconsistent with the part's steps.

Do not rewrite for style. Keep plain, full sentences. Make the smallest change that makes it true.

## How
Edit with a short python script that loads the JSON, changes the strings, and writes it back with `indent=2, ensure_ascii=False`. Then run `python3 app/build/validate_pack.py <your file>` and make sure it prints no errors. Do not edit other files.

## Report
Write one line per change to `<report path given>` (create it): `<file> | day N | was: <short> | now: <short> | why`. If nothing needed changing, write `<file> | OK`. Your final message: just "done, N changes" (nothing else).
