# Chess play stream: what was checked, and what is open

File: `app/content/stream/chessplay.json` (5 projects). Written December 2026. Levels: paperchess 1, knighttour 2, pawnwar 3, chessnotation 4, ownpiece 5. Needs a `STREAMS` entry (key `chessplay`); not touched. Facts follow `journeys/chess.checks.md` and the `minichess` project; they are not repeated at length there.

## Computed by a program while writing
- The 5 by 5 tour in knighttour (a1 b3 a5 c4 e5 d3 e1 c2 d4 b5 a3 b1 d2 e4 c5 a4 b2 d1 e3 d5 b4 a2 c3 e2 c1) was generated and every hop is a knight move that visits all 25 squares once. A search found no tour from a corner on 4 by 4; a tour from a corner on 6 by 6 was found.
- Pawn game (pawnwar): rules one step forward, diagonal capture, win by reaching the far side or leaving the other side without a move. On 5 by 5 with pawns on the bottom and top rows (and on rows 2 and 4), the player who moves first wins with perfect play. On 3 by 3 (hexapawn), the second player wins. The file states the 5 by 5 result for those exact rules only.
- Colours: 5 by 5 has 13 squares of the corner colour and 12 of the other. d4 is dark and c6 is light if a1 is dark. Rook reach 14, knight 2 to 8, bishop 7 to 13 (from the chess journey). King reach 8 in the middle, 3 in a corner.
- Rice on the board: 2^64 − 1 grains; the claim "hundreds of years of the world's rice" assumes about 25 mg a grain and about 520 million tonnes a year, giving roughly 900 years. Rough, hedged in the text.

## Checked on the web while writing
| Claim | Where | Source |
|---|---|---|
| Tania Sachdev: WGM 2005, IM 2008, commentator | chessnotation, people | Wikipedia, Chess.com. The text gives no years |

## From our own chess journey (already checked there)
Chaturanga about 1,500 years ago; shatranj rules (counsellor one step diagonal, elephant jumps two on the diagonal); new queen and bishop about 1475; Stamma 1737; Euler 1759; Warnsdorff 1823; more than 13 million million closed tours (McKay 1997); Vedanta Desika's verses on a 4 by 8 grid and Rudrata earlier (reported); Sultan Khan (British champion 1929, 1932, 1933; birth year 1903 or 1905; honorary grandmaster 2024; family disputes some descriptions) and Miss Fatima (1933 British women's champion); Judit Polgár (grandmaster at 15 years 4 months, 1991, peak number 8, father László); Anand (born 1969, mother Susheela, first Indian grandmaster 1988); Humpy (grandmaster 2002 at 15); Vaishali and Praggnanandhaa as the first sister and brother grandmasters. No statement about any current world title is made.

## From general knowledge, to look over
- Hexapawn: Martin Gardner, 1962, matchbox learning machine (Scientific American). From memory.
- Chaturanga as "four limbs" (Sanskrit): standard; the Sanskrit names raja, ratha, ashva, gaja, mantri, padati are standard but the file does not claim every region used them.
- The rice story is called a legend and not dated (journey says first recorded 1256).
- Light square at the player's right; piece letters N B R Q K; algebraic naming used by Stamma in 1737 (the file says "used by" not "invented by").
- Board of 10 by 8 and new pieces invented in the 1900s: stated loosely, no names.
- The game moves 1. e4 e5 2. Nf3 Nc6 3. Bc4 Bc5 are legal (checked in the chess journey).

## Left open
- Piece names in Indian languages beyond the Sanskrit ones.
- The Paduka Sahasram verse numbers; the file says "two verses" and "reported".
- The exact claim that Humpy was the youngest at the time; the file omits it.
