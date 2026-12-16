# Clay stream: what was checked, and what is open

File: `app/content/stream/clay.json` (10 projects). Written December 2026.

## Checked on the web while writing

| Claim in the file | Where | Source |
|---|---|---|
| The oldest pottery found so far is from Xianrendong cave, southern China, about 20,000 years old; made by people who hunted and gathered; the dating has critics because of the cave's layers; first author Wu Xiaohong (Peking University), paper in *Science*, 2012 | pinchpot, history | Wu et al. 2012, "Early Pottery at 20,000 Years Ago in Xianrendong Cave, China" (ADS abstract); Boston University and archaeology.org reports |
| Keeladi: near Madurai, on the Vaigai; brick structures, ring wells, many potsherds, graffiti marks and Tamil-Brahmi names; Tamil Nadu archaeology department's 2019 report dates charcoal from one deep layer to about 580 BCE; critics say the charcoal, not the sherds, was dated; K. Amarnath Ramakrishna's report argues for an earlier start; the ASI asked him to revise it and he declined (2025) | coilpot, history | The Wire, Scroll, Deccan Herald, The Week, archaeology.org (2019 to 2025) |
| Harappan hollow clay bird whistles with a hole near the tail, from Harappa and Chanhu-daro; taken as evidence of toys | claywhistle, history | harappa.com slides ("Bird whistle", "Bird figurine/whistle from Harappa"); Penn Museum record for a Chanhu-daro whistle |
| Meenakshi Kesavan, ghatam maker of Manamadurai; thousands of hand strokes on each pot; Sangeet Natak Akademi award for 2013; died 7 November 2017 | claywhistle, people | People's Archive of Rural India ("When Meenakshi beats a pot 3000 times", and the tribute by Aparna Karthikeyan); Swarajya obituary. Not checked against the Akademi's own list |
| Andro, Manipur: coil pottery with no wheel, made by married women by the village's custom | coilpot, people | Outlook Traveller, 30 Stades, Wikipedia "Andro, Imphal East" |
| Neelamani Devi: born 1938, Thongjao, Manipur; first lessons from her mother; Padma Shri 2007 | coilpot, people | Wikipedia "Neelamani Devi" |
| Bankura horse: Panchmura village, Kumbhakar potters; hollow parts turned on the wheel and joined; whole families share the work; GI tag 28 March 2018 | clayhorse, people | handicrafts.nic.in, Wikipedia "Bankura horse", Deccan Herald |
| Ayyanar clay horses in Tamil Nadu; Pudukkottai as a centre; large figures take many days | clayhorse, people | DT Next, Outlook Traveller |
| Mansukhbhai Prajapati, potter of Wankaner, Gujarat; Mitticool clay fridge, begun after the 2001 earthquake | matka, people | The Better India, YourStory, National Innovation Foundation. Sources give 2002 and 2005 for the year, so the file says only "in the years after" |
| Potter's wheel: slow turning table first, fast wheel in Mesopotamia in the 4th millennium BCE | potfor, history | Wikipedia "Potter's wheel"; Baldi 2021 (IANSA) |

## From general knowledge, not checked against a source this time

These are standard, but a reviewer should look them over.

- Clay grains are flat plates smaller than 2 thousandths of a millimetre; water between them lets them slide (plasticity); drying shrinks clay as the plates move together; shrinking stops before drying ends.
- Many clays shrink about 4 to 10 per cent in length as they dry. The file says the child's own number is the true one.
- Dry clay slakes (falls apart) in water faster than damp clay; fired clay does not.
- Firing drives out water built into the clay minerals and joins the plates; the red of terracotta comes from iron and oxygen; low-fired terracotta stays porous.
- Burnishing lines up the surface plates and so makes a shine.
- A wick lifts oil through narrow gaps; the flame burns oil turned to gas, not mainly the cotton.
- Evaporation cools; a clay pot cools less in damp air.
- A hollow whistle (vessel flute): bigger hollow, lower note; an extra open hole raises the note.
- Aryabhata (499 CE): 62,832 around for 20,000 across, called approximate. Madhava of Sangamagrama, around 1400, series for pi.
- Velar potters make the Ayyanar horses (known from craft studies; the web search did not confirm the community name).
- Kondapalli and Channapatna toys are wood, not clay (said so in the file on purpose).
- Harappan clay toys: animals, wheeled carts, bulls with heads that nod. Mature Harappan period about 2600 to 1900 BCE. Wheel-made, black-on-red painted pottery in the Harappan cities.
- Words: agal vilakku (Tamil), pramida (Telugu), hanate (Kannada), pradip (Bengali); paanai, kunda, madike, kalam, matka, ghada; bhar (Bengali) for kulhad.
- Images for immersion made of river clay; plaster of Paris does not break down the same way; pollution boards have asked for clay and natural colours.
- Traditional pot shapes answer needs (narrow neck for carrying water, wide mouth for cooking, round base on three stones). Presented as reading the shapes, with no single inventor.
- Kulhad debate: proposals to bring kulhads back at railway stations; arguments about fuel, farm soil and potters' pay. No dates or names are given in the file.

## Open, and written as open in the file

- Where and when pottery began. Xianrendong is "oldest found so far"; the dates are questioned.
- How early pottery is in South Asia. The file names Mehrgarh and "the Ganga plain" (the claim for Lahuradewa, Uttar Pradesh) with no dates, and says the age is argued.
- Whether the potter's wheel spread from one place or was worked out in several. The Wikipedia line that Indus potters used the wheel "from 3500 BC" carries a citation-needed flag, so the file says only that much Harappan city pottery from about 2600 BCE was wheel-made.
- The age of Keeladi, and of the writing on its potsherds.
- Who made the Harappan whistles, and how exactly they were blown. The file says "as far as the finds show".
- Whether a clay seed pot helps a seed at all. The project is written as a test, and the child may find that it does not.
- How much a clay pot cools water. No number is promised; the child measures.

## Things a play-tester should try first

- **Clay whistle.** The hardest build. The steps follow the usual stick-and-window method, but a first whistle often stays silent. Test that the fault-finding list in step 6 is enough.
- **Seed pot.** Check that a thin pot of 3 parts clay to 1 part compost survives being filled with soil and buried.
- **Kulhad.** Check that the tumbler comes out cleanly with one layer of newspaper.
- **Diya.** A sun-dried lamp soaks up some oil. Check that one spoon of oil burns safely for a short time on a steel plate. Lighting is written as a grown-up's job throughout.
- **Matka.** A digital fever thermometer will not read room-temperature water; the need list says so.

## Notes for the app

- `days` here is a list of `{day, t, text, wait}` as `JOURNEYS.md` asks. The build (`app/build/combined/build.py`) and `12-stream.js` use `B.days` as a number taken from `checkins.json`. The two meanings need to be reconciled before `clay` is added to the build.
- The existing fields `after`, `topics` and `words` are kept on every project, because the stream page reads them.
- Pictures use only `draw`, `anim`, `slider` and `cards`. In `anim`, each `moves` path starts at the first point of the item it moves.
- Labels were sized for the 11-unit label font in a 200-wide picture and checked in a rendered sheet.
