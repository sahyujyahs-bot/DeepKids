# Make and play games (`boardgames.json`): what was checked, and what is open

Ten projects, two at each level. Every `unit` id and every `topics` entry was checked against `app/content/units/`. Project ids were checked against every other stream file. No banned phrases. Four `wish` fields (fairdice, pallanguzhi, twodice, nimsecret).

To switch the stream on, someone must add `boardgames` to the stream list in `app/build/combined/build.py` and one entry to `STREAMS` in `app/src/js/12-stream.js`. This writer did not touch either file.

## Checked by web search (December 2026)

- **Gyan Chaupar / snakes and ladders.** Most surviving boards are from the 1700s; one is said to be from 1600s Mewar; a board collected by Richard Johnson is dated Lucknow 1780-82; sold in Britain as a children's game in the 1890s. The search found no source for the Dnyaneshwar claim, so the text says it is told but not documented. Andrew Topsfield's 1985 study is cited by several sources.
- **Akbar and living pieces.** Archnet and others: chroniclers record that Akbar played, but none mentions living pieces in the courtyard; PBS notes doubt about whether the paving dates from his reign. The text says exactly this.
- **Harappan dice.** Marshall's 1931 Mohenjo-daro report: many dice there pair 1-2, 3-4, 5-6; other Harappan dice add to 7 (S. R. Rao's Lothal report gives a mixed picture). The text says both arrangements exist.
- **Mancala dating.** Matara (Eritrea) and Yeha (Ethiopia) boards, about 500s to 600s CE, are the earliest commonly accepted, and a 2021 paper questions even these; the 'Ain Ghazal and Egyptian claims are disputed.
- **Pallanguzhi.** 14 pits, 5 to 7 seeds each, anticlockwise sowing, relay sowing, capture of the pit beyond an empty pit, played mostly by women; names in Kannada and Telugu; the Sita legend; spread with the Tamil diaspora.
- **Pachisi.** The Ellora Shiva and Parvati relief shows dice and no cross-shaped board; Ludo registered in England in 1896 (sources differ on whose name is on the patent, so no name is given).
- **Chess players.** Divya Deshmukh won the 2025 Women's World Cup in Batumi, beating Koneru Humpy in the final. Khadilkar sisters: Vasanti won the first national women's title in 1974 and the sisters won every title in the first decade; sources give 1976, 1977 or 1978 for Rohini's entry into the men's national championship, so the text says "in the 1970s". Sultan Khan: British champion 1929, 1932, 1933. Fatima: British women's champion 1933.
- **Kreeda.** Started by Vinita Sidhartha in Chennai in 2002; game boards on the floor of the Kapaleeshwarar temple recorded in 2009.

## Worked out by this writer with a short program (not from a published source)

- **Soldiers' battle on 4 by 4** (four pawns each, win by reaching the far row or leaving the other player with no move): the first player can always win. The winning first moves are the two edge soldiers (a1 to a2, or d1 to d2); the two middle first moves lose. The same program gives "second player wins" for 3 by 3, which matches Martin Gardner's Hexapawn, so the program is believed.
- **Three-piece battle** (chariot a1, raja b1, horse c1 against chariot d4, raja c4, horse b4; win by capturing the raja): no forced win for either side within 11 single moves. Not solved. The text says so.
- **First Head Wins:** first player wins 2/3. Order 1, 2, 2, 1 gives the first player 0.6. "First to roll a six" gives 6/11.
- **30 rounds of a fair game:** a named player wins 20 or more about 1 time in 20 (0.049); results from 11 to 19 cover about 90%.
- **60 rolls of a fair die:** any one face lands between 6 and 14 times about 88% of the time.
- **Pallanguzhi rules as written:** 2,000 random games at 5 seeds a pit all ended; about 50 turns without pasu, about 32 with.
- **Pachisi path:** 84 steps (8 down, 68 round, 8 back).
- **Nim:** all positions and moves in the text checked by nim-sum. The "take 1, 3 or 4" game in `try_next` has bad numbers 0, 2, 7, 9, 14, 16 (repeats every 7).

## From memory, believed sure

