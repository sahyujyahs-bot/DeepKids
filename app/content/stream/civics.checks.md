# Civics stream: what was checked, and what is open

File: `app/content/stream/civics.json` (6 projects). Written December 2026. Levels: fairlots 1, houserules 2, budgetjar 3, fourcounts 4, gramsabha 4, billgame 5. Each has an easy and a harder way, three days in `plan`, and `behind` entries for science, maths, history and people.

Not done here (left for the person who wires it in): the stream is not yet in `STREAMS` (`app/src/js/12-stream.js`) or the file list in `app/build/combined/build.py`. Suggested key: `civics`. The pictures were not drawn to a preview.

Mechanical checks run: JSON parses; every project has the same keys, in the same order, as `kinetic.json`; every `id` is unique across all files in `app/content/stream/`; each step has only `t` and `pic`; pictures are `draw` or `cards`, inks all known to `CODE_INK`, labels inside the picture, card lines 52 characters or fewer; every `unit` id exists in `app/content/units`; none of "too advanced", "when you are older", "five senses", "just a theory", "mankind", "primitive", "e.g.", "etc", and no semicolons. With the app's rule (`strmTopic` plus `ixHas`) each project links to 3 to 8 units (fairlots 3, houserules 7, budgetjar 4, fourcounts 6, gramsabha 5, billgame 8). There are no civics or history units, so topics are science and maths only.

Hand-worked sums (all re-read): the 13 ballots (1+3+5+4 = 13) give four different winners: most votes mango (5, 4, 3, 1); ranking, laddu out then kulfi out, murukku 7 to mango 6; points 4-3-2-1 laddu 36, kulfi 35, mango 30, murukku 29 (total 130); face-to-face kulfi beats laddu 7-6, mango 7-6, murukku 8-5. The budget: six wishes total 1,400 against 1,000; 400+250+300 = 950. A brute-force search found this ballot set among others with four different winners.

## Checked on the web while writing

| Claim | Where | Source |
|---|---|---|
| Uthiramerur (Uttaramerur) inscriptions from Parantaka I's reign; 30 wards; names on palm-leaf tickets in a pot (kudavolai); a young boy lifts the ticket; dates given as 919, 920, 921 or 922, so the file says "about 920, sources differ"; eligibility limited to certain landowning men, so the file says the draw was fair only among those allowed | fairlots, history | The Hindu report on the inscriptions; Nilakanta Sastri, Studies in Cola History and Administration (found, not read through); the society journey checks. The "young boy" detail is as usually translated |
| Constituent Assembly: fifteen women named; Dakshayani Velayudhan youngest at 34 and the only Dalit woman; Ammu Swaminathan for Madras; Durgabai Deshmukh for Madras, Planning Commission member; Begum Aizaz Rasul (United Provinces) spoke against separate electorates; Renuka Ray (West Bengal) | houserules, budgetjar, fourcounts, billgame | Web search this time (Feminism in India, Better India, Outlook, Drishti, iPleaders) plus `society.checks.md`. Sources differ on "17 women by 1948" and on "firsts" and "only" claims, so the file says fifteen and does not call Aizaz Rasul the only Muslim woman |
| Hansa Mehta: flag presented for the women of India, 14 August 1947; "all human beings" in Article 1 of the UDHR, "widely credited" | billgame, people | `society.checks.md` (UN, LSE history blog) |
| Rau's first draft (1947); Drafting Committee chaired by Ambedkar; Ambedkar's 25 November 1949 speech sharing credit with Rau, the committee and S. N. Mukherjee | houserules, billgame | `society.checks.md` (Constituent Assembly Debates). The August 1947 date of the Drafting Committee is from general knowledge |
| Lok Sabha 543, Rajya Sabha 245, quorum one-tenth, private members' bills (last passed 1970) | billgame | `society.checks.md` |
| 73rd Amendment in force 24 April 1993, one third for women, Bihar first to 50% in 2006; Rajasthan and Andhra Pradesh 1959 | gramsabha | `society.checks.md` |
| Borda 1770, Condorcet 1785, Arrow 1951, Ramon Llull manuscripts found 2001 | fourcounts | `society.checks.md` |

## From general knowledge, not checked against a source this time

A reviewer should look these over.

- Elinor Ostrom shared the 2009 Nobel in economics, studied communities managing shared resources, and found clear membership, rules made by users and ways to settle quarrels (houserules).
- Porto Alegre participatory budgeting began 1989. Kerala People's Plan Campaign 1996, "a large part" of plan funds to local bodies. Durgabai Deshmukh: school as a girl, Andhra Mahila Sabha 1937, first chair of the Central Social Welfare Board 1953 (budgetjar).
- The planning fallacy, named by Kahneman and Tversky in the 1970s (budgetjar).
- Athens: offices filled by lot among citizens, with women, enslaved people and foreigners left out (fairlots).
- Rajya Sabha and the President are chosen by the single transferable vote. Called "a cousin of count 2" (fourcounts). Lok Sabha seats by most votes.
- Arrow's result is stated loosely ("no way of counting ordered ballots can satisfy a short list of fair-sounding rules at once") and a reviewer may want the exact conditions.
- Gandhi's and Ambedkar's views on the village are paraphrased, with no quotation marks. A reviewer could check against the Assembly debates of 4 November 1948 (gramsabha).
- The gram sabha as all adults on the voters' list; quorum and meeting dates vary by state (the file says so and gives one-tenth only as a worked example). Panchayats asked for in the Constitution from 1950 (gramsabha).
- First sittings of both houses in 1952; Rajya Sabha limited power over money bills; the President's assent (billgame).
- The one-source claim that Renuka Ray spoke on two houses of parliament is written "one source says". Hansa Mehta described as "an educator and writer from Gujarat" (billgame).
- The idea that people copy the loudest voice, behind placing dots silently (budgetjar), is stated as a plain reason and not cited.

## Open, and written as open in the file

- Whether lots are a good way to choose leaders (fairlots).
- How well participatory budgeting and the Kerala campaign worked (budgetjar).
- Which counting rule is best; the file gives no verdict (fourcounts).
- Whether Gandhi's or Ambedkar's view of the village was right, and how much power women panchayat members have in practice (gramsabha).
- Whether a country needs two houses, and how much each matters (billgame).

## Hot-button handling

Each project has a step that offers an honest exit: fairlots (choices that matter deeply are talked over, not drawn), houserules ("Not for voting" box and faith, food, dress left out), budgetjar (real money worries and gifts to causes the family disagrees on left out), fourcounts (treats only, never people or beliefs), gramsabha (the chair's parking page and "the drain, not the person"), billgame (bills about things, not people or beliefs). No party, leader or religion is favoured and no current party politics appears. The one religion-related fact (separate electorates, Aizaz Rasul) is told as a reasoned debate that the Assembly decided.
