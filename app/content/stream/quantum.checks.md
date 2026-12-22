# Atoms, light and the very small stream: what was checked, and what is open

File: `app/content/stream/quantum.json` (6 projects). Written December 2026. Levels: hiddenshape 1, halvepaper 2, zoomladder 3, cdspectro 4, quantumdice 4, photonrice 5. Stream key `quantum` still has to be added to `STREAMS` and `build.py` by whoever wires it in (not done here).

Project ids are unique across every file in `app/content/stream/`. Every `unit` named in a `behind` entry exists in `app/content/units/`. Each project links to units through `topics` and `words` (checked by running the `strmFits` rule on unit titles: 7 to 12 units match each project; for example photonrice matches `sci.light.what-is-light` and `sci.the-very-small.light-wave-or-packet`).

## Checked on the web while writing

| Claim in the file | Where | Source |
|---|---|---|
| A CD's data tracks are spaced 1.6 micrometres apart, so it is a reflection grating, about 625 tracks per millimetre | cdspectro | Colorado physics demo "CD as Reflection Grating"; HyperPhysics "Diffraction Grating". 1.6 micrometres is the nominal standard value; a real disc can differ a little |
| Worked angle for red 700 nm and violet 450 nm (sine = wavelength / 1,600 nm; about 26 and 16 degrees) | cdspectro | Our own arithmetic from the 1.6 micrometre figure (HyperPhysics works the same formula for 600 nm, about 22 degrees, which matches) |
| Raman announced the effect to newspapers on 28 February 1928; India's National Science Day (since 1987) marks it; historians say it was the announcement, not the day of discovery | cdspectro, people | The Wire, The Tribune, Wikipedia "C. V. Raman". The file says "announced", not "discovered" |

## Taken from our own quantum journey (`app/content/journeys/quantum.json`), already checked there

Kanada, the Vaisheshika and Jain thinkers, Leucippus, Democritus and Aristotle (halvepaper); Geiger and Marsden 1909, Rutherford 1911, Thomson's pudding picture, the mustard seed on a cricket pitch, Harriet Brooks (hiddenshape, quantumdice, zoomladder); Marietta Blau and Hertha Wambacher, Bibha Chowdhuri and D. M. Bose, Powell's pion and prize, Chowdhuri's life and the star named Bibha (hiddenshape); Saha and Payne, Henry Norris Russell (cdspectro); Raman's and Krishnan's lives, Landsberg and Mandelstam (cdspectro); S. N. Bose's life, the June 1924 letter to Einstein, bosons, Planck 1900, Einstein 1905 (photonrice); Meitner's life, the 1938 split, the 1944 prize to Hahn alone, Noddack, element 109 (zoomladder); Chien-Shiung Wu, Lee and Yang, the 1957 prize (quantumdice); half-lives of iodine (8 days), carbon-14 (about 5,730 years), potassium-40 (about 1.25 billion years); Bell 1964 and the 2022 prize to Aspect, Clauser and Zeilinger (quantumdice); Einstein 1905 and Perrin from 1908 on jiggling specks (halvepaper).

## From general knowledge, not checked against a source this time

A reviewer should look these over.

- Paper fibre about 0.02 mm wide; a cellulose chain about a nanometre wide (a chain is nearer half a nanometre; "about a nanometre" is a round figure); atoms about 0.1 to 0.3 nm across; 30 halvings of 30 cm give about 0.28 nm (our arithmetic), so the file says "about 30".
- A cup of 250 ml of water holds about 8 x 10^24 molecules, about 2^83 (our arithmetic: 250 g / 18 x 6.02 x 10^23).
- Sizes on the zoom ladder: rotli about 20 cm, rice grain about 1 cm, sand about 1 mm, hair about 0.1 mm, cell 0.01 to 0.03 mm, bacterium about 1 micrometre, virus about 100 nm, ribosome about 20 nm, DNA about 2 nm. Nucleus about 10^-14 to 10^-15 m. Quark: "no size found, smaller than about 10^-18 m" is from memory of collider limits (the figure differs by source); the electron statement ("no size measured") is also from memory.
- A light microscope cannot see below about 200 nm; scanning tunnelling microscope invented in the 1980s; X-ray scattering by crystals from 1912 and 1913.
- Charles and Ray Eames, *Powers of Ten*, 1977; the lakh (10^5) and crore (10^7).
- Geiger and Marsden: "roughly one in eight thousand" came back in the first tests (usual figure, from memory).
- Lenard 1902, Einstein 1905, Millikan's tests in the 1910s (Millikan at first sceptical), Einstein's 1921 Nobel Prize for the photoelectric law. Strong laser light can free electrons with two or more packets together (known as multiphoton effects).
- Energy of one green packet about 3.6 x 10^-19 joule, so one watt of green light is about 2.8 x 10^18 packets a second (our arithmetic: E = hc / wavelength at 550 nm). About 50 rice grains to a gram is a rough kitchen figure. The packet-card grain counts (red 2, blue 3, ultraviolet 4) keep roughly the right proportions between the real energies of red, blue and ultraviolet packets; the three door needs are made up to fit a game, though metals really do differ in how much each needs.
- Two coins in two boxes: 4 ways for different coins, 3 for alike ones, as photons are counted (Bose's way).
- Tube-light lines: mercury green at 546 nm, europium red-orange phosphor near 611 nm (the usual home-spectroscope calibration); white LEDs show a blue peak and a broad yellow hump with a dip between. Not tried by us.
- Newton 1666, Fraunhofer's mapped dark lines, Kirchhoff and Bunsen 1859 and 1860.
- Carbon-14 dating works back to about 50,000 years.
- The marble game: chance of a hit is (object width + marble width) / field width; our own simple geometry, not tried with real marbles.
- Statements about "a measurement" in quantum physics not needing a mind, and that quantum physics does not show that thoughts change reality: general understanding, consistent with the journey, but wording for children should be reviewed.

## Left open on purpose

- What the chance in radioactive decay means (hidden details, the views of Bohr, Einstein and others): stated as argued, with the Bell tests as the one thing settled (simple hidden details do not fit).
- How best to picture light (wave, packets, or something else): the file says the measurements are not in doubt and the pictures are.
- The projects were not built or photographed by us. The home spectroscope, the CD cutting step (a grown-up, safety glasses, a cloth; the whole-CD way is given) and the marble roof need a test run by a family. Nothing in the file is hot or mains-powered; the main cautions are never looking at the Sun, small marbles, beans and rice for little children, and a grown-up for scissors and the CD.
