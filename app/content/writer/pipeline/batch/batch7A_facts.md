# Batch 7A fact check (checked 2026-12-03)

Method: web search (WebSearch mainly, Parallel_Search for unit 1 first half), each item with a second differently worded query where the first was thin. C = CONFIRMED, COR = CORRECTED, UNV = UNVERIFIED (text hedged or claim removed). Patch files: `app/content/writer/pipeline/patch/<id>.facts.json` and `.facts2.json` (facts2 only rewrites `playtest.verify`).

Totals: unit 1: 50 C, 3 COR, 2 UNV. Unit 2: 56 C, 1 COR, 2 UNV. Unit 3: 68 C, 4 COR, 3 UNV (row 76 repeats earlier rows and is not counted).

## sci.health.how-diseases-spread.L4

| # | Claim | Result | Source | Change |
|---|---|---|---|---|
| 1 | Sushruta Samhita lists illnesses spreading by touch, breath, eating together, sharing beds and clothes | UNV | Only a secondary essay (wisdomlib, framed on Charaka) found; no Sushruta chapter/verse text | Text now "is usually read as listing"; kept in playtest.verify |
| 2 | Kwok 2015: about 23 face touches an hour, nearly half to mouth/nose/eyes | C | pubmed.ncbi.nlm.nih.gov/25637115 (23/h; 44% mucous) | none |
| 3 | Measles virus in room air up to about 2 hours | C | cdc.gov/measles/hcp; WHO measles fact sheet | none |
| 4 | Measles: 12 to 18 infected, 95 in 100 must be protected | C | ECDC measles facts; WHO fact sheet | none |
| 5 | Incubation: cold 1-3 d, flu about 2 d, chickenpox about 2 weeks; flu contagious from a day before, chickenpox 1-2 days before rash | C | CDC flu "About Influenza"; CDC/WHO chickenpox; Merck Manual (cold 24-72 h) | none |
| 6 | Ross: Secunderabad 1897, bird malaria Kolkata 1898, Nobel 1902, Grassi 1898 and the quarrel | C | nobelprize.org Ross lecture and ceremony speech; Parasites & Vectors 2010 | none |
| 7 | Assistant Mohammed (Mahomed) Bux | C | Ross Nobel lecture (footnote credits Mahomed Bux) | none |
| 8 | Patient Husein Khan | C | Malaria Journal 2013 (doi 10.1186/1475-2875-12-232); PMC2636258 | none |
| 9 | Kishori Mohan Bandyopadhyay as lab assistant | UNV | Popular accounts and one journal note only; role disputed on Wikipedia talk; not in Ross's papers | Text already hedged "By some accounts"; kept in playtest.verify |
| 10 | S. N. De, Kolkata, 1959, cholera toxin | C | PMC2828792; Nature Dec 1958/1959 (via Resonance 2012) | none |
| 11 | Mahalanabis 1971 refugee camps, ORS | C | NLM Against the Odds; Lancet obituary; WHO SEA J Public Health 2012 | none |
| 12 | Semmelweis, Vienna, 1847 | C | WHO hand hygiene guidelines (NCBI NBK144018) | none |
| 13 | Luby, Karachi: about half as much diarrhoea and pneumonia | C | Lancet 2005 (pneumonia -50% under 5; diarrhoea -53%) | none |
| 14 | Wu Lien-teh mask, plague 1910-1911 | C | PMC9448316 | none |
| 15 | Peter Tsai charged filter 1990s; N95 = at least 95 in 100 | C | Nature 2020 Tsai interview (invented 1992, patent 1995); NIOSH 2021-123 | none |
| 16 | Bangladesh trial: about 600 villages, about one-tenth fewer symptomatic cases | C | PMC9036942 (Science 2022; prevalence ratio 0.91) | none |
| 17 | Cochrane 2023 review and editor's statement | C | cochrane.org statement (Soares-Weiser, 10 Mar 2023) | none |
| 18 | 239 scientists' letter, July 2020 (Morawska, Milton) | C | academic.oup.com/cid/article/71/9/2311 | none |
| 19 | Randall, Ewing, Marr, Jimenez 2021 | C | Interface Focus 11(6):20210049 (doi 10.1098/rsfs.2021.0049) | none |
| 20 | Skagit choir, March 2020: about 60 singers, 2.5 hours | COR | CDC MMWR 69(19): 61 attended, 53 cases (122-member choir) | "Most of the choir fell ill" became "Most of the singers there became ill, by test or by their signs" (only 61 of 122 attended) |
| 21 | Wells and Riley guinea pigs, TB ward air, 1950s | C | JHU Hub 2020; VA research page; CDC stacks (Riley 1959) | none |
| 22 | Nightingale, Notes on Nursing, 1859 | C | Project Gutenberg ebook 12439 (1859/1860 editions) | none |
| 23 | Haffkine plague vaccine, Mumbai 1897, tested on himself | C | Haffkine report 16 Jan 1897 (self-inoculated 10 Jan); BBC 2020 | none |
| 24 | Pulse Polio from 1995; last wild polio case 2011 | C | NHM Pulse Polio note; WHO SEARO (13 Jan 2011, Howrah) | none |
| 25 | Smallpox: India last case 1975, world free 1980; coercion in last phase | C | PMC4078488; Bhattacharya and Dasgupta; Wikipedia 1974 epidemic (allegations of forced vaccination) | none (already attributed to historians) |
| 26 | Pettenkofer drank cholera bacteria 1892 | C | LMU 2018; BMJ 19 Nov 1892 via Cabinet; PSPH Munich (7 Oct 1892) | none |
| 27 | About a quarter of people carry TB bacteria | C | WHO TB fact sheet | none |
| 28 | RATIONS, Jharkhand, 2023, about 40 in 100 fewer new cases | C | Lancet 402:627 (39-48% reduction) | none |
| 29 | Cremer's group, garden ants | C | PNAS 2018; Annu Rev Entomol 2018 (Lasius neglectus) | none |
| 30 | Hygienic behaviour in honeybees | C | Apidologie 2020 (Spivak and Danka) | none |
| 31 | Mandrills groom parasitised groupmates less | C | Science Advances 2017 (doi 10.1126/sciadv.1601721) | none |
| 32 | Mary Mallon held more than 20 years | C | PMC3959940 (26 years in two stretches); UC Press (23 years second stretch) | none |
| 33 | "Other carriers were not held for so long" | COR | Not documented in sources; the unit's own open question | Now "Few other carriers are known to have been held for so long." |
| 34 | WHO naming guidance 2015 | C | WHO news 8 May 2015 | none |
| 35 | "Quarantine" from forty days, Venice, 1300s | COR | UC Press / PMC3559034: Dubrovnik 1377 (30 days, later 40), Venice 1348 (NOVA) | Text now says Dubrovnik and Venice, thirty then forty days (explanations.18.examples.1, terms.38.example) |
| 36 | Flu peaks in monsoon in much of India, winter rise in the north | C | Chadha 2015 PLOS ONE; CDC EID 2014 (Srinagar) | none |
| 37 | Bleier and team 2022 | C | J Allergy Clin Immunol 2022; Harvard Medical School (nose cooled by 5 C) | none |
| 38 | Shaman and Kohn 2009 | C | PNAS 2009 (PMC2651255) | none |
| 39 | Johnson and Eccles 2005 | C | Family Practice 22:608 (180 subjects, 20 min foot chill) | none |
| 40 | Reason cheese model 1990 | C | Mackay blog citing Reason, Phil Trans 1990 | none |
| 41 | Mackay version 2020 | C | NYT 5 Dec 2020; Virology Down Under | none |
| 42 | Goldman on surfaces, 2020 | C | Lancet Infect Dis 2020 | none |
| 43 | Strachan 1989 | C | IFH summary; Frontiers Allergy 2022 | none |
| 44 | Rook "old friends" | C | Rook, Frontiers Allergy 2023; PMC1774411 | none |
| 45 | Downes and Blunt 1877 | C | Nature 12 Jul 1877; Proc R Soc 26:488 | none |
| 46 | Snow, Broad Street 1854; brewery workers | C | Snow's report (johnsnow.matrix.msu.edu): 70 workmen, none ill; text keeps "said to have stayed well" | none |
| 47 | Henry Whitehead | C | Wikipedia Henry Whitehead (priest); Chave 1958 | none |
| 48 | Pacini 1854 | C | Microbiology Spectrum 2016 | none |
| 49 | Koch Egypt 1883, Kolkata 1884 | C | Microbiology Spectrum 2016 (isolated pure culture, announced 7 Jan 1884) | none |
| 50 | Rabies first aid, soap and water 15 minutes | C | WHO rabies PEP protocol 2024 | none |
| 51 | Tirukkural chapter on medicine | C | Kural 948 (chapter 95): study the disease, its cause, then the remedy (paraphrase) | none |
| 52 | Tattvartha Sutra, beings support one another | C | Tattvartha Sutra 5.21 "parasparopagraho jivanam" | none |
| 53 | Thich Nhat Hanh, interbeing, paper | C | Peace Is Every Step; Awakin.org reprint | none |
| 54 | Abaluck trial published 2022 (first reported 2021) | C | Science 2022; NCRC preprint Aug 2021 | none |
| 55 | Shaman and Kohn and the guinea pig work it built on | C | PMC2651255 (reanalysis of guinea pig studies) | none |

