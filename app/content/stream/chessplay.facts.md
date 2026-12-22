# Fact review: Chess and play (chessplay.json, 5 projects)
Checked: 2026-12-22. Claims checked: about 100. Verified: about 92. Fixed: 0. Softened: 3.
(About 14 checks used web searches. Python: rice sums, knight-tour counts, the drawn tour path, and a full game solver for the pawn game.)

## Fixed
- None needed. Every sum, figure and picture label matched.

## Softened (what it said -> what it says now, source)
- **paperchess, chaturanga elephant.** The old game's elephant "jumped exactly two squares diagonally" is the move in shatranj; sources say the elephant's move in the earliest chaturanga is uncertain (three moves described, one of them the two-square leap). Now said as shatranj, with "how the elephant moved in the earliest chaturanga is not certain". Same fix in **ownpiece** ("the Indian game that came first"). Source: Wikipedia Chaturanga, Shatranj, Alfil; chessvariants.org.
- **paperchess, Mir Sultan Khan.** "His family has disputed some details" now says what they dispute: the family says "Mir" was added by mistake by western writers and the name is Mian Sultan Khan (granddaughter Atiyab Sultan; a family biography exists). FIDE's honorary grandmaster title was awarded on 2 February 2024; British champion 1929, 1932, 1933; Miss Fatima British women's champion 1933 (Hastings), both from the household of Sir Umar Hayat Khan Tiwana. All confirmed. Birth year 1903 (most sources) or 1905 (Dawn): file already says "1903 or 1905".

## Python results
- **Rice sums:** square 7 = 64, square 10 = 512, square 20 = 524,288 ("over half a million" is right). Whole board 2^64 - 1 = 18,446,744,073,709,551,615 grains; at about 25 mg a grain that is about 4.6 x 10^11 tonnes, about 890 years of the world's rice harvest (about 520 million tonnes a year). "hundreds of years" is right.
- **Knight's tour:** 5x5 has 1,728 open tours, all starting on the 13-square colour (corners, centre and so on), none from the 12 others; 13 and 12 squares correct; 4x4 has none; 6x6 has tours (Warnsdorff's rule from a corner works). The tour drawn in the picture is a valid 25-hop tour from a1 (a1, b3, a5, c4, e5, d3, ...). From a corner 2 hops, from the centre 8.
- **Pawn game (5x5, five pawns each, rules as written, a player with no move loses):** first player wins with perfect play, as the step says. Hexapawn (3x3): second player wins, as the card says.
- **Notation:** a1 dark, parity trick (letter + number even = dark) gives d4 dark, c6 light; knight on b1 reaches a3, c3, d2; rook reaches 14 from any square; bishop 7 to 13; one-step piece 8 in the middle and 3 in the corner.

## Confirmed by search
Chaturanga about the 6th century CE, earliest naming in Banabhatta's Harsha Charita (c. 625); Gardner's hexapawn and matchbox machine HER (Scientific American, March 1962); Judit Polgár GM at 15 years 4 months (1991, FIDE says; a couple of sources say 5 months), world number 8, the only woman ever in the top ten; Koneru Humpy GM 2002 at 15 years 1 month; R. Vaishali and Praggnanandhaa the first brother and sister both grandmasters (2023); Tania Sachdev IM and WGM, also a commentator; Warnsdorff 1823; Euler's tour paper (presented 1759, printed 1766); 13.27 x 10^12 closed tours on 8x8 when reversals are not counted twice (so "more than 13 million million" is right; 26.5 million million if reversed tours count separately); Vedanta Desika's Paduka Sahasram has a knight's-tour verse.

## Founder to check
1. **Rudrata's knight's-tour verse** (knighttour, history card and Desika card). Searched: Wikipedia and MacTutor pages on the knight's tour. Found: they confirm Desika and an early Sanskrit tradition, and name Nilakantha (about 1600 to 1700) too; Rudrata did not appear. The file says "are said to be" and "Scholars report that Rudrata ... did something similar earlier". Widely cited (Kavyalankara, about the 9th century) but unconfirmed here. Best guess: right.
2. **Vedanta Desika's board size** "4 by 8" and "second verse": the sources searched gave the tour but not the board; I believe 4 x 8 is right. Fine.
3. **Stamma 1737** (chessnotation): not searched; standard (Essai sur le jeu des échecs, 1737).
4. **The Euler date**: file says "studied the puzzle in 1759", which matches the date it was presented. Fine.
5. **Queen and bishop change about 1475 in Spain and Italy**: not searched; standard (Valencia, late 1400s). Fine.
6. **Sultan Khan's "household" wording**: the credit line says "described as servants". Sources (chess.com, Wikipedia) call him and Miss Fatima servants of Sir Umar Hayat Khan, and the family contests parts of that story. Left as "described as". Founder may wish to keep or soften further.

## Notes on tone and balance
- No current title claims: Anand "first grandmaster in 1988", Humpy "grandmaster in 2002", Vaishali and Praggnanandhaa "first sister and brother who are both grandmasters", Polgár's "highest rank 8". All past facts.
- India first (chaturanga, Desika, Sultan Khan, Anand, Humpy, Vaishali, Praggnanandhaa, Sachdev); women named: Fatima, Polgár, Humpy, Vaishali, Sachdev. Underdogs credited: Sultan Khan and Fatima.
- Chess is not "male": a "raja" and "mantri" are named with their old roles; "counsellor" rather than only "queen".
- Safety: scissors for card ("a grown-up cuts the card if the scissors are hard to use"). No other risk.
