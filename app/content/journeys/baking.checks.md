# Baking journey: what was checked, and what is open

File: `baking.json`. Twelve sessions. Written to sit beside `cooking.json` without repeating it: roti puffing, dissolving and melting, fermenting microbes, the turmeric test and browning are only pointed back to ("if you did the Cooking journey"), so a child can do Baking first.

## Format checks (run)
- JSON parses; 12 sessions; 9 or 10 blocks each, in the order of kinds in JOURNEYS.md.
- Every `{placeholder}` matches a `record` key in the same session.
- Every slider's ranges cover min to max with no gap.
- All 18 `unit` ids exist as `app/content/units/*/<id>.L*.json`: sci.chemistry.acids-and-bases, sci.changes.chemical-reactions, sci.changes.reversible-and-irreversible, sci.chemistry.reaction-energy, sci.changes.kitchen-science, sci.materials.testing-materials, sci.microorganisms.helpful-microbes, sci.states.expanding-when-hot, sci.how-we-know.fair-tests, sci.energy.heat-moves, sci.food.where-food-comes-from, sci.body.digestion, sci.food.nutrients, sci.body.immune-system, math.fractions.halves-and-quarters, math.fractions.fractions-of-a-whole, math.weight-capacity.weight, math.time.daily-time.
- None of "too advanced", "when you are older", "five senses", "just a theory". Yeast, microbes, defence cells and the wheat plant are "they/who/she"; every "it" was read and refers to dough, bread, sap or a disease.
- Mainly maths: `ratio`, `air`, `cups` (plus maths blocks in puff, gluten, heat, pav, bake). History and people: `first`, `pav`. Body: `body`. Sims in 9 sessions (grow ×2, paint, float, scoop, bits, slider ×2, tree, and three `anim`).
- Three `wish` animations: bubbles forming in batter (puff), gluten strands lining up under kneading (gluten), heat front moving into a cake (heat).

## Claims checked by web search (December 2026)
- Mambally Bapu, Royal Biscuit Factory, Thalassery, 1880; plum cake for Murdoch Brown, December 1883; learned biscuit-making in Burma; blacksmith made the mould; no document from the time. (The News Minute, The Better India, Kerala Tourism, Deccan Herald.) Written as "the story told in Thalassery and by his family".
- Goa: poder from Portuguese padeiro; Jesuits said to have taught baking in the mid-1500s; Salcete (Majorda) families; toddy used because there was no yeast; pao, poi, undo, kankon. (Outlook Traveller, Herald Goa, Homegrown, citing Fátima da Silva Gracias, *Cozinha de Goa*.) Written as "accounts of Goan food history say".
- Coeliac disease in India: 23,331 adults, about 1.23% in the North, 0.10% in the South (Ramakrishna, Makharia and colleagues, 2016; PMC and Springer reviews). Written as "roughly one in a hundred" and "about one in a thousand".
- Aquafaba: Joël Roessel, December 2014; Goose Wohlt, March 2015, coined the name (Wikipedia, Merriam-Webster). Sources call Roessel a musician, a cook or a chef, so no profession is given for him.
- Kalibangan: tandoor-like ovens in houses of the early (pre-Harappan) layer (Penn Museum, harappa.com). Written as "in the oldest layers".

## Claims stated from standard knowledge, not looked up again this session
- Soda + acid gives carbon dioxide, water and a salt; soda breaks down by heat above about 80 °C leaving sodium carbonate (soapy); turmeric turns red with a base; soda with vinegar or lemon takes heat in.
- Alfred Bird's baking powder, 1843, made for Elizabeth Bird, who could not eat eggs or yeast; Eben Horsford's patent, 1856.
- The Lavoisiers: weighing in closed vessels; the 1789 book; Marie-Anne Paulze Lavoisier's drawings and her translations from English; Lomonosov's earlier statement.
- Gluten from glutenins and gliadins; Beccari's dough-washing, reported 1728 and printed 1745; mian jin in Chinese writing of about the 11th century.
- Yeast: fastest at about 30 to 40 °C, dies at about 55 to 60 °C. Starch swelling from about 60 °C; egg proteins setting from roughly 60 °C; browning above about 140 °C.
- Raymond Calvel's rest before kneading (1970s); Jim Lahey's no-knead loaf (newspaper, 2006).
- Boussingault, 1852: bread stales even when sealed; staling as starch re-ordering; faster in the fridge.
- Measures: 5 mL teaspoon, 15 mL tablespoon, 16 tablespoons in a 240 mL cup; cups of 200 and 250 mL in India (matches cooking.json).
- Fannie Farmer, 1857 to 1915; level measures; the 1896 cookbook printed at her own cost.
- Conduction time growing with the square of the thickness (the simplest case; the text says a real cake differs and asks the child to compare).
- Shubayqa 1, Jordan: bread about 14,400 years old, about 4,000 years before farming; Arranz-Otaegui, González Carretero, Richter and colleagues, 2018.
- Mehrgarh farming about 9,000 years ago; bakeries for pyramid workers in Egypt; Pompeii loaves in eight wedges; "tandoor" through Persian from a Mesopotamian word.
- K. T. Achaya, 1923 to 2002, born in Kollegal; the 1994 book; iddalige in a Kannada work of about 920 CE and a Sanskrit text of about 1130 CE; his Indonesia suggestion and the doubts about it.
- Lijjat: March 1959, seven women in Girgaum, 80 rupees borrowed, Jaswantiben Popat among them. Annapurna Mahila Mandal, 1975, Prema Purao.
- Ramazzini, 1633 to 1714; the 1700 book on workers' diseases with a chapter on bakers and millers; baker's asthma.
- Digestion of starch by amylase; wheat low in lysine and dals rich in it; coeliac disease (villi flattened, genes carried by about a third of people, tests done while still eating wheat, lifelong gluten-free food); Dicke (1905 to 1962), the Hunger Winter of 1944 to 1945, van de Kamer and Weijers, thesis 1950; Samuel Gee, 1888; Aretaeus.
- Biesiekierski and Gibson, Monash: trials of 2011 and 2013.
- WHO 2015 guideline on free sugars (under a tenth of energy). WHO on smoke from household fuels.
- GI tags for the Tirupati laddu and the Dharwad pedha.