## sci.microorganisms.viruses.L4

| # | Claim | Result | Source | Change |
|---|---|---|---|---|
| 1 | Sizes: hair about 70 um, cell about 20 um, gut bacterium about 2 um, flu about 100 nm, rhinovirus about 30 nm, most viruses 20-300 nm | C | PMC9749468 (rhinovirus ~30 nm); PMC7173534 (flu ~100 nm); Wikipedia/OpenLearn size lists (hair 17-181 um, text says "about") | none |
| 2 | About 500 bacteria across a printed full stop | C | Arithmetic from stated assumptions (1 mm / 2 um) | none |
| 3 | TMV about 2,000 (2,130) coat proteins | C | PMC7150055 (2130 copies; 300 x 18 nm) | none |
| 4 | Rhinovirus coat, 20 triangular faces | C | PMC3553670 and others (icosahedral capsid) | none |
| 5 | Light 400-700 nm; light microscope limit about 200 nm | C | Lodish 8e; Purdue (0.2 um limit). The 400-700 nm band is the standard rounded visible range; no page quoted it | none |
| 6 | Ruska and Knoll 1931; first virus pictures by late 1930s | C | Ruska Nobel bio; Kausche, Pfankuch, Ruska 1939 (Naturwissenschaften 27:292) | none |
| 7 | Almeida: daughter of a Glasgow bus driver, left school at 16 | C | BMJ 2008 obituary; Natl Geographic 2020 | none |
| 8 | Almeida first clear pictures of a human coronavirus, 1960s | C | Microbiology Society (seen 1964, published 1967) | none |
| 9 | Gut bacterium divides in about 20 min | C | J Bacteriol 2007 (20 min, E. coli K-12 in LB); Britannica | none |
| 10 | Flu virus on steel lasts about a day or two | COR | J Infect Dis 1982 (24-48 h); later studies hours to about a week | "often stops working within a day or two. Some tests found that it lasted longer." |
| 11 | One infected cell releases hundreds or thousands of viruses within hours | C | Burst size 8-120+ for T4 (J Bacteriol 1999; chemostat study); stated for animal viruses in general texts | none (text says "hundreds or thousands", which holds for many animal viruses) |
| 12 | Fraenkel-Conrat and Williams 1955 | C | PNAS 41:690 (1955) | none |
| 13 | Rosalind Franklin, TMV, 1950s | C | Nature 175:379 (1955) | none |
| 14 | More than 200 cold viruses; more than 150 rhinovirus kinds | C | CDC common cold; J Clin Microbiol 2014 and PMC 2021 (169 types) | none |
| 15 | Children six or more colds a year, adults two or three; cold about a week to ten days | C | Wikipedia Common cold (6-8 / 2-3); UMass Memorial (7-10 days) | none |
| 16 | Flu RNA in eight pieces | C | PMC5882089 and PubMed 31332385 (8 negative-sense segments) | none |
| 17 | Pandemics 1918 and 2009; many millions died in India in 1918 | C | Cambridge TRHS 2019 (at least 12 million); PMC4262128 (10-20 million) | none |
| 18 | Wild water birds carry flu viruses | C | Standard (CDC/WHO); text says "usually without making the birds ill" | none |
| 19 | Interferon, Isaacs and Lindenmann 1957 | C | Proc R Soc B 147:258 (1957) | none |
| 20 | Kluger's desert lizards, 1975 | C | Science 188:166 (1975), PubMed 1114347 | none |
| 21 | Elion refused lab jobs as a woman; acyclovir 1970s; Nobel 1988 | C | nobelprize.org Elion story; ASU Embryo Project | none |
| 22 | Smallpox inoculation before Jenner; Jenner 1796 | C | CDC smallpox history; Nature 2020 (14 May 1796) | none |
| 23 | Onesimus, Boston 1721 | C | Houghton Library blog; JSTOR Daily; History.com | none |
| 24 | Lady Mary Wortley Montagu | C | PubMed 17383778; Fordham Sourcebook | none |
| 25 | British accounts of Bengal inoculators in the 1700s | C | Holwell 1767/68 and Coult 1731 (PMC3407399; cikitsa blog); Wikipedia Variolation | none |
| 26 | Bengal inoculators "travelled from village to village" | UNV | Holwell/Coult confirmed as accounts; travelling detail not found | Text now "who by their accounts travelled from place to place"; in playtest.verify |
| 27 | Disputed Sanskrit passages | C | Boylston (claims traced to Madras Courier, 12 Jan 1819); Wujastyk; Wikipedia Variolation | none |
| 28 | Smallpox declared ended 1980; last natural case 1977 | C | CDC history of smallpox (8 May 1980; Ali Maow Maalin, 1977) | none |
| 29 | Hankin 1896, Ganga and Yamuna water | C | Annales de l'Institut Pasteur 1896; Nature 443:754; Wikipedia Hankin | none |
| 30 | Twort 1915, d'Herelle 1917 | C | PMC7653336; Nature 2006 | none |
| 31 | Eliava Institute founded 1923 | C | Chanishvili and Sharp, Microbiology Australia 2008; PMC9436386 | none |
| 32 | Phage bursts a bacterium in about half an hour, about a hundred new phages | C | J Bacteriol 1999 (latent period about 30 min, burst 120); PMC93561. Text says "perhaps a hundred" | none |
| 33 | Phage treatment in Georgia about a hundred years, Poland decades | C | PMC9436386 (Georgia since 1923); Frontiers Microbiol 2020 (Poland, Hirszfeld Institute 1952, clinic 2005) | none |
| 34 | Millions of viruses in a teaspoon of seawater; phages burst a large share of sea bacteria daily | C | Suttle, Nat Rev Microbiol 2007 (millions per mL; about 20% of microbes per day) | none |
| 35 | More viruses than stars in the visible universe | C | Smithsonian; Nat Geo 2013 (about 10^31 viruses; text says "by most estimates") | none |
| 36 | Suttle on viruses falling from the sky | C | Reche et al., ISME J 2018; UBC news | none |
| 37 | Only a few hundred viruses known to make people ill | C | Woolhouse 2012 (219 species); Edinburgh 2026 update (239 RNA viruses) | none |
| 38 | Bhindi yellow vein mosaic carried by whiteflies | C | 3 Biotech 2012; ICAR (Bemisia tabaci) | none |
| 39 | Papaya ringspot carried by aphids | C | Frontiers Plant Sci 2024; ICAR-IARI Pune | none |
| 40 | Striped tulips of the 1600s, virus, aphids | C | Britannica; Wikipedia Tulip breaking virus (Cayley 1928) | none |
| 41 | Mimivirus found 1992, Bradford cooling tower, taken for a bacterium about ten years | C | PMC4307781; Scitable (Rowbotham 1992, identified 2003) | none |
| 42 | Mimivirus 400-700 nm, about a thousand genes; flu about a dozen | C | ICTV Mimiviridae; Wikipedia APMV (capsid 400-500 nm, 750 nm with fibres; 979 genes) | none |
| 43 | The small virus of 2008 (Sputnik) | C | La Scola et al., Nature 2008 (doi 10.1038/nature07218) | none |
| 44 | About 8 parts in 100 of human DNA from viruses | C | PBS NOVA endogenous retroviruses; PMC3758191 | none |
| 45 | Syncytin shown to be viral in 2000 | C | Mi et al., Nature 403:785 (2000) | none |
| 46 | Koala retrovirus | C | Quanta 2015; Mol Biol Evol 2014 | none |
| 47 | NASA working definition of life | C | Standard NASA definition (self-sustaining chemical system capable of Darwinian evolution); not re-searched | none |
| 48 | Leprosy bacteria never grown outside living cells | C | Standard (WHO/CDC: M. leprae not cultured in vitro); not re-searched | none |
| 49 | Covishield used a chimpanzee adenovirus vector | C | WHO Covishield TAG report; CDSCO SmPC (ChAdOx1) | none |
| 50 | Gelsinger died 1999 | C | Science History Institute; LiveScience (17 Sep 1999) | none |
| 51 | Soap inactivates wrapped viruses in about 20 seconds | UNV | Only one industry-funded preprint (Mukherjee) and handwashing guidance found; no measured 20 s result | "Laboratory tests show ... within about 20 seconds" became "In laboratory tests, such viruses lost much of their power to infect within seconds of meeting soapy water. Health guides ask us to wash for 20 seconds to be sure." |
| 52 | Chickenpox virus and shingles | C | CDC chickenpox overview (virus stays in nerve ganglia) | none |
| 53 | HIV traced to primate viruses about a hundred years ago | C | Worobey 2008 (1908, 1884-1924); aidsmap | none |
| 54 | Measles from a cattle virus (rinderpest), rinderpest declared wiped out 2011 | C | FAO/OIE 2011; PMC3720037 | none |
| 55 | Pauling 1970 book; Hemila reviews | C | Cochrane CD000980 (2013); Hemila page on Pauling | none |
| 56 | Mayer 1880s, Ivanovsky 1892, Beijerinck 1898, Loeffler and Frosch 1898 | C | PMC7150144; EBSCO; Warwick | none |
| 57 | Chandogya Upanishad 6.12 banyan seed | C | Wisdomlib Chandogya 6.12 | none |
| 58 | Jain teaching on nigoda | C | Britannica Jaina philosophy; Wikipedia Nigoda | none |
| 59 | Lynn Margulis, life joining up, rejected for years | C | Berkeley Understanding Science; Linda Hall Library | none |

