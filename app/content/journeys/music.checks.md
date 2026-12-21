# Music journey: what was checked and what is open

File: `music.json`. 12 sessions. Mainly maths: 3 (ratios), 7 (tempo and fractions of a beat), 8 (tala cycles, common multiples, Hemachandra numbers); session 5 also has the bar graph of the child's own sound levels and the decibel sums. History or people: 4 (how the notes were named), 10 (oldest instruments, music everywhere), 11 (people). Body: 1 (voice), 5 (ear), 9 (brain).

"Searched" means looked up on the web while writing (December 2026). "From knowledge" means a well-established fact written from memory and not looked up again; a reviewer with ten minutes should spot-check these first.

## Machine checks run
- JSON parses. Every `unit` id exists in `app/content/units/` (same test as `app/build/combined/build.py`).
- No "too advanced", "when you are older", "five senses", "just a theory", "mankind", "primitive", "pest".
- Every `{key}` used in a text is a `record` key from the same or an earlier session. They are used only in `know.text` and `math.text`, because the app fills them in only there (not in `ask`, `see` or notebook prompts).
- Every `record` is a number, because the app's input opens the number keypad.
- Every slider has a range above 20, so that it moves in whole steps, and its `show` ranges cover every value once.
- All pictures were drawn to a test page and looked at; labels stay inside the frame.

## Things the app team should know
- Three `wish` animations: session 3 (a string with a draggable bridge that sounds), session 6 (an overtone mixer), session 8 (a tala wheel). Each has a working stand-in (`slider`, `wave`, `count`).
- Session 5's notice picture is an `anim` with a `text` list. `codeAnim` draws text through `codeDraw`, so it should show; worth a glance.
- Sessions 8 and 12 use `count` with "👏" and "●" as the item.
- Session 5 suggests a free sound-level app on a parent's phone, and gives a 1-to-5 ear scale for families with none. The numbers then typed are 1 to 5, and the maths block still works but reads oddly with "dB".

## Searched and confirmed
- WHO-ITU safe listening standard: 80 dB for 40 hours a week (adults), 75 dB for 40 hours a week (children). The "every 3 dB halves the time" rule is the standard equal-energy rule; the hours in session 5 are worked from the adult figure.
- Odom and colleagues 2014 (Nature Communications): female song in 229 of 323 songbird species with data (71%); female song very probably ancestral.
- Ryals and Rubel, and Corwin and Cotanche: two papers on hair-cell regrowth in birds, same issue of Science, 24 June 1988 (quail; chicks). Earlier 1987 reports by Cotanche and by Cruz and colleagues exist; the text says "1988" for the pair of papers only.
- Sarah Anna Glover (1786 to 1867), Norwich; changed "si" to "te/ti"; John Curwen adapted her method as Tonic Sol-fa. Sources differ on her exact reason for the change; the text gives the "different first letter" reason.
- Annapurna Devi: born 1927 in Maihar (sources differ on the day), died 13 October 2018 in Mumbai; surbahar; students include Hariprasad Chaurasia and Nikhil Banerjee.
- Gangubai Hangal: born 5 March 1913 in Dharwad, died 21 July 2009 in Hubballi; mother Ambabai a Carnatic singer who gave up her own singing; student of Sawai Gandharva.
- T. N. Rajarathnam Pillai: 1898 to 1956, Thiruvavaduthurai.
- Nanjiyamma: Irula singer from Attappadi; National Film Award for best female playback singer, 68th awards, announced 2022, for a song in "Ayyappanum Koshiyum" (2020). Sources differ on her birth year, so none is given.
- Winkel and Maelzel: Winkel's pendulum about 1814; Maelzel's patents 1815 (France 14 September, England 5 December). That a Dutch body ruled for Winkel is reported in secondary sources only; the text says "accounts say".
- Hohle Fels flute: griffon vulture bone, five finger holes, found 2008, published 2009 by Conard's team. Ages given in sources range from about 35,000 to about 40,000 years; the text gives the range.
- Divje Babe bone: found 1995 by Ivan Turk; flute or hyena tooth marks (Diedrich 2015) is still disputed; the text says so.
- Kudumiyanmalai music inscription: 7th century in the first edition (Epigraphia Indica), 8th century in more recent readings. The text says scholars differ.
- Hindustani Rupak: 7 beats, 3 + 2 + 2. Carnatic Rupaka: 6 beats formally (often counted as 3 in practice). The text states the name clash.