- Chutes and Ladders, Milton Bradley, 1943. Paramapadam played on Vaikuntha Ekadasi night.
- Chaturanga, ashtapada, Banabhatta's Harshacharita (600s CE), the Persian story of Khusrau I, shatranj, H. J. R. Murray (1913), David H. Li (1998), Afrasiab pieces, the queen's new move around 1475 to 1500, Marilyn Yalom's view (2004), al-Biruni on four-player dice chess (about 1030).
- Koneru Humpy: born 1987 in Gudivada, grandmaster in 2002 at 15 (then the youngest woman to earn the title), world rapid champion 2019 and 2024, a break of about two years around her daughter's birth. Vaishali and Praggnanandhaa as the first sister-and-brother grandmasters; their mother Nagalakshmi travels with them.
- Jonathan Schaeffer, checkers solved 2007. Martin Gardner, Hexapawn, 1962. Donald Michie's matchbox machine, 1961, about 300 boxes.
- Charles Bouton 1901; Sprague and Grundy in the 1930s; Nimatron 1940; Nimrod 1951; Leibniz 1703.
- Cardano; Galileo on three dice (around 1620); Pascal and Fermat 1654; al-Kindi; Ian Hacking (1975) on the Nala and Rituparna story; F. N. David (1909 to 1993), Games, Gods and Gambling (1962); Mahalanobis and the Indian Statistical Institute, 1931.
- Diaconis, Holmes and Montgomery (2007); Bartoš and others (2023), over 350,000 tosses, just under 51 in 100.
- Hex: Piet Hein 1942, John Nash 1948, the swap rule. Go komi raised more than once. Tennis tie-break serving order.
- Lizzie Magie (1866 to 1948), patent 1904, two rule sets, Darrow and Monopoly 1935, 500 dollars, Ralph Anspach, Mary Pilon (2015). Csikszentmihalyi (1975).
- Krishnaraja Wodeyar III (1794 to 1868) as a designer of board games and chess puzzles.

## Open: please have someone confirm before these are treated as settled

1. **Chowka bara throw values.** Text: 1, 2, 3 for that many up; all four up = 4 (chowka, chamma); none up = 8 (bara, ashta); throw again on 4 and 8. Families differ, and the text says so. The name list (Ashta Chamma, Chowka Bara, Daayam or Thaayam, Kavidi Kali, Changa Po) is from memory.
2. **Pasu rule in pallanguzhi** (a pit that reaches 4 seeds goes to the owner of that side). Widely described for Tamil play, but the search did not confirm it. Given as "an extra rule many Tamil families play".
3. **Pallanguzhi people.** Fish-shaped wooden boards and a board going with a daughter to her new home ("in some families"); V. Balambal as a recorder of Tamil folk games. From memory.
4. **Pachisi throw values with six shells** (2 to 6 at face value, one up = 10, none up = 25, throw again on 6, 10, 25) and the places of the twelve safe squares. From memory of the standard description. The regional names pagade, sokkattan, chausar are from memory.
5. **Abul Fazl describing chaupar at Akbar's court** (Ain-i-Akbari, 1590s). Believed, but the search did not open the text itself.
6. **Shahr-i Sokhta dice** as "about as old" as the Harappan ones. From memory.
7. **Vaishali as a grandmaster**: sure. The text does not say "third Indian woman grandmaster" because two news sources order the names differently.
8. **Participation and the gap in chess** ("the smaller number of girls who start explains much of the gap, though researchers do not all agree on how much"). Based on Bilalić and others (2009) and later replies; hedged.
9. **Roland Sprague as a school teacher and Patrick Grundy as a student** when they published. From memory.
10. **Mir Sultan Khan's birth year** is given as 1903; some sources say 1905.
11. **Pingala's date** ("around 200 BCE, and some earlier") is uncertain, and the text says so.
12. **Rituparna story details**: the king states the number of leaves and fruits on two branches of a vibhitaka tree, and Nala counts and finds him right. From memory of the Nala episode.

## Things deliberately left out

- Who holds the Ludo patent, and exact figures for how many games the Nimatron won.
- Any claim about how old pallanguzhi, chowka bara or pachisi are.
- Any staking of money. Coins appear only as things to toss; scores are seeds or points. The history notes mention gambling twice, as a warning in the Rig Veda hymn and in the title of F. N. David's book.