## sci.mind.brain-and-nerves.L4

| # | Claim | Result | Source | Change |
|---|---|---|---|---|
| 1 | Longest human neuron about one metre | C | BioNumbers 104901; Lancaster glossary | none |
| 2 | Giraffe looping nerve, several metres | C | Acta Palaeontol Pol 2012 (about 5 m) | none |
| 3 | Pulse about one-tenth of a volt, about a thousandth of a second | C | Hodgkin-Huxley model pages (ms-scale spike; roughly 100 mV swing) | none |
| 4 | Galvani, Bologna 1780s, publication 1791 | C | Whipple Museum; IEEE Spectrum | none |
| 5 | Lucia Galeazzi Galvani's part | C | Wikipedia Lucia Galeazzi Galvani; Encyclopedia.com (text hedged "Some accounts say") | none |
| 6 | Volta's battery 1800 | C | IEEE Spectrum; ETHW | none |
| 7 | Hodgkin and Huxley squid work | C | 1952 papers; Nobel 1963 | none |
| 8 | Helmholtz 1850, about 27 m/s in frog | C | Springer BF02915003; Schmidgen (about 90 ft/s) | none |
| 9 | Fastest human fibres about 100 m/s, slowest about 1 m/s | C | Review tables (A-alpha 80-120 m/s; C fibres 0.5-2 m/s) | none |
| 10 | Myelin added into the twenties | C | Ziegler et al., Nat Neurosci 2019 | none |
| 11 | Loewi 1921 two frog hearts | C | Wikipedia Vagusstoff; PMC4291908 | none |
| 12 | Golgi stain 1873; Cajal from 1887 | C | nobelprize.org 1906 articles | none |
| 13 | Shared Nobel 1906 and opposed lectures | C | nobelprize.org "How Golgi shared the 1906 Nobel Prize with Cajal" | none |
| 14 | Electron microscopes showed the gap in the 1950s | C | Palay 1956 review (cleft about 200 A) | none |
| 15 | Eccles changed his mind in 1951 | C | Nature Neurosci 2005 "War of the Soups and the Sparks"; PMC10600054 (experiment Aug 1951) | none |
| 16 | Electrical synapses exist | C | Eccles review; Furshpan and Potter 1959 (J Physiol 145:289) | none |
| 17 | Blink reflex about a tenth of a second; knee-jerk crosses one synapse | C | Standard physiology (blink about 100 ms; monosynaptic stretch reflex) | none |
| 18 | Sherrington's book of 1906 | C | Silliman lectures 1904, published 1906; Britannica | none |
| 19 | Sechenov 1863; Pavlov around 1900 | C | Clarac 2005; Encyclopedia.com Pavlov | none |
| 20 | Ruler fall times 0.10, 0.14, 0.17, 0.20, 0.25 s | C | Computed t = sqrt(2d/g): 0.101, 0.143, 0.175, 0.202, 0.247 s | none |
| 21 | Typical sight reaction about one-fifth of a second | C | BioNumbers 110800 (visual 180-200 ms) | none |
| 22 | False start under one-tenth of a second | C | World Athletics rule (0.100 s) | none |
| 23 | Sound and touch usually a little faster than sight | C | BioNumbers 110800 (sound 140-160, touch 155, vision 180-200 ms) | none |
| 24 | Fast bowling about 140 km/h, about 18 m, under half a second | C | Arithmetic (39 m/s, 0.46 s); Land and McLeod abstract ("little more than half a second") | none |
| 25 | Land and McLeod 2000 | C | Nat Neurosci 3:1340 (2000) | none |
| 26 | Abernethy's findings on experts | C | Muller, Abernethy, Farrow 2006; Human Kinetics excerpt | none |
| 27 | Scooter 36 km/h is 10 m/s; about one second to react | C | Arithmetic | none |
| 28 | Brain about 1.3 kg; 86 billion neurons; cerebellum about 69 billion | C | Azevedo et al. 2009 (J Comp Neurol); BioNumbers 106322 | none |
| 29 | 2 in 100 of body weight, about 20 in 100 of resting energy | C | Standard (not re-searched) | none |
| 30 | Broca 1861 | C | PubMed 19129706; LiveScience | none |
| 31 | Broca's patient "had understood speech" | UNV | Sources confirm one syllable and left frontal damage; comprehension not documented in results | Now "seemed to understand speech"; in playtest.verify |
| 32 | Sperry and Gazzaniga, Nobel 1981 | C | nobelprize.org Sperry 1981 (Gazzaniga not named in results; text says "studies from the 1960s") | none |
| 33 | Utah study 2013, more than a thousand people | C | PLoS ONE 8(8):e71275 (1,011 people) | none |
| 34 | Maguire 2000 taxi drivers | C | PNAS 97:4398 (2000) | none |
| 35 | Marian Diamond's rats, 1960s | C | Berkeley news 2017; Sci Am (1964 paper) | none |
| 36 | Ramachandran born in Tamil Nadu; mirror work 1990s | C | Wikipedia (born Madras; mirror box 1990s, 1996 paper) | none |
| 37 | Sperm whale about 8 kg, elephant about 5 kg | C | Sci Am; Guinness (about 9 kg); Frontiers Neuroanat 2014 | none |
| 38 | Einstein's brain about 1,230 g | C | Phys.org; Wikipedia (1,230 g) | none |
| 39 | Honeybee about a million neurons | C | Menzel, Nat Rev Neurosci 2012 | none |
| 40 | Alice Lee's study about 1901 | C | Phil Trans 196 (1901); Smithsonian; MacTutor | none |
| 41 | Gina Rippon 2019: differences far smaller than between any two people | COR | Penguin/Psychologist review support small, overlapping differences and plasticity, not that exact claim | Now "the average differences ... are small and overlap a great deal, and that lives shape brains." |
| 42 | Octopus about 500 million neurons, two-thirds in the arms | C | Sci Am; Science Friday (one source says three-fifths; text says "about") | none |
| 43 | Box jellyfish learning study 2023 (Denmark, Germany) | C | Bielecki et al., Curr Biol 2023 (Copenhagen, Kiel) | none |
| 44 | J. C. Bose's plant recordings, Kolkata, early 1900s | C | Wikipedia Bose; Plant Response (1906) | none |
| 45 | Venus flytrap needs two touches within about half a minute | C | Hedrich, Wurzburg 2020 (20-30 s) | none |
| 46 | Toyota and Gilroy 2018 signal at about one millimetre a second | UNV | Science 361:1112 confirmed; speed not found (found: distant leaves within about 2 min) | Speed removed; now "The signal reached distant leaves within about two minutes." |
| 47 | Gagliano 2014 | C | Oecologia 175:63 (retained for about a month) | none |
| 48 | Nakagaki 2000 | C | Nature 407:470 | none |
| 49 | Taiz and co-authors 2019 | C | Trends Plant Sci 24:677 | none |
| 50 | Egyptian embalmers kept the heart, discarded the brain | COR | Sci Am / Nat Geo: brain usually removed via nose and discarded; 2013 study: about a fifth of brains left in, many hearts not left in place | Now "usually pulled the brain out through the nose and threw it away. They treated the heart with care." |
| 51 | Aristotle on heart and brain | C | Aristotle, Parts of Animals II (heart origin of sensation; brain tempers heat) | none |
| 52 | Charaka Samhita: heart seat of consciousness | C | Dasgupta, History of Indian Philosophy (wisdomlib) | none |
| 53 | Bhela Samhita places the mind in the head | UNV | Secondary sources only (reported at Chikitsa 8/12; later, uncertain text) | Text stays hedged ("some Indian medical writers such as"); in playtest.verify |
| 54 | Hippocratic view | C | Standard history (not re-searched separately) | none |
| 55 | Galen's pig, about 1,800 years ago | C | World J Surg 2009 (Kaplan); second century | none |
| 56 | Egyptian papyrus copy of about 1600 BCE | C | Edwin Smith papyrus (1600-1700 BCE) | none |
| 57 | Gershon 1998 and hundreds of millions of gut neurons | COR | Stanford Medicine (hundreds of millions); Gershon in Sci Am (about 100 million) | Now "at least a hundred million neurons, by some counts hundreds of millions" |
| 58 | Chalmers 1995 | C | J Consciousness Studies 2(3):200-219 | none |
| 59 | Tononi and Koch; 2023 letter by more than a hundred researchers | C | Sci Am; Nature 2023 (124 signatories, Sept 2023) | none |
| 60 | Anil Seth's view | C | Being You; CBC Spark (controlled hallucination) | none |
| 61 | Hans Berger 1924 | COR | EBSCO/Rossini 2024: first recording 6 Jul 1924; sources differ whether scalp or skin over a skull defect | "taped metal discs to a person's scalp" became "put metal discs on a person's head" |
| 62 | Cochlear implants | C | Standard (not re-searched) | none |
| 63 | Brain-read pointer control since 2004 | C | MIT Technology Review (implanted June 2004); Hochberg, Nature 2006 | none |
| 64 | Chile's constitutional change of 2021 | C | Law 21.383, Oct 2021 | none |
| 65 | Rafael Yuste | C | Columbia news; Nature Index (Neurorights Foundation) | none |
| 66 | Nerve regrowth about one millimetre a day | C | Tinel's sign reviews (PMC10210720); Medscape | none |
| 67 | Neurons dated by bomb-test traces | C | Frisen group; PBS NOVA bomb pulse | none |
| 68 | Wilson and McNaughton 1994 | C | Science 265:676 (1994) | none |
| 69 | Libet 1983, about half a second | C | Brain 106:623 (1983); text says "about half a second" | none |
| 70 | Schurger 2012 | C | PNAS 2012 (leaky stochastic accumulator) | none |
| 71 | Eriksson and Gage 1998; Boldrini 2018; Sorrells 2018 | C | Nat Med 1998; Cell Stem Cell 2018; Nature 2018 (PMC6035081) | none |
| 72 | 2014 statement by about 70 scientists; 2016 fine | C | CBC / Alzforum (over 70); FTC Jan 2016 ($2 million, Lumosity) | none |
| 73 | Swammerdam's frog muscle test in the 1660s | C | Encyclopedia.com; Wikipedia Balloonist theory | none |
| 74 | Johannes Muller's view that nerve speed could not be measured | C | UGA Helmholtz entry | none |
| 75 | Kena Upanishad opening; Katha chariot; Zhuangzi's Cook Ding | C | sacred-texts/wisdomlib; Katha 1.3.3-11; Zhuangzi ch. 3 (paraphrases) | none |
| 76 | Galen's pig date, Ramachandran, Alice Lee, box jellyfish, Utah (repeat list) | C | See rows 55, 36, 40, 43, 33 | none |

Notes: unit text was only changed where a row says so. Two pre-existing checker notes remain (maths.explain reading grade in unit 2; a PHILOSOPHY.md consciousness note in unit 3); neither comes from these edits. md files regenerated with `app/build/unit_to_md.py` for all three units.
