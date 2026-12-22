# Debate stream: what was checked, and what is open

File: `app/content/stream/debate.json` (6 projects). Written December 2026. Levels: bothsides 1, sayback 2, speechstrip 3, debatenight 3, weakdeck 4, petition 5. Each has an easy and a harder way, three days in `plan`, and `behind` entries for science and maths (with the Methods lens named lightly in weakdeck and petition), history and people.

Not done here (left for the person who wires it in): the stream is not yet in `STREAMS` (`app/src/js/12-stream.js`) or in the list of files in `app/build/combined/build.py`. Suggested key: `debate`.

Mechanical checks run: the JSON parses; every project has the same keys, in the same order, as `kinetic.json`; every step has only `t` and `pic`; every picture is `draw` or `cards` (wide), every ink is one that `CODE_INK` knows, every label sits inside the picture, every card line is 52 characters or fewer; every `unit` id exists in `app/content/units`; none of "too advanced", "when you are older", "five senses", "just a theory", "mankind", "primitive"; every "it" and "its" was read and refers to a thing or an idea, never to a living being (the dog is "she"). With the app's own rule (`strmTopic` plus `ixHas`) each project links to 4 to 7 units, for example bothsides to `sci.me-and-others.human-nature` and `sci.senses.perception`, weakdeck to `sci.how-we-know.questioning-evidence` and `math.probability.likely-and-unlikely`. There are no history or civics units, so topics are science and maths only. The pictures were not drawn to a preview.

## Checked on the web while writing

| Claim in the file | Where | Source |
|---|---|---|
| Muktabai Salve wrote the essay on the grief of the Mahars and Mangs in 1855, printed in two parts (15 Feb and 1 March 1855) in the Marathi paper Dnyanodaya; most sources give her age as 14, one gives 11; she studied at the Phules' school; English translation in Tharu and Lalita, Women Writing in India (1991); only this work of hers survives | speechstrip, people; petition | Wikipedia "Muktabai Salve"; Rural India Online "About the Grief of Mahar and Mangs"; Forward Press; Feminism in India. Birth date unknown, so the file says "about 14" and notes that one source says 11. "Some call it the first writing by a Dalit woman to be published" is hedged as others' view |
| Tarabai Shinde: Stri Purush Tulana, 1882, a reply to an 1881 Pune Vaibhav article that attacked Vijayalakshmi, a young Brahmin widow tried for killing her child, and blamed women in general; about 500 copies; harsh criticism; defended by Jotirao Phule in 1885 in Satsaar; reprinted by S. G. Malshe in 1975 | weakdeck, people | Wikipedia "Tarabai Shinde" and "Stri Purush Tulana"; Outlook India; Amar Chitra Katha. Secondary sources only; O'Hanlon (2000) is the study to read. The file does not give the details of the crime and says "a very sad crime" |
| Rukhmabai: Dadaji Bhikaji sued in 1884 for restitution of conjugal rights; letters in the Times of India as "A Hindu Lady" (the Lehigh Kipling collection dates the first to June 1885; one other source says 1884); authorship came out later; some historians link the public reaction to the Age of Consent Act 1891; became a doctor and returned to India in 1894 | petition, people | Wikipedia "Rukhmabai"; Lehigh "The Kiplings and India"; Google Arts & Culture; The Better India. File says "in 1885 according to most sources" |
| Dhammadinna: Culavedalla Sutta (Majjhima Nikaya 44), Visakha (a lay follower) questions her and she answers; she tells him he has gone past the limit of what can be asked and he may ask the Buddha; the Buddha confirms he would have answered in the same way; foremost of the nuns in teaching | sayback, people | accesstoinsight.org (Thanissaro), ancient-buddhist-texts.net (Anandajoti), dhammatalks.org |
| Gargi in the Brihadaranyaka Upanishad 3.6 and 3.8, at Janaka's gathering: a chain of "what is it woven on" questions, a warning not to ask too much, a second turn, and her verdict to the assembly | bothsides, people | Wikipedia "Gargi Vachaknavi" and "Debates in ancient India"; ThePrint. The primary translation should be read before release (see below). Date given as "perhaps 2,600 years ago or more; scholars differ" |
| Nyaya Sutra names three kinds of debate: vada, jalpa, vitanda | bothsides, history | Wikipedia "Debates in ancient India". Dates given as "about 2,000 years ago or earlier" |
| Uttaramerur: inscriptions of Parantaka Chola I (about 920 CE; one source says 922, another 919 and 921, so the file says "about 920"); 30 wards; names on palm leaves in a pot, drawn by lot; disqualification for mishandling public accounts; a one-year term and a three-year wait; a body of priests (sabha) and a wider body (ur) | debatenight, history | Tamil Nadu State Election Commission page "Ancient epigraphical inscription on elections"; The Hindu; Wikipedia "Uttaramerur"; Nilakanta Sastri (index only seen) |
| Avvaiyar of the Sangam age: poems in the Purananuru addressed to chieftains; friend of Athiyaman; sent to Thondaiman to avert war; the armoury story; there were later poets of the same name | debatenight, people | Wikipedia "Avvaiyar (Sangam poet)"; India Foundation article. Details of the armoury story are in later retellings; the file says "In one story" and says which poet did what is not always certain |
| Tibetan nuns' debate: 20 nuns from five nunneries in India and Nepal sat the first geshema exams in 2016; Jangchub Choeling is in Mundgod, Karnataka; Jang Gonchoe is an annual inter-nunnery debate; the questioner stands | sayback, history | FPMT Mandala 2016; Tibetan Nuns Project (tnp.org); Lion's Roar; Dalai Lama's website. The sitting defender and the clapping were not confirmed in these sources; the file says the defender sits (general knowledge) and leaves out the clapping |
| Tajfel's minimal groups: boys aged 14 and 15, sorted by a painter preference (Klee or Kandinsky) that was really random, still favoured their own group; the lab is artificial | bothsides, science | Wikipedia "Minimal group paradigm"; FORRT chapter. "In the 1970s" (Tajfel's work is 1970 and 1971) |
| Asch conformity: about one third (32%) of answers on the critical trials followed the wrong group; about 75% went along at least once; about 25% never did; under 1% error alone | debatenight, science | Simply Psychology; Wikipedia "Asch conformity experiments". Secondary sources. The file says "about" each time and says results differ in other groups and times |
| Mahad Satyagraha: the municipality opened the Chavdar Tank to all in 1924; Ambedkar led the march on 20 March 1927 (the meeting on 19th); crowd figures 2,500 to 5,000, so the file says "thousands"; the municipality revoked on 4 August 1927; the Bombay High Court ruled in December 1937 that the people had the right to use the water | petition, history | Wikipedia "Mahad Satyagraha"; Supreme Court of India Ambedkar site; The Wire; Sahapedia (women's part). Day and crowd figures differ in sources, so the file does not give the day |
| Savitribai and Jotirao Phule: a girls' school opened in Pune in 1848, with Savitribai as first teacher; Satyashodhak Samaj in 1873 (Wikipedia's Phule article says 1874); Savitribai 1831 to 1897 | petition, people | Wikipedia "Savitribai Phule" and "Jyotirao Phule"; Google Arts & Culture; Drishti. Details of where the school stood differ |

