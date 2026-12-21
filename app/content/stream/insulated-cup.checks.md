# "Design a cup that keeps a drink warm": what was checked, and what is open

Project `warmcup`, the last one in `app/content/stream/kitchen.json` (Kitchen stream, level 3). Written December 2026.

## Checked on the web while writing

| Claim in the file | Where | Source |
|---|---|---|
| James Dewar made the vacuum flask in 1892 for laboratory work; he did not patent it | behind, people | Wikipedia "Vacuum flask" (History) |
| Two German glassblowers, Reinhold Burger and Albert Aschenbrenner, saw in 1904 that the flask could keep drinks hot or cold, made a sturdier one for everyday use and named it Thermos; Dewar went to court and lost | behind, people | Wikipedia "Vacuum flask"; Wikipedia "Thermos LLC"; thermos.com history page (search result) |
| The vacuum cuts conduction and convection; silvering the walls facing the gap cuts radiation; most remaining loss is through the neck and opening | behind, people | Wikipedia "Vacuum flask" (Design) |
| South Indian filter coffee is served in a metal (stainless steel) tumbler with a dabarah, and poured back and forth between the two to cool it and make froth | behind, history | Wikipedia "Indian filter coffee" |
| Kulhad: a clay cup with no handle and no glaze; some of the tea soaks into the clay; people describe an earthy taste; said to go back to the Indus valley; railways tried more than once to bring kulhads back | behind, history | Wikipedia "Kulhar" and news reports found by search |

## From general knowledge, not checked against a source this time

A reviewer should look these over.

- Particles always jiggle, faster when warmer; heat is energy passing from warmer to cooler; things end up equally warm. The file says this picture is a simple one.
- A steel plate feels colder than wood at the same temperature because steel carries heat from the hand faster.
- Conduction, convection, radiation in plain words; infrared is a kind of light and crosses empty space.
- Water leaving an open cup as vapour takes a lot of heat with it (the same cooling as sweat drying). The file says the top is "often a big way out", not "the biggest".
- Still air conducts heat more slowly than wood or paper; wool, feathers, cotton wool, scrunched paper and double windows hold air still. Wool makes no heat.
- Shiny foil: metal, so it conducts well by touch; a shiny surface sends out fewer heat rays than a dull one and turns rays back. The file does not say foil helps a cup; it says to test.
- Newton wrote on cooling in 1701; the rule (bigger gap, faster cooling) works well for small gaps and is only roughly right otherwise.
- Dewar worked in London (the Royal Institution).
- Brass dabarah sets are kept in many South Indian homes. The Wikipedia page mentions only steel. Both spellings, dabarah and davara, are in use.
- Most fever thermometers read only close to body warmth (about 32 to 43 degrees Celsius).
- Safe water: the file says "warm, like bath water, a hand kept in comfortably", checked by the grown-up's hand, and 40 to 45 degrees Celsius if a thermometer is used.

## Open, and written as open in the file

- Which of the four ideas wins. The file says only that lids and trapped air usually help a lot, and that the child's test decides.
- Whether foil helps a cup enough to notice.
- Whether a thick clay kulhad keeps tea warm longer than a thin steel tumbler. No careful test was found; the file offers it as a test to run.
- Whether kulhad-shaped cups really come from Indus valley digs. Only Wikipedia-level sources say so, so the file says "are said to have been found".
- Who first made a vacuum-walled vessel. Wikipedia's page on Adolf Weinhold and its talk page point to Weinhold in 1881, with weak sourcing and dates that do not fit Dewar's 1892. The file says accounts do not agree and that we could not settle it.
- The credit line says the first flasks were glass and made by skilled glassblowers. That hand-made glass flasks came first is standard; no source was found for the names of any glassblowers other than Burger and Aschenbrenner, so none are named.

## Made-up numbers

Kayal's thermometer readings in the two maths cards (plain cup 45, 37, 33, 29; lid and double wall 45, 42, 39, 35; room 28) are an example, and the file says so. They follow the usual shape of cooling but were not measured. A play-test should replace them with real readings if they turn out far off.

## Things a play-tester should try first

- **Is the feel test enough?** Water that starts at 40 to 45 degrees in a small steel tumbler may be near room warmth after 60 minutes in a warm room, with the cups hard to tell apart by finger. If so, read at 0, 10, 20 and 30 minutes, or use bigger cups. Putting the cups in order from warmest to coolest is likely to work better than the 1 to 5 rank.
- **The spoon test with warm water.** A steel spoon in bath-warm water gets only a little warm at the handle. The plate-and-board touch test in the same step is the stronger clue.
- **The cardboard lid** goes soft with damp after an hour. A small steel plate or saucer is a fair swap, but then every lidded cup must use the same kind.
- **Three cups, two rounds.** Results from different rounds are compared through the plain cup. Check that children follow this.

## Notes for the app

- `topics` are `sci.energy` and `sci.how-we-know`; `words` are "heat moves", "heat and temperature", "fair test". With these the app links the heat, heat-moves and fair-tests lessons, and not "Using the Sun's heat" or the engines lesson. `sci.electricity.conductors-and-insulators` is left out on purpose: that lesson is about electricity, not heat.
- There is no maths lesson on tables and graphs yet (only `math.data.sorting-and-tallies`, Class 1), so the first maths card links to `sci.how-we-know.fair-tests` instead. Change it when a data lesson exists.
- The project is long: 13 steps and a five-day plan. The other Kitchen projects have 5 to 8 steps.