## Left open or hedged: please look at these
1. **Baker and Mize (1940s)**: the finding that yeast inflates air bubbles made in mixing and cannot start new ones, shown by mixing dough without air. Stated as "bakery scientists showed this in the 1940s", with no names. Worth a second look at the original.
2. **"Soda is roughly three to four times as strong as baking powder"** and "about a quarter teaspoon of soda per cup of flour": cooks' rules of thumb, and said to be so.
3. **Vada pav and Ashok Vaidya**: "usually credited", "in the 1960s". Popular accounts, no document seen.
4. **Dotivala bakery, Surat, and the Dutch ovens**: given only as the bakery's own family history.
5. **Irani cafés and Kashmiri kandur breads**: general, undated statements. The afternoon bread is spelt "tsochwor"; spellings vary.
6. **Barefoot College, Tilonia, women solar-cooker engineers**: stated from memory, no date given. Please confirm before publishing.
7. **Coeliac disease reported in north Indian children in the 1960s**: stated without a name (I believe B. N. S. Walia, Chandigarh, 1966, but did not verify).
8. **Fátima da Silva Gracias**: named as one writer on Goan food history; the view beside her name is a summary of such accounts, not a quotation.
9. **Papad khar, sajji khar and ash water of the Northeast** as older base-rich leaveners: true in general; no dates claimed.
10. **Rasashastra and weighing**: a general statement; no text or date named.
11. **Aquafaba chemistry** (proteins and saponins): said to be still being worked out.
12. **Weights of a cup** (flour about 120 to 130 g, sugar about 200 g): rounded, and they vary with how the cup is filled; the text says so.
13. **Bebinca baked with embers on the lid**: "traditionally".
14. **Folk stories of the word pav** ("a quarter", "kneaded by foot"): reported as stories; the Portuguese origin is given as the accepted one.
15. **The "five signs" reel**: described only as "a science teacher cooks a pancake in front of her class". No teacher or channel is named.

## Things a reviewer may want to try in a kitchen
- The journey pancake (1 cup flour, 1 cup thin buttermilk, 1 tablespoon sugar, ¼ teaspoon soda, pinch of salt) was not test-cooked here. Batter thickness will vary with the flour; the count "about 6 small pancakes" is an estimate and the maths uses the child's own count where it can.
- Steaming times for the 1 cm and 3 cm katori cakes are the child's to measure; none are claimed.
- The chew test for sweetness is faint and some people do not notice it; the text says so.

## Wish animations built
- Session 2 (puff): `batter`, a cross-section of batter on a tawa with a "how much soda" slider (0 to 10). Soda grains and acid drops meet and make a bubble that grows, rises and pops; holes stay at the top; none stays flat and too much turns yellow and "soapy". Only a few bubbles are drawn (the words say a real pancake has millions).
- Session 6 (gluten): `gluten`, strands under sliders for pushes and folds, rest and gas. Tangle to parallel sheets; rest makes them wavy again; gas is held only when the strands are lined up. A simple picture of a net of two proteins (the words say so). The slider is in pushes, not a measured number.
- Session 9 (heat): `cake`, minutes and thickness sliders. The heat is a real one-direction conduction sum (diffusivity about 0.0723 cm² a minute, which puts a 4 cm cake's middle at 80 °C at about 35 minutes). The surface is kept at 100 °C while wet and then rises to 180 °C; browning counts the time above 120 °C. It is a simple picture: top and bottom heat only, no tin sides, and the surface thresholds are chosen for the picture, not measured.
