# Fact review: Civics (civics.json, 6 projects)
Checked: 2026-12-22. Claims checked: about 110. Verified: about 100. Fixed: 2. Softened: 1 (plus 4 left as "one source says").
(About 20 checks used web searches. The 13-ballot count, runoff, points, face-to-face tallies and every percentage or majority sum were run in Python.)

## Fixed (what was wrong -> what it says now, source)
- **fourcounts, Ramon Llull.** "his manuscripts on the subject were found again only in 2001" is wrong: one Llull voting text was rediscovered in 1959, and 2001 is when a modern web edition of three of his writings on elections appeared (Augsburg team: Hägele and Pukelsheim). Now: Llull wrote about voting in the 1200s; Nicholas of Cusa described a points count in the 1430s, long before Borda; these writings were forgotten for a long time and only recently studied again. Source: McLean, Lorrey and Colomer; Colomer on Llull and Cusanus. Borda (read 1770), Condorcet (1785) and Arrow (1950 paper, 1951 book) stand.
- **fairlots, Uttaramerur.** Added "Brahmin" to "owners of land who knew the old texts" because the assembly belonged to a Brahmin settlement and the rule applied to them; the sentence already said the draw was fair only among those allowed in. Source: K. A. Nilakanta Sastri, Studies in Cola History and Administration; Kudavolai summaries.

## Verified by Python
- 13 ballots (1 + 3 + 5 + 4): first choices mango 5, murukku 4, kulfi 3, laddu 1; runoff drops laddu (mango 6) then kulfi, giving murukku 7, mango 6; points laddu 36, kulfi 35, mango 30, murukku 29, total 130; kulfi beats laddu 7 to 6, mango 7 to 6, murukku 8 to 5. All as written.
- Budget: wishes total 1,400; 400 + 250 + 300 = 950, 50 left = 5%; 20% of 1,000 = 200, leaving 800; percentages add to 100. Majorities: 272 of 543, 123 of 245; 54.3 so 55; 5/7 = 71%; houses of 5, 6, 7, 9.

## Confirmed by search
Uttaramerur inscriptions of Parantaka I (919 and 921 CE), 30 wards, pot ticket (kudavolai); Constituent Assembly of 15 women; Dakshayani Velayudhan youngest at 34; Ammu Swaminathan (Madras, Palakkad; first Lok Sabha, Dindigul); Begum Aizaz Rasul and separate electorates; Hansa Mehta presented the flag on the night of 14 August 1947 and is credited with "all human beings" in the UDHR; Durgabai Deshmukh (Andhra Mahila Sabha 1937, first chair of the Central Social Welfare Board 1953); Porto Alegre 1989; Kerala People's Plan 1996 (35 to 40 per cent of plan funds to local bodies); one third of panchayat seats for women; Bihar 50 per cent in 2006; last private member's bill passed in 1970 (Act of 9 August 1970); Kahneman and Tversky's planning fallacy.

## Founder to check
1. **Uttaramerur details, fairlots "Drawing lots in a Tamil village".** Sentence: "only certain men, Brahmin owners of land who knew the old texts, were allowed to have their names in the pot." Searched: Nilakanta Sastri's book (table of contents only), heritage pages. Found: sources agree on the pot ticket, the 30 wards and that the system was for landowning Brahmin men; I could not open the text that lists the knowledge-of-texts rule and the age limits. Dates 919 and 921 CE (some give up to 922). Best guess: right; a quick look at Sastri's chapter would settle it.
2. **73rd Amendment "24 April 1993"** (gramsabha history card). Searched: Parliament and government pages gave 1993 and the Act of 1992 but not the day. 24 April 1993 is the date normally given (Panchayati Raj Day). Best guess: right.
3. **Renuka Ray and the second house** (billgame). One profile (constitutionofindia.net) says she spoke on women's rights, minorities and the bicameral question; I could not find her actual speech. The file says "One source says". Fine.
4. **Dakshayani Velayudhan "only Dalit woman"** (houserules). Most sources say so; one exam-prep site gives that description to Ammu Swaminathan. The file says "remembered as the only Dalit woman" which is the common account. Fine.
5. **Ammu Swaminathan's remark** about people outside India saying Indian women lacked equal rights: the quotation is well known (24 Nov 1949) but the search did not return the debate text. Paraphrased, not a direct quote. Fine.
6. **Bihar 2006** (one source says the state's bill was 2005, the Act and ordinance are 2006). File says 2006. Best guess: right.
7. **Durgabai Deshmukh's Andhra Mahila Sabha** 1937 (one Wikipedia place says 1938). File says 1937 which most sources give.
8. Not searched, standard knowledge, low risk: Ostrom's 2009 Nobel and her design principles; Athens drawing lots and who counted as a citizen; Gandhi and Ambedkar on villages (Ambedkar's "den of localism" speech, 4 Nov 1948); Lok Sabha quorum one tenth (55) and Rajya Sabha single transferable vote; first Parliament 1952; Drafting Committee August 1947, Ambedkar's 25 Nov 1949 thanks to B. N. Rau and S. N. Mukherjee.

## Notes on tone and balance (strictly non-partisan check)
- No party, leader of a party, religion's claims or current political dispute is taken up. Where politics could enter the file steps out: "Not for voting", "this one is too big for our rule-book", "not for this house", "not for the box": beliefs, food and dress for faith, and people are kept out of every game.
- Porto Alegre (begun under one party's city government) and Kerala's People's Plan (begun under a state government of a different party) are described without naming parties, and both are said to be "still studied, and people disagree". Fair.
- Panchayats: old councils excluded women and some castes (said plainly); Gandhi's and Ambedkar's views are both stated, "people still discuss how right each of them was". Reservation for women: gains and the "husband or relative" question are both shown.
- Athens: women, enslaved people and outsiders are named as left out. Uttaramerur: only certain men, said plainly.
- Women in the Assembly: Velayudhan, Swaminathan, Aizaz Rasul, Hansa Mehta, Renuka Ray, Durgabai Deshmukh are credited with roles that the sources support; Rasul's view on separate electorates is described as one view in a wider debate ("members held many views").
- Safety: no hazards beyond a tilted tray and water; "pretend money" is made clear.
