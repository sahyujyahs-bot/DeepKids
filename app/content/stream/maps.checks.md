# Maps and place stream: what was checked, and what is open

File: `app/content/stream/maps.json` (10 projects, two at each level). Written December 2026.

Not yet wired in: the stream still needs its name in `app/build/combined/build.py` and an entry in `STREAMS` (`app/src/js/12-stream.js`). This file and `maps.json` are the only files written.

## Checked on the web while writing

| Claim in the file | Where | Source |
|---|---|---|
| Nain Singh Rawat: born 1830, Milam, Johar valley, Kumaon; Bhotia community; trained by the Survey of India; rosary of 100 beads instead of 108, one bead for each 100 paces; notes hidden in a prayer wheel; reached Lhasa in January 1866; height from the boiling point of water; Royal Geographical Society gold (Patron's) medal, 1877 | oldmaps, people; pacemap, people | Whipple Museum (Cambridge) "Pundits and the Great Game"; Himalayan Journal vol. 55 "The Survey of India and the Pundits"; Wikipedia "Nain Singh"; The Better India |
| Great Trigonometrical Survey began 10 April 1802 with William Lambton's baseline from St Thomas Mount, near Madras, about 12 km long | oldmaps, history | GPS World "Peak XV: the framework that measured Mount Everest"; Royal Society blog "Mapping India" (2023) |
| Radhanath Sikdar, chief computer; about 1852 his calculations showed Peak XV to be the highest measured; announced 1856 under Andrew Waugh; named after George Everest in 1865; how much credit is his is argued | oldmaps, people | Wikipedia "Radhanath Sikdar"; The Wire Science; Bhavana magazine "Scaling the Everest"; ExplorersWeb |
| Susan Gole (born 1935), *Indian Maps and Plans: From Earliest Times to the Advent of European Surveys*, Manohar, New Delhi, 1989 | oldmaps, history | Bulletin of SOAS review (Cambridge Core); library catalogues; History of Cartography vol. 2 book 1 |
| Mendha Lekha, Gadchiroli, Maharashtra: among the first villages to have community forest rights recognised under the Forest Rights Act, 2009 | oldmaps, history | Down To Earth; Business Today; Kalpavriksh |
| NATMO (Kolkata) Braille atlas of India, 2017, later in other Indian languages; plan to give copies free to schools for blind children | visitormap, people | Department of Science and Technology and PIB releases; The News Minute; Deccan Herald; Down To Earth |
| Vasco da Gama's pilot from Malindi to Kozhikode, 1498: the old identification with Ahmad ibn Majid is now widely doubted; some sources call him a Gujarati; identity unsettled | needlecompass, history | Wikipedia "Ahmad ibn Majid"; World History Encyclopedia; Biblioteca Nacional de Portugal note |
| Harini Nagendra, *Nature in the City: Bengaluru in the Past, Present and Future* (2016), using old maps, records, photographs and oral histories; Dharmambudhi lake is now the Kempegowda bus station | timemap, history and people | Mongabay (2016); Environment & Society Portal, Arcadia "The Lake That Became a Bus Terminus" |
| Humpback mahseer: found only in the Kaveri basin; matched to the scientific name *Tor remadevii* in 2018; assessed Critically Endangered in 2018 | rivermap, people | Mongabay India (2019); Bournemouth University (2018); Wikipedia "Tor remadevii" |
| Kaveri: about 800 km long (sources give 765 to 805); source at Talakaveri, Kodagu; reaches the Bay of Bengal near Poompuhar; Kallanai credited by tradition to Karikala Chola | rivermap | Wikipedia "Kaveri", "Kallanai Dam", "Talakaveri"; IISc ENVIS page |
| Marie Tharp (1920 to 2006): drew the Atlantic floor from echo soundings; women were not allowed on the research ships; found the rift valley; Heezen first called it "girl talk"; earthquake map matched; North Atlantic map 1957 | contourhill, people | Science News; NOAA NCEI; Columbia Magazine; Woods Hole; Wikipedia |
| OpenStreetMap volunteers mapped roads and buildings during the Kerala floods of August 2018 | visitormap, people | OpenStreetMap wiki "Kerala Community Flood Response Mapping", "2018 Kerala Floods, India" (community-written) |
| Transport is a small share (about 5 to 6 per cent) of the greenhouse gases from food; Poore and Nemecek 2018 | foodmap, science | Our World in Data, "Food choice vs eating local" and food-miles pages |

## Sources disagreed, so the file stays vague on purpose

- **Height of Talakaveri**: 1,276 m and 1,341 m are both given. The file says "more than 1,200 metres" and uses 1,200 m as a round number in the sum.
- **Length of the Kaveri**: the file says "about 800 km".
- **Date of the Kallanai**: "roughly 2,000 years ago, though the exact date is not certain".
- **Nain Singh's death** (1882 or 1895 in different sources): left out.
- **Sikdar's exact figure and the "two feet added" story**: left out.
- **Who the 1498 pilot was**: given as argued.

## From general knowledge, not checked against a source this time

A reviewer should look these over.

- Clay tablet with a plan of Nippur, more than 3,000 years old. No drawn Harappan map found so far.
- Place cells (John O'Keefe, 1971), grid cells (May-Britt and Edvard Moser, 2005), Nobel Prize 2014. Honeybee waggle dance (Karl von Frisch): angle gives direction against the Sun, length of the waggle gives distance.
- Marshall Islands stick charts: shells for islands, sticks for swells; studied on land and not carried at sea.
- Muzham, span, angulam; ivory scale from Lothal; the metre from France in the 1790s; India's move to metric units after the 1956 Act.
- Magnetic domains; the Earth's field from moving liquid iron in the outer core; the field has reversed many times; magnetic north wanders by tens of kilometres a year; in India the gap between magnetic and true north is at most a few degrees (roughly 3 degrees west in the far south to 3 or 4 degrees east in the far north: please check against a current declination map).
- Kenneth Lohmann's experiments on young sea turtles and magnetic fields; more than one idea about how animals sense the field.
- Shen Kuo, 1088: magnetised needle, and that it points slightly off south; Chinese ships using the needle within a few decades.
- Rajendra Chola I's naval expedition against Srivijaya, 1025.
- Where crops grow (tea, coconut, wheat, rice, apples); most of India's salt from Gujarat, and Thoothukudi as the South's main salt centre.
- Pepper trade from Kerala to Rome about 2,000 years ago; Muziris and the Pattanam digs; tomato, potato, chilli, groundnut, guava and papaya from the Americas after about 1500.
- A very large share of Indian farm work is done by women while most farm land is in men's names (no number given).
- Contour interval of 10 or 20 m on many walking maps; heights measured from mean sea level.
- Kaveri details: tributaries (Hemavati, Kabini rising in Wayanad, Bhavani, Noyyal, Amaravati); the split into Kaveri and Kollidam at Srirangam; basin shared by Karnataka, Tamil Nadu, Kerala and Puducherry; Tiruchirappalli under 100 m above the sea; Noyyal polluted by dye works near Tiruppur; devarakadu sacred groves in Kodagu; kudimaramathu; Aadi Perukku; smooth-coated otters, mugger crocodiles and nesting birds at Ranganathittu; Arthur Cotton and the Kallanai; Poompuhar in old Tamil poems.
- Kaveri sharing: agreements of 1892 and 1924; tribunal set up 1990, final award 2007; Supreme Court judgment 2018 and a management authority.
- *Tor remadevii* is named in honour of the fish scientist K. Rema Devi (from memory of the species description; not re-checked).
- Loftus and Palmer, 1974 ("smashed" and "hit", and the broken glass that was not there).
- City renamings: Mumbai 1995, Chennai 1996, Kolkata 2001, Bengaluru 2014.
- Urvashi Butalia, *The Other Side of Silence*, 1998.
- Gauss, 1827: a sphere cannot be flattened without stretching. Mercator, 1569. Mercator stretch at each latitude is 1 ÷ cos(latitude): 1.25 at 37 degrees, 2 at 60, 2.9 at 70, 5.8 at 80, 11.5 at 85 (the slider's words follow these). Areas: Africa about 30 million sq km, India about 3.3 million, Greenland about 2.2 million.
- The Survey ran about seventy years (1802 to about 1871), George Everest led after Lambton's death in 1823; many workers died of fevers; Indian flag carriers and computers mostly unnamed. Chomolungma and Sagarmatha as the mountain's Tibetan and Nepali names. Kishen Singh as Nain Singh's cousin; Pundits named by code in reports.
- Villagers drawing their own boundary maps for Forest Rights Act claims is described in general terms; it was not confirmed for Mendha Lekha in particular, and the file does not say it was.
- Elizabeth Newton's tapping study, Stanford, 1990 (tappers guessed half, listeners named about 1 in 40). Shepard and Metzler, 1971, mental rotation.
- Harry Beck: diagram drawn 1931, turned down, trial printing 1933. Indian metro maps as diagrams.
- OpenStreetMap begun in 2004; surveys finding that only a small share of its mappers are women; the childcare example comes from published discussion of what gets mapped (no number given).

## Open choices for the founder

- **Borders.** No outline of India is drawn anywhere in the pictures, and the food map asks the child to use a printed map or atlas. The old maps project says that maps from different countries draw some borders differently, that many views are held, and that a line on a map is the mapmaker's claim. No side is taken.
- **The Kaveri dispute** is told as four views (Karnataka farmers, delta farmers, cities, ecologists). No side is taken.
- **The Great Trigonometrical Survey and the Pundits** are told as both science and empire.
- **The river is "the river"**, not "she" or "it", except that people's own words for the Kaveri are respected. The mountain is "the mountain".
- **Needle.** The compass uses a sewing needle, handled only by a grown-up (a piece of paper clip is offered instead). The family lesson rules say no sharp tools for children, so the grown-up does that step.
- **The Godavari** is the river in the existing rivers lesson, so this stream uses the Kaveri.
- **Links to other streams**: finding north with the shadow stick (Nature) and with Dhruva (Stars) is pointed to, not repeated.

## Wishes (3 of the 4 allowed)

1. needlecompass, "Why the needle turns": drag a magnet round a floating needle; it swings, overshoots, settles, and returns north when the magnet is taken away.
2. contourhill, "A contour line is a shoreline": a slider for the water height, with the hill from the side and from above, so the contour map builds up as the water rises.
3. oldmaps, "One measured line, and the rest from angles": drag the tree; the sight lines follow, the three angles are shown and always add to 180, and the two unwalked sides are worked out.

Each wish has a working picture in its place meanwhile (a drawing or a simple animation).