## From knowledge (not looked up again)
Sound and the body
- Vocal folds vibrate roughly 100 to 300 times a second in speech (hedged, varies by person). Manuel García saw his own vocal folds with a mirror in 1854.
- String rules (length, tension, weight); four times the tension doubles the frequency; Mersenne 1636; Vincenzo Galilei's weight experiments in the 1580s. A clamped ruler: half the length gives about four times the frequency.
- Human hearing about 20 to 20,000 Hz. Speed of sound about 340 m/s in air, about 1,500 m/s in water. Stapes about 3 mm, the smallest bone. Roughly 15,000 hair cells per ear; not replaced in mammals; replaced in birds, fish and frogs.
- 10 dB is ten times the sound energy and sounds about twice as loud. Typical decibel examples on the slider are approximate and marked as such.
- Overtones at whole-number multiples for strings and pipes; drum skins not, except the loaded skins of tabla and mridangam (Raman and Sivakali Kumar, Nature, 1920; Raman's sand-pattern work came later, and the text says "in later work"). Timbre has no single measure (Helmholtz 1863; Grey 1977; McAdams).
- The 2024 reports of gene therapy for one inherited form of deafness (OTOF gene) in children.
- Dean Shibata's 2001 report on Deaf students' brains responding to vibration (a conference report; described as small).

Maths
- Octave 2:1, fifth 3:2, fourth 4:3. Pure-ratio ladder used on the session 4 slider: 9:8, 5:4, 4:3, 3:2, 5:3, 15:8 (the text says traditions differ on Re, Dha, Ni).
- Equal temperament: Zhu Zaiyu 1584; Simon Stevin's unprinted manuscript about the same years; twelfth root of 2 is about 1.0595; equal-tempered fifth above 240 Hz is 359.6 Hz.
- Mesopotamian tuning tablets (about 1800 BCE); Chinese pitch-pipe method of thirds (Lüshi Chunqiu, about 239 BCE); the two-veena demonstration in the Natya Shastra (date uncertain, stated as such); the Pythagoras hammer legend recorded centuries later and physically wrong.
- Virahanka (about 600 to 800), Gopala (about 1135), Hemachandra (1089 to 1172, wrote about 1150); Fibonacci 1202. Counts 1, 2, 3, 5, 8, 13, 21, 34 checked by listing.
- All worked sums re-done by hand (common multiples 24, 40, 48, 14; pendulum at 1 m and 0.25 m against the app's own formula; 14 beats at 84 BPM = 10 s; Meenu's tune adds to 7 + 7 with 14 notes).

Tala and naming
- Adi tala: 8 beats, 4 + 2 + 2, clap and three finger counts, clap-wave, clap-wave. Teental: 16 beats, claps on 1, 5, 13, wave on 9; theka as written. Rupak theka "tin tin na, dhin na, dhin na".
- Swara names and their Sanskrit long forms; Carnatic "Ri, Da", Hindustani "Re, Dha"; Sa and Pa fixed, the rest in two forms, twelve places. Fixed "do" in France, Italy, Spain; movable elsewhere. Guido of Arezzo, about 1025, "ut re mi fa sol la". Purandara Dasa (about 1484 to 1564) credited by tradition with the beginners' lessons.

Brain, feelings, animals
- Rauscher, Shaw and Ky 1993 (36 students; effect about 10 to 15 minutes; later checks found little).
- Salimpoor and colleagues 2011 (dopamine and musical chills). Fritz and colleagues 2009 (Mafa listeners). Musical anhedonia in "a few in every hundred" (Mas-Herrero and colleagues 2014).
- Sandra Trehub's infant studies (single-note changes; infants versus adults on unfamiliar scales and rhythms; infant-directed singing; babies staying calm longer with song than speech).
- Kelly Jakubowski's earworm study (hedged as "tend to").
- Patel and Snowball 2009; Cook and Ronan 2013; Winkler, Honing and colleagues 2009 (newborns and the beat).
- Dolscheid, Majid and colleagues 2013 (Dutch high/low, Farsi thin/thick) and the 2014 infant study. McDermott and colleagues 2016 (Tsimane' listeners). Savage and colleagues 2015 (304 recordings). Mehr and colleagues 2019 (315 societies).
- Payne and McVay 1971; Katy Payne on changing songs and, with Linda Guinee, rhyme-like endings; Frank Watlington's recordings; Katy Payne and elephant infrasound 1984; Garland and colleagues 2011 (song spreading east across the South Pacific). Hoolock gibbon duets. Syrinx with two sides.
- Views in the "why music" block: Darwin 1871; Pinker 1997; Trehub and Dissanayake; Dunbar; Savage and colleagues.

People
- M. S. Subbulakshmi 1916 to 2004 (mother Shanmukhavadivu, veena; first record at about ten; United Nations 1966; Ramon Magsaysay Award 1974; Bharat Ratna 1998, first musician).
- Lata Mangeshkar 1929 to 2022 (born Indore; father died when she was thirteen; Bharat Ratna 2001; song count disputed, stated as such).
- Bismillah Khan 1916 to 2006 (born Dumraon; Red Fort, 15 August 1947; Bharat Ratna 2001). Ravi Shankar 1920 to 2012 (Bharat Ratna 1999).
- Evelyn Glennie, born 1965; deaf by twelve; teacher Ron Forbes; plays barefoot.
- Bangalore Nagarathnamma 1878 to 1952 and the Tyagaraja memorial at Thiruvaiyaru. Sukkanya Ramgopal, born 1957, ghatam. Gauhar Jaan's 1902 recordings. T. M. Krishna's "Sebastian and Sons" (2020). Bhatkhande 1860 to 1936; Janaki Bakhle's history. Braille music 1829.
- Jiahu flutes (7,000 to 9,000 years, crane bone); Ur lyres (about 4,500 years); Ugarit hymn (about 3,400 years); first sound playback 1877.

## Open, hedged or left out on purpose
- **Gangubai Hangal and caste.** Many profiles say she was taunted for her caste and for singing. The search did not turn up a source I could point to, so the text says only that many people then looked down on women who sang in public. A reviewer with a good source could say more.
- **Why Annapurna Devi stopped performing.** Accounts differ (hers, Ravi Shankar's, students'). The text says so and gives none of them.
- **T. N. Rajarathnam Pillai and Independence Day.** Often said that he played at the moment of independence. One source places a recital at Rashtrapati Bhavan with no date. Left out. "Credited with" is used for the longer bari nagaswaram.
- **How Rupak begins.** Sources disagree on whether beat 1 is counted as a wave (khali). The text says many teachers count it so and that teachers differ.
- **Sukkanya Ramgopal.** "Known as the first woman" on the Carnatic stage with the ghatam; the detail of being told a woman's hands were too weak is from her interviews as I remember them, and is written as "she has said".
- **Nanjiyamma's award** drew public objection from at least one trained singer; written as "some people said".
- **Parai history.** The caste stigma is well documented in general; no single group or person is named.
- **Mridangam black patch recipe.** Given only as "cooked rice and a dark mineral powder" (recipes differ between tabla and mridangam and between makers).
- **Winkel's legal win.** Secondary sources only.
- **Decibel examples** (mixer-grinder, motorbike, festival loudspeaker) are typical ranges, not measurements. Phone apps are said to be inaccurate.
- **Vocal fold rate, hair-cell count, natural tapping tempo** are given as rough figures.
- **Dates of the Natya Shastra, Pingala and the swara names** are uncertain and written as uncertain. The swara-and-animal list is marked as a tradition's teaching.
- **"Classical" and "folk" as labels of status**, and the account of the devadasi tradition being written out, follow current scholarship (T. M. Krishna, Davesh Soneji and others); they are positions, though widely held.
- **Raga and mood.** Written as a tradition's teaching and a trained listener's experience, not as a finding of science.
- Not covered here, left for the Carnatic and single-instrument journeys: the 72 melakarta scheme, gamaka in detail, jatis and nadais, Hindustani thaat, instrument families and how each instrument is built.
