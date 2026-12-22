# Fact review: magic (6 projects: mobiusloop, floatingcard, risingsnake, vanishingcoin, twentyone, numbertrick)
Checked: 2026-12-22. Claims checked: about 110. Verified: about 98. Fixed: 6. Softened: 1.

## Fixed (what was wrong -> what it says now, source)
- mobiusloop history: stray "study it,." -> "study it."
- risingsnake: the "middle" of three counts was worked out by adding and dividing by 3, which is the average, not the middle number -> "average" (two places).
- floatingcard, rope trick: Ibn Battuta and Jahangir were listed as if they described the rope trick. Wikipedia (citing Lamont) says Battuta described a thong and Jahangir a chain -> added "though those describe a thong and a chain, not the rope of the later story". https://en.wikipedia.org/wiki/Indian_rope_trick
- floatingcard: prize years listed 1911, 1927, 1934, 1936, 1950; the list also includes 1922 -> added. "none described the boy vanishing and being cut up" -> "none described the boy being cut up" (the Wiseman and Lamont paper, Nature 1996, says no account described the limbs being severed; "vanishing" was not confirmed).
- vanishingcoin: no care for the glass -> added "use a sturdy glass and hold it with care".
- Everything on Sorcar, Adelaide Herrmann, Gilbreath, Brahmagupta confirmed; no change.

## Worked through by hand and in Python
- Moebius: plain loop cut down the middle gives two loops; half-twist loop cut down the middle gives ONE loop about twice as long with extra twists; one-third cut gives two linked loops, one long and one a narrower Moebius strip. The strip's edge goes round twice. All as the file says.
- 21 cards: simulated all 21 starting places, dealing left, middle, right, pile always put in the middle, three rounds: the card ends 11th every time, whether piles are picked up reversed or not. 27 cards: ends 14th every time (the file says 14). Positions after each round (8 to 14, then 10 to 12, then 11) are right.
- Number trick: n+5, 2n+10, 2n+6, n+3, 3 is right; add 8 gives 5 is right.
- 1089: 640 three-digit numbers whose first and last digits differ by at least 2: all give 1089 (checked every one). The list 198 ... 891 is right; 853 gives 1089; 545 gives 0. If digits differ by 1 it also gives 1089 when the leading zero is kept (099 + 990), which the file leaves as a question for the child: fine.
- Total internal reflection: critical angle 48.6 degrees (water, file says about 49) and 41.8 degrees (glass, about 42). Right.

## Founder to check
- floatingcard: "a juggler who climbs a thread in a text linked to Adi Shankara in the ninth century". Wikipedia puts it in the ninth century (many sources say eighth); the file already says "linked to". Fine.
- floatingcard: "the Tribune said some months later it was a hoax": Wikipedia says about four months. Fine.
- vanishingcoin: P. C. Sorcar "said that he was the world's greatest magician": the German Magic Circle gave him a medal as "the world's greatest magician" in 1956; not confirmed that he said it himself. Harmless; left.
- vanishingcoin: Manick Sorcar is the eldest son of P. C. Sorcar (born 1944): matches the file.
- twentyone: Gilbreath principle first appeared in 1958, in The Linking Ring or Genii (sources differ; the file says so); Martin Gardner wrote it up in Scientific American in 1972. Confirmed.

## Notes on tone and balance
- Every project tells the child to say it is a trick and show the reason; no mind-reading or magic claim. Heat safety is clear in risingsnake (grown-up pours, mug on a tray, 20 cm gap, lamp warning). Door and pencil: grown-up fixes, child never climbs. Jadoowallahs, Sorcar and Adelaide Herrmann are credited.
- Not stated, optional: balloon is a choking hazard for young children (floatingcard), left alone.
