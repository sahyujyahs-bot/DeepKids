# Rewriting a lesson so a child understands it exactly

Every lesson is being rewritten, one at a time, the way `sci.electricity.special-materials.L5` was. Read, in this order: `app/content/VOICE.md`, then that lesson (`python3 app/build/unit_cards.js sci.electricity.special-materials.L5 <your folder> expl.3,expl.4,expl.5,expl.6,expl.7` draws its cards as the family sees them, and open the sheets), then this page. Open `WRITER_BRIEF.md` only to look something up. Keep to it: nobody else will catch what you miss except one checker.

## What the founder said, in her words
"Explain clearly, explain fully, properly. Child needs to understand exactly." "Using as many words necessary to get the point across." "Directly, without poetic." "Pictures: as many as necessary to clearly explain, don't limit to one per card." "Why are so many electrons only joining in each? What does joining mean? What is even that line?" "Is there a narrator?" "Cells can be confusing, tell battery." "Short sentences, symmetry etc. to be avoided."

## What to rewrite: every word a family reads
The opening and its answer, the summary, every card, its other views and examples, flashcard meanings, every step (`kid`, `say`, `do`, `parent`, `think`, `ask`), contexts, game rules, worksheets and quiz (questions, options, reasons), maths, spotted, applications, big and open questions, jokes that aren't funny, how we found out, roots. Keep the story's events; fix only lines that fail VOICE.md. Leave nothing in the old voice.

Keep: every id, every fact that is right, the sources, `playtest` and its notes, the materials and amounts of an experiment that works, `covers`, game cards' facts. Never make a lesson thinner. If a fact looks wrong, check it with a web search, fix it, and say so in your report. Never invent a fact, a date, a name or a source.

## The cards (`explanations`)
1. Read the card as a 9-year-old who has met none of it. Write down each question the child would ask. The new card answers all of them, in the order a child would ask.
2. One new idea a card. Split a card that holds two (the lesson may end up with more cards). Put the cards in an order where each needs only what came before. Don't write "the last card" unless it is always just before (required, recommended and optional cards are shown in separate groups): name the card's idea instead.
3. `description` is the first paragraph, `more` the following ones. Short paragraphs, as many as it takes. For Level 1 and 2 the child is 6 to 8: everyday words, fewer new words, same full explaining.
4. `pics`: `[{"at": 1, "art": "what the picture shows, in words", "caption": "one plain line"}]`. `at` counts paragraphs: 0 is after `description`, 1 after `more[0]`. Their pictures are keyed `expl.<card>.<n>`. Put each one right after the paragraph that talks about it.
5. The one picture on top of a card (`expl.<card>`) stays only if it is clear and true and not repeated below. Look at every old picture before you keep it: many are vague. Drop the weak ones.
6. Moving or splitting cards shifts their numbers. Move the pictures with them: `python3 app/build/move_art.py <unit id> expl.7=expl.10 expl.3=-` (all moves in one call; `-` drops one).

## The path through the lesson (learnt from the first ten)
The first ten came out clear but far too long to get through, and one asked a child to build atoms before shells had been explained. So, for every lesson:
1. **Keep every card and all its explaining. Use the tags to keep the path short.** The main path (`req` and `rec`) is about 6 or 7 cards for Level 2 (fewer for Level 1), 10 for Level 3, 9 to 12 for Level 4, 10 to 14 for Level 5. It holds all that a child must learn: what answers the big question, what the outcomes promise, what the main quiz asks. More examples, history, records and side stories are `opt`. A card on staying safe is never `opt`.
2. **Read only the main cards, in order, as the child.** Nothing may lean on an optional card. Where one does, add a line that explains it there.
3. **Read more** (`fold`, see WRITER_BRIEF.md section I): choose card by card. What stays in view explains the idea fully. Never fold a warning, a word used later, or anything a quiz question needs. Never shorten an explanation to keep a card small.
4. **Quiz:** at most 3 questions from optional cards, each marked with `card`, and the card with `quiz`. Every other question is answered by what is in view on a main card.
5. **An activity never uses something untaught. If it needs an idea, teach it right there.** For each activity, experiment, game and worksheet, list every word, number and idea the child needs to do it. Each one is explained in the activity itself, at the step where it is first used: what it is, and why we use it here, with a picture if it can't be seen. Put it in the step's `know` (the app shows it as "Know this first" above what to do); a word or two can be explained inside `kid`. `know` never tells what the same step asks the child to guess, find out or explain: that goes in the step's `after`, which the app folds under the step as "Tried it? See why", for once the child has tried. Do this even when a card also teaches it, because the card may be read later, on another day or not at all. One or two plain sentences are usually enough. If it needs more than a short step of teaching, teach that step first and also give the activity `"late": true`, so it comes after the cards. The first activity and first experiment are always Required, so put the clearest and simplest first. One that a child still can't follow after one reading is rewritten.
6. Say what every number, strip, line, arrow and column stands for, the moment it appears, and why the child is making it. A number is never just handed over: say if it was measured (and by whom or how), chosen by us (and why), or worked out (and from what). Start from what is seen or measured, then give the reason, then the sum. If a sum has steps, say what each step means, not only what to do. Model: the Crowding Strip in `sci.the-very-small.inside-the-atom.L5`.