## From general knowledge, not checked against a source this time

A reviewer should look these over.

- Mercier and Sperber's argumentative theory of reasoning, 2011 (also in the debates journey checks as "M").
- Miller 1956 (about seven) and Cowan 2001 (about four) for how much a mind can hold at once.
- Kahneman and Tversky's rules of thumb (heuristics) from the 1970s.
- Some brain-scan studies suggest that putting a feeling into words weakens it (affect labelling). The file says this is still being studied. A reviewer could add the name of one study.
- The Nyaya five steps (claim, reason, example, application, conclusion) with the hill, smoke and fire in a kitchen; the five hetvabhasa, with viruddha and sadhyasama described in plain words (Nyaya Sutra 1.2.4 onward); Aristotle's Sophistical Refutations (about 350 BCE).
- Purvapaksha as an old habit of stating the opposing view first in Sanskrit books.
- Rukmabai: born 1864 in Bombay, the case settled in the end so that she did not have to live with her husband, trained in London, practised for many years. The file keeps the last two statements general.
- Ambedkar wrote Annihilation of Caste in 1936 as a speech, the group that invited him cancelled, and he printed it himself (also in the debates journey checks as "M").
- The 73rd Amendment (1992, in force 1993) reserving at least one third of panchayat seats for women.
- Many peoples have used a stick, shell or feather in a council to mark whose turn it is (the file says practice differs and gives no name of any people).
- The sums: 3 coin tosses have 8 outcomes and 2 of them are all alike (1/4); 4 tosses have 16 and 2 are alike (1/8); the speech times (2 + 2 + 1 + 1 + 0.5 + 0.5 = 7 minutes, about 8 with changes); the means (12, 18, 9 give 13; 8, 14, 17 give 13); the household count (4 + 18 = 22); the votes (5 and 3 become 4 and 4). All were worked by hand and re-read.

## Open, and written as open in the file

- Which of the Phules' words or actions were debates with named opponents. No source for a particular debate was found, so the file says so and gives none. A reviewer who has the Marathi sources could add one.
- Gargi's exact words and the number of her questions: the primary translation (Brihadaranyaka 3.6, 3.8) should be read before release.
- Dates of the Nyaya Sutra, the Upanishad and the Sangam poems: written as ranges with "scholars differ".
- How strong the "naming a feeling" effect is, and how far the Tajfel and Asch findings hold outside the lab, in other cultures and today: written as open.
- Muktabai's age (14 or 11) and the year of Rukmabai's first letter (1884 or 1885).
- Ambedkar as a debater in other settings (the Round Table Conferences, the Drafting Committee, debates with Gandhi) is not covered. The journey `debates.json` already has the Gandhi and Ambedkar session; the Mahad entry here keeps to one verified event.

## Things a play-tester should try first

- **bothsides.** A six-year-old with a grown-up: is "say the other side's best reason" clear, and does the Pass card feel easy to use?
- **sayback.** Does the say-back rule stay kind with a real small quarrel? The "neither" pile (guesses such as "you never listen") may need a grown-up's help with a child under eight.
- **speechstrip.** Does a 30-second speech fit on an 8 cm by 30 cm strip? Is the fold into thirds easy enough?
- **debatenight.** Check that the 7-minute order plus changes is about 8 minutes, and that the scoring (Clear, Fair, Kind out of 9) does not turn into who won.
- **weakdeck.** Do twelve cards take 40 minutes? Do children make jokes about groups on the cards? The bin rule is in step 5.
- **petition.** A grown-up must check that the problem is small and safe, that no phone numbers are collected, and that the letter has a real person's name on it before it goes.
- **Names and people made up for the examples:** Biscuit (a neighbour's dog) and the example sentences on the cards are invented. Every person named in the history and people entries is real.