## The opening
`intro.hook` is the question at the top: a real thing the child can picture, told plainly, ending in the question. `intro.again` asks it again at the end and `intro.answer` (3 to 6 sentences, 85 words at most) answers it. `intro.text` in two or three paragraphs (blank line between). `intro.hook_art` describes the picture keyed `hook`. `intro.pics` works like a card's `pics`, keyed `intro.<n>`.

`how_we_found_out.story` can have paragraphs too, with a blank line between.

Never put invented words in quotation marks into a real person's mouth, in cards, views or worksheets: say in plain words what they think.

## Pictures
- **Drawings** for what can't be seen or what has steps. One script per lesson in `app/build/drawings_py/<name>.py`, made like `l5_semiconductors.py` (read it: 800 x 600 svg files named by key; `big()` for text, at least 23 px; everything inside the frame; no label on top of a line or another label; one idea a picture; each dot, line and arrow named). Then `node app/build/drawings_py/render_svg.js <dir>`, look at every png, fix, and `python3 app/build/add_drawing.py <unit id> <key> <png> --replace`.
- Look hard at the old pictures you keep, flashcards, story and game cards too: a wrong label, a jumble where there should be a pattern, or a picture that gives away what the child is asked to guess has to be redrawn. A picture of a step shows that step, with everything as it is at that moment.
- **Safety in every place it is needed**, not once at the top: wire across a battery (a grown-up there, one ordinary battery, never rechargeable or lithium, a few seconds and then rest), small magnets (swallowed ones are an emergency), heat, blades, the Sun. Say the danger and why. Never give a stronger set-up as the fix when a test doesn't work.
- Example results (`example` charts and tables) and flashcards are seen before the experiment, so they must not hold its answer.
- A story or a view from another country shows that country: its people, clothes and houses.
- Draw what the text says, to the number: if the text says four, four are drawn. True directions, true order, true-enough sizes, and say "not to scale" when it isn't.
- **Steps:** `setup` needs exactly one entry for each step of `flow`, in the same order, keyed `setup.<id>.<n>`, or the pictures don't show at all. Add what's missing.
- **Photographs** for real things the child will handle or can go and see: `python3 app/build/free_images.py search commons "AA battery" 6 <sheet.jpg>`, look at the sheet, then `... slot <unit id> <key> "<id>"`. Only commons, inat and nasa. The sites are slow: at most six searches, and go on with other work if one fails. Never Openverse now (it is refusing us). At most one small brand name visible, no faces of private people.
- No picture says "drawn", "AI" or anything about how it was made, except the credit the app adds.

## Before you hand over
1. Read the whole lesson once more, aloud in your head, against VOICE.md. Count: no three short sentences in a row, no matching pairs, no neat last line, no "I", no note to ourselves, no "this card", nobody living called "it" (that includes cells, DNA, RNA, viruses and proteins).
2. `python3 app/build/validate_unit.py <file>`: fix what is real. Long sentences that read like talk may stay.
3. `python3 app/build/unit_to_md.py <json> <md>`.
4. `python3 app/build/unit_cards.js <unit id> <your folder> all` and look at every sheet: the right picture in the right place, nothing cut, nothing covering a label.

## Stay inside your lesson
Change only `app/content/units/<subject>/<unit id>.json`, its `.art.json` and `.md`, `app/content/media/img/<unit id>/`, and your own new drawing script. Others are working in the same folder at the same time: no git commands that change anything, no `build.py`, `build_app.py`, `build_web.py`, `trim_art.py`, no edits to the app or to shared drawing scripts, and start no helpers of your own. Keep temporary files in your own folder.

## Your report (short)
Cards before and after, drawings and photos added, facts you corrected with the source, and anything you could not do.

# Checking a rewritten lesson

You check; you don't rewrite. Read VOICE.md and this page, then the whole lesson file, and look at every card (`unit_cards.js … all`) and every picture. Judge as the child: after one reading, do I understand exactly? Report a numbered list, worst first, each with the place (card number, step id, question), the exact words, what is wrong and what it should say:
1. **Wrong:** a fact, number, date, name, sum, quiz answer, or a picture that shows something false or doesn't match its text. Check every number and name you are not certain of with a web search, and redo every sum. An experiment that wouldn't work or isn't safe.
2. **Not explained:** a word used before its meaning, a "why" with no reason, a dot, line or arrow nobody names, a question a child would ask that stays unanswered.
3. **Sounds like AI:** what VOICE.md says to take out. Quote it.
4. **Pictures:** in the wrong place, cut, overlapping, too small to read, missing where the words alone are hard, steps and pictures not matching in number.
5. **Lost:** something in the old lesson (`git show HEAD:<file>`) that a family would miss.
6. **The path:** read the main cards alone, in order, then the first activity and experiment. List anything used before it is taught, any main question whose answer isn't in view on a main card, more than 3 questions from optional cards, a warning under "Read more", and a main path longer than the numbers above.

Don't pad the list. Leave out matters of taste. If a part is clean, say so in a line. Change no file.
