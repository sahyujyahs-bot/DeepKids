# Chemistry on computers: molecules made of numbers, what learning programs can and cannot predict, and the atoms every computer is made of
`sci.chemistry.computers-and-chemistry.L5`

**Summary.** A chain of ten beads can be folded on squared paper in 2,034 different ways, and a real protein chain has hundreds of beads. So how does a protein find their one shape in under a second, and can a computer find that shape too? In this lesson you fold a paper chain and hunt for its best shape without trying every one. You learn how a molecule is stored as numbers and why such sums are slow. You learn how a program called AlphaFold learned from fifty years of other people's measurements. Then you weigh the claims for programs that design medicines and materials. You meet molecules that copy themselves and follow a computer's own atoms from the mine to the recycler.

**Intro.** *Take a shoelace and drop it on the table ten times. Does it ever land in the same shape twice?* A shoelace lands differently every time. A protein is also a long chain, far thinner than any lace. Yet each kind of protein folds into the same exact shape, every time, in less than a second. That shape decides what job the protein does in a living cell. For fifty years, working out that shape from the chain was one of the great unsolved problems of science.

## Learning outcomes
0. I can explain how a computer stores a molecule as a list of numbers, and why that list is a model and not the molecule.
1. I can say why simulating a molecule takes so many steps, and why sums that include electrons grow so quickly.
2. I can fold a paper chain to find a good shape, and explain why I cannot be sure it is the best without checking every fold.
3. I can say what AlphaFold learned from, what it predicts well, and two things it cannot do.
4. I can weigh a claim that a program has 'designed' a medicine or a material by asking what was tested on the real thing.
5. I can describe one molecule that copies itself and say why scientists do not call such a molecule alive.
6. I can explain why a chip and a battery are products of chemistry, and where their atoms go when a device is thrown away.
7. I can state the safety rules for old devices and batteries.

## Terms
- **Time**: What clocks measure. Science has no agreed definition of what time is. *e.g.* A simulation moves forward in steps of time.
- **Computational chemistry**: The use of calculation, done by computer, to predict how atoms and molecules behave. *e.g.* Chemists calculate which medicine candidates are worth making before they touch a flask.
- **Model**: A simplified copy of something, used to study it. A model leaves things out. *e.g.* A map is a model of a town.
- **Bit**: The smallest piece of stored information, a 0 or a 1. *e.g.* A phone photo is stored as a very long list of bits.
- **Simulation**: A calculation that imitates how something changes with time. *e.g.* A weather forecast is a simulation of the air.
- **Molecular dynamics**: A way of simulating matter that works out the push and pull on each atom, moves it a tiny step, and repeats. *e.g.* Aneesur Rahman simulated 864 argon atoms in 1964.
- **Time step**: The small jump in time between one calculation of the atoms' positions and the next. *e.g.* A molecular simulation uses a time step of about one femtosecond.
- **Femtosecond**: A millionth of a billionth of a second. *e.g.* A bond stretches and shrinks once in about a hundred femtoseconds.
- **Electron**: A tiny particle with a negative charge that moves around the nucleus of an atom. *e.g.* In H2 → 2 H, the two electrons that held the atoms together are shared out again.
- **Quantum chemistry**: The calculation of where the electrons of a molecule are likely to be, using the rules of quantum physics. *e.g.* It can predict the energy of a small molecule such as H2 to match experiment.
- **Protein**: A long chain of amino acids folded into a shape that does a job in a living cell. *e.g.* Haemoglobin is a protein that carries oxygen in blood.
- **Amino acid**: A small molecule that living cells join into proteins. There are twenty kinds. *e.g.* Two amino acids join and give off water: amino acid + amino acid → two-unit chain + H2O.
- **Fold**: To bend a chain into a compact shape. *e.g.* A protein chain folds into one exact shape.
- **Ramachandran plot**: A chart that shows which twist angles at each link of a protein chain are possible. *e.g.* Every proposed protein shape is checked against it.
- **Protein folding problem**: The task of working out a protein's three-dimensional shape from the order of its amino acids. *e.g.* It was one of the great unsolved problems for fifty years.
- **Blind test**: A test in which the answers are hidden from the people being tested until they have given theirs. *e.g.* The CASP contest gives predictors chains whose shapes are not yet published.
- **Citizen science**: Research in which people who are not professional scientists take a real part. *e.g.* Foldit players helped to work out a virus protein.
- **Protein Data Bank**: A free store of measured shapes of proteins and other large molecules, begun in 1971. *e.g.* It holds more than two lakh shapes.
- **Learning program (AI)**: A program whose rules are not written by a person but adjusted until its answers match many examples. *e.g.* AlphaFold learned from measured protein shapes.
- **Training data**: The examples from which a learning program adjusts itself. *e.g.* AlphaFold's training data was about 1,70,000 measured shapes.
- **Prediction**: A best estimate of something that has not yet been measured. *e.g.* A predicted protein shape is a best guess, not a measurement.
- **Confidence score**: A number that says how sure a program is about a part of its answer. *e.g.* Careful users treat low-confidence parts as unknown.
- **Candidate medicine**: A molecule that may work as a medicine and has not yet been tested in people. *e.g.* Halicin was a candidate that killed resistant bacteria in dishes and in mice.
- **Trial**: A careful test of a medicine in people, step by step. *e.g.* About nine in ten candidate medicines fail in trials.
- **Crystal**: A solid whose atoms are arranged in a regular repeating pattern. *e.g.* Salt and sugar are crystals.
- **Stable**: Not falling apart or changing into something else. *e.g.* A stable material can be stored for years.
- **Enzyme**: A protein that speeds up a chemical reaction in living cells. *e.g.* The enzyme in saliva begins to turn starch in a chapati into sugar as you chew.
- **Directed evolution**: A method that improves a protein by making many changed copies, testing them, keeping the best, and repeating. *e.g.* Frances Arnold used it to make enzymes hundreds of times better.
- **Chip**: A thin slice of very pure silicon carrying billions of tiny switches. *e.g.* A phone has several chips.
- **Silicon**: A hard grey element that is found in sand and used in chips. *e.g.* Heating sand with carbon frees it: SiO2 + 2 C → Si + 2 CO.
- **Qubit**: The unit of a quantum computer, which follows quantum rules and can hold a blend of 0 and 1. *e.g.* Qubits are made from special materials kept very cold.
- **Quantum computer**: A computer made of parts that follow quantum rules, built to do some sums ordinary computers cannot. *e.g.* So far it has done only small chemistry sums.
- **Self-replicating molecule**: A molecule that helps to assemble a new copy of herself from smaller pieces. *e.g.* In 1986 a strand of six DNA letters copied herself: T + A + B → T + T.
- **RNA**: A chain molecule, like DNA, that carries instructions and can speed up some reactions. *e.g.* A pair of RNA molecules was made that copy each other.
- **DNA storage**: Keeping information in the order of the letters of DNA. *e.g.* A whole book was written into DNA and read back in 2012.
- **E-waste**: Discarded electrical and electronic equipment. *e.g.* An old phone is e-waste.
- **Circuit board**: A flat board that carries the chips and the metal paths of a device. *e.g.* A tonne of old circuit boards holds many times more gold than a tonne of gold ore.
- **Button cell**: A small flat round battery. *e.g.* A watch uses a button cell, which is dangerous if swallowed.
- **Right to repair**: The idea that people should be able to mend their own devices. *e.g.* Repairing keeps the atoms in use for longer.
- **Mass**: How much matter something holds. What matter finally is remains an open question in science. *e.g.* A phone has a mass of about two hundred grams.
- **Mind**: What thinks and feels. Science has no agreed definition of mind, for machines or for living beings. *e.g.* Nobody can say if anything is experienced inside a learning program.
- **Energy**: The thing that physicists calculate and find stays the same when things change. Science has no final definition of what energy is. *e.g.* Every sum on a computer uses energy.

## Explanations
### Calculating instead of mixing · *defined*
**Definition:** Computational chemistry is the use of calculation, done by computer, to predict how atoms and molecules behave.

Computational chemistry means predicting how atoms and molecules behave by doing sums on a computer. A chemist who wants to know what two substances will do can mix them and watch. Is there another way? Atoms follow rules. If the rules are known, the result could in principle be worked out with numbers before any flask is touched. Take the making of water, 2 H2 + O2 → 2 H2O. A chemist burns hydrogen in oxygen and sees water form. A computer would try to predict the same thing from the rules for the electrons in each atom. In 1929 the physicist Paul Dirac wrote that the laws needed for the whole of chemistry were already known. The trouble, he added, was that the equations were far too hard to solve. For one hydrogen atom they can be solved exactly with pencil and paper. For a molecule of water they already cannot. So the history of chemistry on computers is the history of clever shortcuts, and of checking each shortcut against a real experiment.
- e.g. A new medicine may be chosen from lakhs of candidate molecules. Calculating first can tell chemists which few hundred are worth making.
- e.g. Some things cannot be mixed in a laboratory at all, such as the chemistry in the centre of a planet. There, calculation is the main tool.
- e.g. A weather forecast is the same kind of thing: known rules, enormous sums, and a daily check against what really happens.
- **Paul Dirac, 1929:** In principle chemistry is applied physics. The rules are complete, and what remains is the labour of calculation.
- **Many working chemists:** In practice the shortcuts needed to finish the sums bring in errors that nobody can size in advance. A calculation is a suggestion until a real experiment agrees with it.
### A molecule as a list of numbers · *defined*
**Definition:** A molecular model in a computer is a list that gives each atom's kind and its position. A bit is the smallest piece of stored information: a 0 or a 1.

A bit is the smallest piece of stored information: a 0 or a 1. A computer holds no atoms of the thing it calculates about. It holds numbers, stored as bits. To put a water molecule into a computer, you write down what each of its three atoms is and where it sits. A position needs three numbers: how far along, how far across and how far up. So water, H2O, is nine numbers and three labels. A protein of 5,000 atoms is 15,000 numbers. The program then applies rules to the numbers and produces new numbers. Everything depends on whether the rules are good copies of what real atoms do. The list is a model, in the way a map is a model of a town. It can be very useful and still leave things out.
- e.g. The picture of a molecule on a screen, with coloured balls and sticks, is drawn from the list. Real atoms have no colour and no sticks.
- e.g. Scientists across the world share such lists freely. The Protein Data Bank, begun in 1971, holds the measured positions of the atoms in more than two lakh proteins and other large molecules.
- e.g. A photo on a phone is also a list of numbers. Deleting it does not remove a single atom from the phone.
### Balls and springs, tiny steps · *defined*
**Definition:** Molecular dynamics is a way of simulating matter in which the computer works out the push and pull on every atom, moves each atom a tiny distance, and repeats.

Molecular dynamics is a way of simulating matter in which the computer works out the push and pull on every atom, moves each atom a tiny distance, and repeats. The simplest useful shortcut treats each atom as a small ball and each bond as a spring. Balls that are not bonded attract each other weakly from a distance and repel when they come too close. The computer adds up the pushes and pulls on every ball. It moves each ball a tiny step in the direction of the total push. Then it does the whole sum again. Run this millions of times and the balls behave much like a real liquid. In 1964 Aneesur Rahman, a physicist born in Hyderabad, simulated 864 atoms of liquid argon in this way. His results matched measurements of real argon. In 1971 he and Frank Stillinger simulated liquid water. Rahman is sometimes called the father of molecular dynamics.
- e.g. The first such simulation, by Berni Alder and Thomas Wainwright in 1957, used hard balls that only bounced.
- e.g. Charusita Chakravarty of the Indian Institute of Technology Delhi used simulations to study why water behaves so unlike other liquids. The lesson on the properties of water has those oddities.
- e.g. India's first supercomputer, PARAM, was built in Pune in 1991 after the country was refused permission to buy one from abroad.
### Why simulation is slow · *defined*
**Definition:** A time step is the small jump in time between one calculation of the atoms' positions and the next. In molecular simulations it is about one femtosecond, a millionth of a billionth of a second.

A time step is the small jump in time between one calculation of the atoms' positions and the next. Atoms jiggle extremely fast. A bond between two atoms stretches and shrinks about ten million million times a second. To follow that motion without the sums going wrong, each step must be far shorter than one jiggle. So the step is about one femtosecond, a millionth of a billionth of a second. To simulate even one millionth of a second, the computer must do a thousand million steps, each with sums for every atom. That is 1 millionth of a second ÷ 1 femtosecond = a thousand million steps. In 1977 Andrew McCammon, Bruce Gelin and Martin Karplus ran the first simulation of a protein. It covered about nine millionths of a millionth of a second. Many proteins take a thousandth of a second or longer to fold. That gap is why folding could not simply be watched on a computer.
- e.g. In 2000 Vijay Pande's group at Stanford University began Folding@home. Volunteers let their home computers run pieces of a simulation while idle, and lakhs of people joined.
- e.g. A specially built machine called Anton first reached a thousandth of a second for a small protein in about 2010.
- e.g. Martin Karplus, Michael Levitt and Arieh Warshel shared the Nobel Prize in Chemistry in 2013 for methods that mix quick ball-and-spring sums with slower, finer ones.
### Electrons and quantum sums · *defined*
**Definition:** Quantum chemistry calculates where the electrons of a molecule are likely to be, using the rules of quantum physics. The work needed rises steeply as the molecule gets bigger.

Quantum chemistry calculates where the electrons of a molecule are likely to be, using the rules of quantum physics. The work needed rises steeply as the molecule gets bigger. Balls and springs cannot show a bond breaking or forming, because bonds are made of electrons, and springs do not snap and rejoin. Take H2 → 2 H, a hydrogen molecule splitting into two atoms. A spring would only stretch. For reactions, the electrons must be calculated. Electrons obey quantum rules. Each one is spread out as a cloud of chances, and every electron affects every other. A widely used method was built on ideas that Walter Kohn published in 1964 and 1965. It asks only how the total cloud is spread. With it, doubling the size of the molecule makes the work about eight times as great, which is 2 × 2 × 2 = 8. The most exact everyday method is far worse: doubling the molecule makes the work over a hundred times as great, which is 2 × 2 × 2 × 2 × 2 × 2 × 2 = 128. Kohn and John Pople shared the Nobel Prize in 1998.
- e.g. For a molecule of a few atoms, quantum sums can match experiment to many decimal places.
- e.g. For a protein of thousands of atoms, the most exact methods are out of reach of any computer that exists.
- e.g. The lesson on the inside of the atom gives the quantum picture of electrons in shells.
- **Users of the quick method based on Kohn's work:** It is accurate enough for most questions and can handle hundreds of atoms. Most computed chemistry in the world is done this way.
- **Critics among theoretical chemists:** The quick method contains a part that nobody knows exactly, so users choose among hundreds of recipes for it. For some molecules the recipes disagree, and it is not always possible to know beforehand which to trust.
### Ramachandran's map of allowed twists · *defined*
**Definition:** The Ramachandran plot is a chart of which pairs of twist angles are possible at each link of a protein chain. Other pairs would make atoms bump into each other.

The Ramachandran plot is a chart of which pairs of twist angles are possible at each link of a protein chain. Other pairs would make atoms bump into each other. Long before fast computers, a team in Madras showed what calculation could do for the chemistry of living things. A protein chain can twist at each link. In 1963 G. N. Ramachandran, with C. Ramakrishnan and V. Sasisekharan, asked which twists are possible at all. They treated atoms as hard balls of known size and worked out, for every pair of twist angles, whether any two balls would overlap. Most pairs were forbidden. Only a few regions of the chart were allowed. When protein shapes were later measured, their twists fell inside those regions. Other lessons tell more of Ramachandran's work. Every protein shape proposed today, by a person or a program, is still checked against his chart.
- e.g. A link whose twist falls in a forbidden region is a warning that the proposed shape has a mistake.
- e.g. The team did much of the arithmetic by hand and on an early computer at the University of Madras.
- e.g. Ramachandran was born in Ernakulam in Kerala. He never received a Nobel Prize, which many scientists consider an oversight.
### The protein folding problem · *defined*
**Definition:** The protein folding problem is the task of working out the three-dimensional shape of a protein from the order of the amino acids in the chain.

The protein folding problem is the task of working out the three-dimensional shape of a protein from the order of the amino acids in the chain. A protein is a chain of small units called amino acids, of twenty kinds, joined end to end: amino acid + amino acid → two-unit chain + H2O. Each join gives off one water molecule. In the 1960s Christian Anfinsen showed that a protein unfolded in a test tube will fold back into the same shape by herself. So the order of the chain holds the instructions. The lesson on molecules gives Cyrus Levinthal's sum, which shows that a chain cannot be trying every possible shape. In the Folding Chain Test you meet the same wall with only ten beads. For decades many groups claimed to have programs that could predict shapes. In 1994 John Moult and Krzysztof Fidelis began a contest, called CASP, to test such claims fairly. Predictors are given chains whose shapes have just been measured and not yet published. Nobody can peek at the answer.
- e.g. A score of 100 in the contest would be a perfect match to the measured shape. On the hardest chains the best scores rose only from about 20 in 1994 to about 40 by 2016.
- e.g. The measured shapes come from experimenters who spend months or years on a single protein, using X-rays, magnets or electron microscopes.
- e.g. A blind test of this kind is how the lesson on questioning evidence says any strong claim should be checked.
### Players beat the programs · *defined*
**Definition:** Citizen science is research in which people who are not professional scientists take a real part in the work.

Citizen science is research in which people who are not professional scientists take a real part in the work. Before learning programs took the lead, people did something surprising. In 2008 a team at the University of Washington, including David Baker, Zoran Popović and Seth Cooper, released a free game called Foldit. Players pull and twist a protein chain on screen and score points for shapes that real chemistry would favour. Most players had never studied biochemistry. In 2011 Foldit players worked out the shape of a protein from a virus that infects monkeys, in about three weeks. Scientists had tried for years and failed. The players' shape was good enough for the experimenters to finish the job. The paper listed the player groups among its authors. People turned out to be very good at seeing where a tangled shape could be improved.
- e.g. In the Folding Chain Test you use the same skill: you look at a fold and see which bend to change.
- e.g. Later versions of the game let players design brand-new proteins, and some of those were made in the laboratory and found to fold as designed.
- e.g. Bird counts by volunteers, in India and elsewhere, are another form of citizen science.
### AlphaFold and who to thank · *defined*
**Definition:** AlphaFold is a learning program, made by the company DeepMind, that predicts the shape of a protein from the order of the chain. The program learned from the measured shapes stored in the Protein Data Bank.

AlphaFold is a learning program, made by the company DeepMind, that predicts the shape of a protein from the order of her chain. In the contest of 2020, one entry scored about 92 out of 100 across the test proteins, close to the accuracy of experiments. It was AlphaFold 2. Other lessons mention this result. Here is how it was done, and by whom. The program was not given the rules of chemistry. It was shown about 1,70,000 chains with their measured shapes, taken from the Protein Data Bank, and adjusted itself until it could reproduce them. It was also shown how each chain differs among related living beings. In 2024 the Nobel Prize in Chemistry went half to David Baker, for designing new proteins by computer, and half to Demis Hassabis and John Jumper of DeepMind. The paper describing AlphaFold 2 has more than thirty authors.
- e.g. By 2022 the team had released predicted shapes for about 20 crore proteins, free for anyone to use.
- e.g. Each of the 1,70,000 measured shapes was the work of experimenters, and their journals had required them to share the results openly. Helen Berman was one of those who started the data bank that kept them.
- e.g. Without John Moult's contest, there would have been no agreed way to show that the program worked.
- **The Nobel committee for chemistry, 2024:** A fifty-year-old problem was cracked by a new kind of method. The leaders who conceived and directed that work deserve the prize.
- **Many structural biologists:** The program is a distillation of half a century of painstaking measurements by thousands of people, given away freely. A prize can name three people at most, and the achievement belongs to a far larger community.
- **Scientists concerned about companies in research:** Only a few very rich companies can afford the computers and staff that such programs need. If the key tools of science are owned by companies, they decide what is shared and when.
### What AlphaFold cannot do · *debated*
**Definition:** A prediction of a protein's shape is a best estimate of one arrangement of the chain. It is not a measurement, and it does not show how the chain reaches that shape.

A prediction of a protein's shape is a best estimate of one arrangement of the chain. It is not a measurement, and it does not show how the chain reaches that shape. News reports said the folding problem was solved. Scientists are more careful. The program predicts the final shape and says nothing about the path by which a real chain folds. So the question Levinthal raised is still open. Many proteins have no single shape. Some have floppy parts, and some switch between two shapes as they work. The program draws one answer anyway. It is weaker at saying how a single changed amino acid alters a protein, which is what doctors often need. And it is weaker for kinds of proteins that are scarce in its training data. In 2024 the company announced AlphaFold 3 without at first releasing the program. Many scientists protested in an open letter. It was released to researchers some months later.
- e.g. The program attaches a confidence score to each part of a predicted shape. Careful users treat low-confidence parts as unknown.
- e.g. Roughly a third of the proteins in human cells are thought to have long floppy regions with no fixed shape.
- e.g. A predicted shape has often helped experimenters finish a measurement in days that would have taken months.
- **John Moult, founder of the contest:** In 2020 he said that, for single protein chains, the problem of predicting the shape was in some sense solved.
- **Biophysicists who study how proteins move:** Knowing the final shape was only one part. How a chain folds, how a chain misfolds in disease, and how a protein changes shape while working are all still unsolved.
- **Experimental structural biologists:** A prediction is a hypothesis. Important shapes still have to be measured, and the program's skill will stall if people stop making new measurements for it to learn from.
### What a learning program is · *idea*
**Definition:** A learning program, often called artificial intelligence or AI, is a program whose rules are not written by a person. It adjusts millions of internal numbers until its outputs match a large set of examples.

A learning program, often called artificial intelligence or AI, is a program whose rules are not written by a person. It adjusts millions of internal numbers until its outputs match a large set of examples. The lesson on brains and computers lets you act out such a program with saucers of beans. The point to carry here is this. A learning program holds no rules of chemistry except the patterns it has drawn from its examples. Where its examples are many and good, it can be astonishingly accurate. Where they are few, it may be wrong, and it will usually give its wrong answer with the same smoothness as a right one. It cannot run an experiment. So in chemistry it is a maker of suggestions. Nobody can say if anything is experienced inside such a program. Science has no agreed definition of mind, for machines or for living beings.
- e.g. A program trained on medicines for humans may fail on molecules unlike any it has seen, without warning.
- e.g. A program trained on published results learns from successes. Failed experiments are seldom published, so it never sees them.
- e.g. The word 'intelligence' in the name describes what the program does and settles nothing about what it is.
- **Many computer scientists:** These programs fit patterns in numbers. Their skill is real and narrow, and talk of understanding is a figure of speech.
- **Geoffrey Hinton, a computer scientist and 2024 Nobel prize winner in physics:** He has argued that large language programs do understand the words they use, in a way close to how people do, because to predict the next word well they must build up features of what the words mean. Many other computer scientists disagree.
- **Philosophers who hold that mind is present throughout nature:** On this view the question is not which things have a mind and which have none. It is how mind is organised in each kind of thing. A program on a chip would then be one more arrangement of matter to ask the question about.
### Medicines designed by computer · *debated*
**Definition:** Computer-aided drug design uses calculation or learning programs to choose or invent molecules that are likely to act on a chosen target in the body.

Computer-aided drug design uses calculation or learning programs to choose or invent molecules that are likely to act on a chosen target in the body. Most medicines are small molecules that fit onto a protein and change what that protein does: protein + medicine ⇌ protein–medicine complex. The two-way arrow means the medicine can attach to the protein and come off again. The lesson on chemistry in industry has a key-and-lock model of this. Computers have helped choose such molecules since the 1980s, and several HIV and flu medicines owe their design partly to calculation. Learning programs are the newer tool. In 2020 a team at the Massachusetts Institute of Technology, led by Regina Barzilay and James Collins, trained a program on a few thousand molecules. They let it rank many millions. It picked out one that killed bacteria resistant to other antibiotics, in dishes and in mice. They named it halicin. That is real. So is the rest of the road. A candidate must still pass years of trials in people, and about nine in ten fail there.
- e.g. By 2025 several medicines found with the help of learning programs were in trials in people. By late 2026, reports said that none had yet been approved.
- e.g. A program can judge if a molecule fits a protein. It is far less able to predict what else the molecule will do in a whole living body.
- e.g. The lesson on the medicine of tomorrow shows how a new treatment earns trust, trial by trial.
- **Founders of companies that use learning programs to find medicines:** The programs cut the early search from years to months and find molecules that no chemist would have thought of. Faster starts will mean more medicines.
- **Derek Lowe, a medicinal chemist who writes about drug discovery:** He has written that early discovery is a small part of the time and money, compared with trials in people. Most candidates fail there, often because the target is wrong or the medicine does harm, and no program yet predicts these well. Until those failures fall, he expects the speed-up to be modest.
### Designing materials · *debated*
**Definition:** Materials discovery is the search for new solid substances with useful properties, such as better battery materials. A predicted material is one that calculation says should be stable, and that nobody may yet have made.

Materials discovery is the search for new solid substances with useful properties, such as better battery materials. A predicted material is one that calculation says should be stable, and that nobody may yet have made. In November 2023 DeepMind announced that a learning program had predicted 22 lakh new crystal structures. The company said that about 3,80,000 of them should be stable enough to make. News reports spoke of centuries of discovery done at a stroke. A second paper described a robot laboratory that had made 41 new materials in 17 days. Then other chemists looked closely. Some of the 'new' materials were known ones with a few atoms swapped. Some contained elements too rare or too radioactive to be of use. And several of the robot's products, re-examined, appeared to be mixtures of known substances and not the new ones claimed. The authors answered some of these points. Nobody had lied. But 'predicted to be stable' had been reported as 'discovered'.
- e.g. The Materials Project, begun in 2011 by Kristin Persson and Gerbrand Ceder, is an open store of calculated properties for more than a lakh of materials. Battery researchers use it daily.
- e.g. A solid that is stable in a calculation at the coldest possible temperature may fall apart, or never form, at room temperature.
- e.g. To be useful, a new material must also be affordable to make in tonnes.
- **The DeepMind team and its supporters:** The predictions are a map of where to look. Even if a small share prove useful, that is thousands of leads that nobody had before.
- **Solid-state chemists such as Anthony Cheetham, Ram Seshadri, Robert Palgrave and Leslie Schoop:** A list of formulas is not a discovery. A material is discovered when someone makes it, proves what it is, and shows that it does something. By that test the announcements claimed too much.
### Directed evolution · *defined*
**Definition:** Directed evolution is a laboratory method that improves a protein by making many slightly changed copies, testing them all, keeping the best, and repeating.

Directed evolution is a laboratory method that improves a protein by making many slightly changed copies, testing them all, keeping the best, and repeating. Calculation is one way to get a better molecule. There is a second way that needs no prediction at all. In the 1990s the engineer Frances Arnold wanted enzymes, the proteins that speed up reactions, to work in conditions that living cells never meet. An enzyme turns a substance into a product while staying unchanged: substrate + enzyme → product + enzyme. The enzyme stands on both sides because she is not used up. She did not try to calculate what to change. She copied the gene for the enzyme with random small mistakes, made thousands of versions, and tested which worked best. She took the winner and repeated the cycle. After a few rounds the enzyme was hundreds of times better, in ways nobody had predicted. She shared the Nobel Prize in Chemistry in 2018. Today the two roads are joined. Programs propose new proteins, and laboratory evolution polishes them.
- e.g. Enzymes improved in this way are used to make medicines and washing powders with less waste.
- e.g. In 2003 David Baker's group designed by computer a small protein with a fold not known in any living being. They made the protein and measured that the chain folded as designed.
- e.g. Farmers used a slower form of the same method for thousands of years when they kept seed from their best plants.
- **Frances Arnold:** Nature's own method of trial and selection finds answers that our understanding is not yet good enough to design. It is wiser to use it than to wait until we can calculate everything.
- **Protein designers such as David Baker:** Evolution can only improve what already exists, by small steps. Calculation can jump to proteins that no living being has ever made.
### The computer is made by chemistry · *defined*
**Definition:** A computer chip is a thin slice of extremely pure silicon carrying billions of tiny switches, built up layer by layer through chemical steps.

A computer chip is a thin slice of extremely pure silicon carrying billions of tiny switches, built up layer by layer through chemical steps. Every sum in this lesson was done by a machine that chemists made. A chip begins as sand, which is silicon joined to oxygen. Heating sand with carbon separates the silicon: SiO2 + 2 C → Si + 2 CO. Sand and carbon give silicon and carbon monoxide. The silicon is separated and purified until fewer than one atom in a hundred crore is anything else. The switches are made by coating the slice with a light-sensitive plastic, shining a pattern onto it, washing parts away and etching the silicon beneath. In one etching step, hydrofluoric acid eats a layer of silicon dioxide: SiO2 + 4 HF → SiF4 + 2 H2O. This is done in sealed factories, because hydrofluoric acid is very dangerous. This is repeated dozens of times. The lesson on semiconductors tells how the switches work and how Lynn Conway changed the way chips are designed. The battery is chemistry too, as the lesson on cells and batteries shows. In a lithium battery, lithium leaves the carbon at one end as the battery is used: LiC6 → C6 + Li+ + e−. At the other end a lithium ion and an electron enter cobalt oxide: CoO2 + Li+ + e− → LiCoO2. A phone holds dozens of different elements, among them copper, gold, cobalt, lithium and tin.
- e.g. Making one chip uses very large amounts of ultra-pure water and many special gases and acids, all handled in sealed factories.
- e.g. Much of the world's cobalt for batteries comes from mines in the Democratic Republic of the Congo, and some of it is dug by hand in dangerous conditions.
- e.g. Computers use electricity for every sum. The world's data centres were estimated to use about one and a half per cent of all electricity in 2024.
### Quantum computers and their materials · *debated*
**Definition:** A quantum computer stores information in qubits, which follow quantum rules and can hold a blend of 0 and 1. Qubits are made from special materials kept in extreme conditions.

A quantum computer stores information in qubits, which follow quantum rules and can hold a blend of 0 and 1. Qubits are made from special materials kept in extreme conditions. Ordinary computers struggle with electrons because electrons follow quantum rules. In 1981 Richard Feynman suggested a way out: build the computer from parts that follow the same rules. Making such a quantum computer is a problem in materials. Some qubits are tiny loops of aluminium or niobium, cooled to about a hundredth of a degree above the coldest possible temperature. Others are single charged atoms held in place by electric fields, or flaws in a diamond. All are easily upset by the slightest heat or stray atom. So far, the chemistry done on quantum computers has been on very small molecules that an ordinary computer handles easily. A hoped-for target is nitrogenase, the natural catalyst in bacteria that makes fertiliser from air: N2 + 8 H+ + 8 e− → 2 NH3 + H2. Nitrogen and hydrogen ions plus electrons become ammonia and hydrogen gas. In quantum physics, 'measuring' means any interaction that records a result, such as a detector. It does not need a mind.
- e.g. The lessons on the strange quantum world and on superconductors explain the ideas behind qubits.
- e.g. A claim in 2018 to have made a new kind of sturdier qubit was withdrawn by its authors in 2021 after other physicists found problems in the data.
- e.g. India began a National Quantum Mission in 2023 to build such machines and train people to use them.
- **Companies and laboratories building quantum computers:** Once machines have enough steady qubits, they should calculate molecules that no ordinary computer ever could, such as the natural catalyst that makes fertiliser from air in bacteria.
- **Sceptical physicists and chemists:** Useful chemistry may need millions of nearly perfect qubits, and today's machines have hundreds of imperfect ones. Meanwhile ordinary methods keep improving. The promised advantage may be decades away, or narrower than advertised.
### Molecules that copy themselves · *defined*
**Definition:** A self-replicating molecule is one that helps to assemble a new copy of itself from smaller pieces. The molecule acts as a pattern on which the pieces line up.

A self-replicating molecule helps to assemble a new copy of herself from smaller pieces. She acts as a pattern on which the pieces line up. Copying is something we expect of living cells and of computers. Can a bare molecule do it? The lesson on DNA and RNA shows that DNA does not copy alone. A whole team of proteins does the work. In 1986 the chemist Günter von Kiedrowski made a short strand of six DNA letters that did without the team. Two half-length pieces lined up along the strand, joined, and became a second strand. Write the strand as T and the two half-length pieces as A and B: T + A + B → T + T. The strand lines up the two halves, they join, and now there are two strands. In 1990 Julius Rebek made a self-copying molecule that was unlike anything in living cells. In 2009 Tracey Lincoln and Gerald Joyce made a pair of RNA molecules, each of whom builds the other from pieces. Given a supply of pieces, the pair kept doubling without limit.
- e.g. In the 1960s Sol Spiegelman let a virus's RNA be copied in a test tube, round after round, rewarding the fastest copies. The RNA shed most of their length and became a short, fast copier that could no longer infect anything.
- e.g. The lesson on how life might have begun asks if molecules like these came before the first cells.
- e.g. A crystal growing in salty water also copies a pattern, layer on layer.
- **Gerald Joyce:** His self-copying RNA pair evolves when given the chance, and yet he does not call the molecules alive, because they cannot invent new functions. NASA's working definition of life, which he helped to word, asks for a self-sustaining chemical system able to evolve.
- **Scientists who see no sharp line:** Between a growing crystal, a self-copying strand, a virus and a bacterium there is a ladder of small steps. Science has no agreed definition of life, and the search for one may be the wrong question.
### Computing and storing with molecules · *idea*
**Definition:** Molecular computing uses the reactions of molecules, such as strands of DNA sticking to matching strands, to carry out a calculation or to store information.

Molecular computing uses the reactions of molecules, such as strands of DNA sticking to matching strands, to carry out a calculation or to store information. If computers can model molecules, can molecules be made to compute? In 1994 the computer scientist Leonard Adleman encoded seven cities, and the roads between them, as short strands of DNA. He mixed the strands in a test tube. Each strand sticks to its matching strand: 5′-ATGC-3′ + 3′-TACG-5′ → double strand. Strands for joined cities stuck end to end, and so the mixture built every possible route at once. He then fished out the one route that visited each city exactly once. It took a week, and a person could do it faster with a pencil. But it proved the principle. In 2012 George Church's group wrote a whole book into DNA and read it back. Researchers estimate that a few grams of DNA could in principle hold as much data as a very large data centre.
- e.g. DNA keeps information readable for thousands of years if kept cool and dry. Scientists have read DNA from mammoths.
- e.g. A living cell already computes with molecules. A bacterium weighs up several signals before switching a gene on.
- e.g. The lesson on polymers has a bead chain that carries a message.
- **Engineers working on DNA storage:** The world makes more data than it can keep. DNA needs no electricity to hold it and will never go out of date as a format, so it suits archives.
- **Sceptical computer engineers:** Magnetic tape is cheap and improving. Unless the cost of writing DNA falls by many thousands of times, molecular storage will stay a demonstration.
### E-waste and the people who recover it · *defined*
**Definition:** E-waste is discarded electrical and electronic equipment. It holds valuable metals and also harmful substances, so it needs skilled, protected handling.

E-waste is discarded electrical and electronic equipment. It holds valuable metals and also harmful substances, so it needs skilled, protected handling. When a phone stops working, its photos and messages can vanish at a touch. Its atoms cannot. The world threw away about 6 crore tonnes of electronic goods in 2022, and less than a quarter was recorded as properly collected and recycled. India is among the three countries that generate the most. A tonne of old circuit boards holds many times more gold than a tonne of gold ore. In India, most of the recovery is done by workers outside the formal factories, in places such as Seelampur in Delhi and Moradabad in Uttar Pradesh. They take devices apart by hand and sort the parts with great skill. Some recover metals with open flames and acid, with no protection, and the fumes harm them and their neighbours. Gold, for example, dissolves in a mixture of two acids: Au + HNO3 + 4 HCl → HAuCl4 + NO + 2 H2O. The gas that bubbles off is poisonous. The lesson on polymers tells of India's waste-pickers.
- e.g. India's rules of 2022 make the makers of electronic goods responsible for collecting and recycling a set share of what they sell.
- e.g. Every medal at the 2020 Tokyo Olympics was made from metal recovered from phones and small devices given by the public.
- e.g. Never open, burn, crush or puncture a battery or a device. A swollen battery is left alone and shown to a grown-up. If anyone swallows a button cell or a small magnet, go to a hospital at once and call 112.
- **Informal recyclers and the groups who work with them:** These workers recover far more of India's e-waste than the formal system does, and thousands of families live by it. The answer is to give them safe methods, protective gear and fair prices, and not to shut them out.
- **Formal recycling companies and regulators:** Burning boards and bathing them in acid poisons air, soil and water. Only licensed plants with proper controls should extract metals, with collectors supplying them.
- **Designers who support the right to repair:** The best e-waste is the device that was mended. Things should be built so that a battery or a screen can be replaced, and makers should supply the parts.

## Mostly agreed
- The first simulation of a material that agreed with measurements used fewer than a thousand atoms. *How we know:* Aneesur Rahman's 1964 simulation of 864 argon atoms reproduced the measured spacing and motion of atoms in real liquid argon. This showed that a small sample, treated with good rules, can stand for a whole liquid.
- Learning programs can predict the shape of a single, stable protein about as accurately as experiments measure that shape. *How we know:* In the blind contest of 2020, AlphaFold 2 scored about 92 out of 100 across test proteins whose shapes had been measured and kept secret. Independent groups have since checked thousands of its predictions against new measurements.
- Old electronics are a richer source of some metals than the ores those metals are mined from. *How we know:* Analyses of circuit boards find a few hundred grams of gold in a tonne, against a few grams in a tonne of typical gold ore. The United Nations' Global E-waste Monitor of 2024 valued the metals in one year's discarded electronics at tens of billions of dollars.

## How we found out
**Max Perutz, John Kendrew, Dorothy Hodgkin, G. N. Ramachandran, Helen Berman and the people who started the Protein Data Bank, John Moult, Krzysztof Fidelis, David Baker, John Jumper, Demis Hassabis, 1950s to 2020.** For most of the twentieth century, chemists held that the shape of a large molecule could be learned only by measuring it. Calculation was for small molecules. It was a sound belief. The sums for a protein were hopeless, and every attempt to predict a shape had failed. Measurement was slow. In the 1950s Max Perutz and John Kendrew took more than twenty years to find the first protein shapes by X-rays. Dorothy Hodgkin took about thirty-five years over insulin. In 1963 G. N. Ramachandran's group in Madras showed that calculation could at least rule shapes out. In 1971 the Protein Data Bank was founded so that measured shapes would be shared. Each one cost months of work. In 1994 John Moult and Krzysztof Fidelis began the blind contest that kept predictors honest. David Baker's group built better and better programs from the rules of chemistry, and in 2008 turned one into a game. The decisive step, in 2020, did not come from better rules. A learning program from DeepMind, led by John Jumper and Demis Hassabis, had found patterns in the 1,70,000 shared shapes. Fifty years of patient measuring had become the textbook from which a machine learned.  
*What people believed before:* People believed that the shape of a protein could only ever be found by measuring it. It was believable because the sums were far too large and every prediction method had failed for decades.

## Challenging perspectives
- **Artificial intelligence has solved biology and will soon replace laboratory experiments.** (Some technology company leaders and news headlines since 2020; *rejected*)  
  For: A learning program cracked protein shape prediction, a fifty-year-old problem. Newer programs propose medicines, materials and even plans for experiments.  
  Against: Every such program learned from experimental data and is only as good as that data. Predictions for whole cells and bodies remain poor. The materials and medicines claimed so far have needed laboratory work to confirm, and several did not hold up.
- **A large enough quantum computer will transform chemistry within a few years.** (Some companies that build quantum computers; *debated*)  
  For: Molecules obey quantum rules, so a quantum machine is the natural tool. Small demonstrations work, and the machines grow every year.  
  Against: The molecules simulated so far are ones a laptop can do. Error rates are still thousands of times too high for useful chemistry. Estimates of when that will change range from ten years to never.
- **A machine cannot originate anything. It can only do what we know how to order it to do.** (Ada Lovelace, in her notes on Charles Babbage's Analytical Engine, 1843; *debated*)  
  For: A learning program's every step follows from its design and its data. AlphaFold found nothing that was not hidden in other people's measurements.  
  Against: Alan Turing replied in 1950 that machines surprise their makers all the time, because nobody can foresee all the results of their own instructions. A program that designs a protein unlike any in nature has, on this view, made something new.

## Roots
You have hunted for the best fold of a paper chain and learned how a program came to predict real ones. Now we ask what it means to know something, and who is included when a machine is said to discover.

**Deep truth.** In the Folding Chain Test you probably found a good fold within a few tries. You could not know it was the best until it was checked against all 2,034 folds. AlphaFold also gives a best guess, learned from about 1,70,000 protein shapes that people measured and shared freely. Each guess becomes knowledge only when someone tests it on the real molecule. So a machine's answer rests on many people's past work and still needs someone's future work.  
*Habit it breaks:* We say 'the computer found it' or 'AI discovered it', as if a machine stood alone and knew things. That way of speaking hides the people before it and the test after it. The paper chain shows that a good answer and a checked answer are two different things.  
*Evidence:* Your best fold probably scored 2, 3 or 4 points, and only the full list of 2,034 folds could show that 4 is the highest possible. The learning program's skill came entirely from shapes that experimenters had measured.

- *who am i:* Almost everything you know, you were told or shown by someone, who learned it from someone else. Seeing how a program's skill is built from other people's work helps you notice the same about your own mind. You are a meeting place of what many others found out.
- *what is life:* A protein chain folds without help, and two RNA molecules copy each other, with nobody directing. Living things are made of molecules that organise themselves in ways our best machines can only predict. Science has no agreed definition of life, and these molecules sit near whatever line there is.
- *what is this world:* A computer that models atoms is itself made of atoms, dug from hills and returned to recyclers' hands. No calculation about the world happens outside the world. The world is studied by its own parts.

This lesson is about a tool, and tools invite a mistake. It is easy to think of the computer as a separate knower, outside chemistry, looking in. Each card took that picture apart a little. The model is only numbers. The numbers came from experiments. The program learned from a shared store built by thousands of people. The machine is silicon, copper and gold, and its sums are movements of electrons. Even the recycler who sorts its boards is part of the chain. Knowing turns out to be something a great many people and things do together, and no person or machine does it alone.

- **Nyaya Sutra of Gautama, the opening chapter, on the means of knowledge:** The Nyaya school lists four ways of knowing: perception, inference, comparison and the word of a reliable person. Each has its tests, and a claim that fails them is not yet knowledge. (A program's output is a kind of inference from past cases. Nyaya would ask for it to be confirmed by perception, which here means an experiment. Most of what a learner knows comes by the fourth way, the word of others, as the program's skill came from other people's measurements.)
- **The image of Indra's net, taught by Huayan Buddhist teachers of China who drew on the Avatamsaka Sutra:** A net stretches without end in every direction, with a jewel at each knot. Each jewel reflects every other jewel, so that the whole net can be seen in any one. (This is an image of how each thing depends on and holds all the others. The lesson found a small case of it: one predicted protein shape holds the work of the experimenters, the miners, the chip makers and the contest's judges.)
- **Ada Lovelace, notes on the Analytical Engine, 1843:** Lovelace wrote that the engine has no pretensions to originate anything, and can do whatever we know how to order it to perform. She also saw that such a machine could work on any symbols, such as music, and not only on numbers. (She set out, at the very start of computing, both the limit and the reach of machines. The lesson's learning programs test her first claim, because they do things their makers cannot fully explain.)
- Science (settled): The order of amino acids in a chain is enough to fix the shape of most proteins, as Christian Anfinsen's experiments showed.
- Science (debated): Large learning programs may form inner models of what they predict, in some sense that deserves to be called understanding.
- Other view, Alan Turing, in 'Computing Machinery and Intelligence', 1950, and many computer scientists since: Turing argued against Lovelace that there is no good reason to deny that a machine could think or originate. Whatever test we would accept for a person, he said, we should accept for a machine. On this view a learning program that finds what no human found has made a discovery of its own. Tracing its skill back to its teachers takes nothing away, just as it does not for a human student.
- Practice, Who is in this page? (3 min): Hold any book or printed page with your child. Sit quietly for one slow breath. Then, taking turns, name someone without whom this page could not be in your hands. For example: the writer, a teacher of the writer, the person who made the paper, a tree, the driver who carried the paper. Go on until neither of you can add anyone, or for two minutes. Then ask your child: did we reach the end of the list, or only run out of time?
- Ask: What is something you are sure of that you have never checked yourself? Whose word are you trusting?
- Ask: If a machine's answer needs people before it and people after it, where in that chain does the discovery happen?
- Ask: A model of a molecule is made of atoms too. Can anything study the world from outside the world?

## Deep and big questions
- *deep:* Your ten-bead chain has 2,034 folds, and you found a good one in a few tries. A real protein has more possible folds than there are atoms in the universe, and finds the right one in under a second. What does the protein have that a list of all the folds does not? (hint: Think about a ball rolling downhill. Does the ball need a list of every path?)
- *big:* A program learned from 1,70,000 shapes measured by thousands of people, and three people received the prize. Is there a fair way to give credit for a discovery built on shared work? (hint: Think about what a prize is for. Then ask who would stop sharing if only the last step were rewarded.)
- *deep:* A model of a water molecule is nine numbers. Real water is wet. Where is the wetness in the numbers? (hint: Ask if one molecule is wet at all, and at what point wetness appears.)
- *deep:* If a program gives a right answer and nobody, not even its makers, can say how it reached it, do we know the answer or only believe it? (hint: Compare it with trusting a calculator, a doctor and a rumour. What makes each one trustworthy or not?)
- *deep:* Two RNA molecules copy each other without end and even evolve. A seed lies still for years and does nothing. Which is more alive? (hint: List what you expect of a living being. See which of the two passes each test.)
- *deep:* Deleting a photo removes no atoms from the phone. So what exactly was the photo, and where did it go? (hint: Think about a kolam swept away. The powder is still on the ground.)
- *big:* The person who mined the cobalt and the person who recovers the gold are part of every calculation a computer does. Should they be counted among the makers of what the computer discovers? (hint: Trace everything a discovery needs. Decide where, if anywhere, you would stop the list.)
- *big:* A company announces a discovery made by its program and keeps the program secret. Is it science if others cannot check it? (hint: Think about what the blind contest for protein shapes was set up to prevent.)
- *big:* Predicting a medicine by computer is quick, and testing it on people is slow. Is the slowness a fault to be removed, or is it doing something important? (hint: Ask who is protected by each step that takes time.)

## Story: The Photos That Weighed Nothing
*A made-up story set near a market street in Bengaluru. Ilakkiya, Noorjahan, Lakshmamma and Prajwal are imagined. What is real: a phone's memory holds each bit as a small group of electrons trapped in a tiny cell, deleting a file removes no atoms, circuit boards carry copper tracks and a thin layer of gold on their contacts, older boards usually carry more gold than new ones, a swollen battery must never be pressed or opened, and a program that predicts protein shapes runs on chips of the same kind.*

Noorjahan's repair stall was one metre wide. It had a counter, a magnifying lamp, a hundred tiny drawers and a queue.

Ilakkiya, who was nine, came with her cousin Prajwal and his dead phone. Prajwal was at college. He studied proteins on a laptop, and he was worried.

'All my photos are in it,' he said. 'Two years. Can you save them?'

Noorjahan opened the back with a thin plastic blade. She did not touch the battery. It was flat and firm. 'Good,' she said. 'If it were swollen I would not go near it with a tool. That goes in the sand tin, and to the collection centre.' She pointed with the blade. 'Your photos are in this black square. If the square is alive, they are alive.'

Ilakkiya leaned close. 'They are in there? Like papers in a box?'

'Not like papers. Inside that square are more tiny cells than there are people in the world. Each cell is a trap. A few electrons sit in a trap, or they do not. Full trap, empty trap. One and zero. Your cousin's face is a very long row of full and empty.'

'How much do the photos weigh?' asked Ilakkiya.

Prajwal laughed. 'Nothing. They are information.'

'They weigh what a few electrons weigh,' said Noorjahan, 'which is as near to nothing as you will meet. But they are not nowhere. Take away the square, and there is no photo anywhere.'

A woman had come up behind them with a sack on her shoulder. Noorjahan greeted her as Lakshmamma and handed over a carton of dead boards without counting them.

Lakshmamma tipped the carton onto a cloth and began to sort, faster than Ilakkiya could follow. Three piles grew.

'How do you know which is which?' asked Ilakkiya.

'This green one with the yellow edge is from an old computer. Old ones are generous. More gold on the fingers.' She held up a newer board. 'This is from last year's phone. Stingy. And this,' a brown one, 'is only copper and bad temper.'

'Gold?' said Prajwal. 'In a phone?'

'A skin of it, on every contact, because gold does not rust,' said Noorjahan. 'And copper in the tracks, tin in the joints, and a dozen things I cannot pronounce. Your laptop too. The one that folds your proteins.'

Prajwal looked a little put out. 'My program predicts the shape of a protein from the chain. It is mathematics.'

'Where does the mathematics happen?' asked Lakshmamma, not looking up.

Nobody answered her.

'In a square like that one,' she said. 'I have carried a thousand of them. They are heavy enough when the sack is full.'

Ilakkiya turned this over. Prajwal's program was about atoms: the atoms in a protein. It ran on atoms: silicon, copper, gold. And when the laptop died, Lakshmamma would know its worth by looking, better than Prajwal could work it out.

'So when I delete a photo,' she said slowly, 'the electrons leave the traps. The traps are still there. The gold is still there.'

'Everything is still there,' said Noorjahan, 'except the order. A photo is an order of full and empty. You cannot pick up an order. But you cannot have one either, without something to put in order.'

She pressed a wire to the board, and the phone's screen woke.

Prajwal let out his breath. Two years of faces slid past under his thumb.

'People say the photos are in the cloud,' said Ilakkiya.

'The cloud is a shed full of these,' said Lakshmamma, lifting her sack, 'in somebody else's town. One day they will die too. And somebody like me will sort them.'

She went off down the lane. Ilakkiya watched the sack sway on her shoulder. She tried to think of one single thing a computer had ever worked out that had not happened, somewhere, in a small piece of the Earth. She could not think of one.

**For the parent:** A photo, a program and a predicted protein are each an order held in real atoms. The order can vanish at a touch, and the atoms remain for someone to mine, sort and recover. A calculation about the world is always done by a piece of the world.

- Ask: Noorjahan says you cannot pick up an order, and cannot have one without something to put in order. Can you think of another thing like that?
- Ask: Lakshmamma can tell a board's worth at a glance, and Prajwal can predict a protein's shape with a program. Are these two different kinds of knowing, or the same kind?
- Ask: When Prajwal said his program 'is mathematics', what was he leaving out?
- Ask: Where do you think the atoms of your family's oldest device are now?

## Games
### g1 · Beat the best: a folding race with 6 chain cards (30 min)
- **rules:** Shuffle the 6 chain cards face down. Play 3 rounds. Each round, turn over the top card and read the chain from the front only. Keep the back hidden until the folding is over.; Everyone lays out the same chain with their own counters and folds it for 4 minutes. They may change the fold as often as they like. When the timer ends, each player writes the fold and its score.; Turn over the card to read the best possible score. Each player scores 1 point for each point of their fold, plus 3 bonus points if they match the best possible score.; Players who tie in a round share the points. After 3 rounds the player with the most points wins. If the totals tie, turn over a fourth card as a tie-breaker, and a fifth if needed, until one player is ahead. If the cards run out, share the win.; The unused cards wait as tie-breakers. If you want a longer game, shuffle all 6 cards after 3 rounds and play 3 more. No card is drawn twice in one game, so a round always ends.; A player who scores less than the best may say what they would change, and the group tries it. This does not change the points.
- **Printable cards: 6 chain cards. The front gives the chain and the back gives the best possible score.:** Chain 1: DLLDLLDLLD (back: Best possible score 4. Number of folds that reach it: 1. The best fold in rows is . 5 6 . / 3 4 7 8 / 2 1 10 9.); Chain 2: DLDLLDDLDD (back: Best possible score 4. Number of folds that reach it: 3. One best fold in rows is . 7 8 / 5 6 9 / 4 3 10 / . 2 1.); Chain 3: LDDLDLLDLD (back: Best possible score 3. Number of folds that reach it: 9. One best fold in rows is 7 8 9 . . / 6 5 10 . . / . 4 3 2 1.); Chain 4: DDLDLLDLDD (back: Best possible score 4. Number of folds that reach it: 3. One best fold in rows is 6 7 8 . / 5 4 9 10 / . 3 2 1.); Chain 5: DLDLDLLDDL (back: Best possible score 2. Number of folds that reach it: 25. One best fold in rows is 6 7 10 . / 5 8 9 . / 4 3 2 1.); Chain 6: DDLLDLLDLD (back: Best possible score 4. Number of folds that reach it: 1. The best fold in rows is . 6 7 . / 4 5 8 9 / 3 2 1 10.)
- **Printable score sheet: Score sheet, to copy by hand: a row for each of 3 rounds and a column for each player:** Round 1. Chain, your score, best possible score, points.; Round 2. Chain, your score, best possible score, points.; Round 3. Chain, your score, best possible score, points.; Total points for each player.
- **g1s1 (6 min)**  
  *Parent does:* Cut out the six cards. Write the best score on the back. Give each player squared paper and counters. Read the scoring rule again.  
  *Parent says:* A point for every pair of dark counters that sit side by side and are not neighbours in the chain. Keep the backs hidden.  
  *Child mode:* Cut out the chain cards. Read the score rule.
  - Note: Counters are swallowing dangers for children under five. Keep them away from small children. If anyone swallows one, call 112 first. If you have not done the Folding Chain Test, do two tries together first.
- **g1s2 (18 min)**  
  *Parent does:* Play three rounds. Draw a chain, fold for 4 minutes, score, then read the back.  
  *Parent says:* Which dark counters should come together? How will you know when to stop?  
  *Child mode:* Fold the chain for 4 minutes. Score your fold. Then check the card.
  - Ask: How close did you get to the best score? (good: Within a point or two, and sometimes exactly.)
  - Ask: Could you have known the best score without the card? (good: Only by checking every fold.)
  - Note: Ties are likely with a short chain, so a tie-break card is kept ready. The best possible score is 4 for four of the chains, 3 for one and 2 for another, so a score of 2 or 3 can still match the best. This shows how a good guess and a checked best are different.
- **g1s3 (6 min)**  
  *Parent does:* Add up the points. Say who found the best fold fastest and how.  
  *Parent says:* What method did the fastest player use?  
  *Child mode:* Add your points. How did the best player find their fold?
  - Ask: What method found good folds fastest? (good: Moving dark counters together first and changing one bend at a time.)
  - Note: There is no single best method. The same idea is used when programs search for good shapes.

## Experiments
### e1 · The Folding Chain Test: can you find the best fold of a ten-counter chain without trying all 2,034? (45 min)
- **question:** A chain of ten counters can be folded on squared paper in 2,034 different ways. Can you find the best fold without trying all of them, and how will you know it is the best?
- **predict:** Before you start, guess. Will you reach the best score in a few tries, or only in many tries? Which counters should end up side by side? Say why you think so.
- **fair test:** Everyone folds the same chain, with the same counters in the same order, on the same squared paper. The score rule is the same for every try. Draw every try and its score so that nothing is lost. If two people fold the chain, compare their best scores.
- **safety:** Counters, buttons and beans are swallowing and choking dangers for children under five. Keep them away from small children. If anyone swallows one, call 112 first.
- **record:** Draw each fold and write its score. Circle your best. Finish: I thought... I saw... because...
- **results table:** Try | Picture of the fold (draw it) | Score | Best so far
- **e1s1 (6 min)**  
  *Parent does:* Number the ten counters 1 to 10 with the pen. Counters 1, 2, 5, 8 and 10 are dark. The others are light. Lay counter 1 on a square of the squared paper. Lay counter 2 on a square that shares a side with it. Go on to counter 10. Never put two counters on one square.  
  *Parent says:* This chain is a model of a protein. The dark counters stand for oily parts and the light counters for parts that like water. We fold the chain and score it.  
  *Child mode:* Number the counters. Lay them in a chain, each touching the one before at a side. Do not use a square twice.
  - Note: If you have no two colours of counters, cut ten paper discs and colour five dark with a pen. Keep the counters and beans away from children under five. A real protein is not flat and has twenty kinds of amino acid, so this is a small model of the idea, not of a real protein.
- **e1s2 (6 min)**  
  *Parent does:* Explain the score and do two tries together. Draw each fold and its score. A point goes to each pair of dark counters that touch sides and are not neighbours in the chain.  
  *Parent says:* We score a point when two dark counters touch sides, if they are not neighbours in the chain. Let us do two folds together and score them.  
  *Child mode:* Score a point for each pair of dark counters that touch sides but are not chain neighbours.
  - Ask: Why do we not count counters 1 and 2? (good: They are already next to each other in the chain, so touching is not a new contact.)
  - Note: Some children find the scoring rule fiddly at first, so do the first two tries together. Only count pairs of dark counters that share a side, not pairs that touch only at a corner.
- **e1s3 (3 min)**  
  *Parent does:* Ask for the prediction and the reason. Write both at the top of the results page.  
  *Parent says:* Can you find the best fold in a few tries, or will it take many? Why do you think so?  
  *Child mode:* Guess how many tries you will need. Write why.
  - Ask: How could you know that a fold is the best one? (good: Only by checking all the other folds, or by being given the answer.)
  - Note: Do not say who is right. The folds will answer.
- **e1s4 (18 min)**  
  *Parent does:* Fold the chain again and again, up to fifteen times. Draw each fold on squared paper and write its score. After each try, say what you will change. Circle your best.  
  *Parent says:* Which dark counters are far apart? How could you bring them together? Change one bend and see what happens to the score.  
  *Child mode:* Fold the chain and score it. Change one bend and score again. Draw every fold.
  - Ask: What helped you to find a better fold? (good: Moving dark counters next to each other.; Changing one bend at a time and seeing if the score went up.)
  - Ask: Are you sure your best fold is the best of all? (good: No. Only by checking every fold could I be sure.)
  - Note: Expect most children to reach a score of 2 or 3 by moving the dark counters together. A score of 4 needs careful thought or luck. Checked by a program, this chain has 2,034 different folds when turned and flipped copies are counted once. About 7 folds in 10 score 0, and only 11 folds in 2,034 score 3 or 4. The best score is 4 and exactly one fold reaches it. If you have a second person, compare the best scores and the way each found them.
- **e1s5 (12 min)**  
  *Parent does:* Show the one best fold. Counters in rows: top row 6, 7, then a row 4, 5, 8, 9, then a row 3, 2, 1, 10. The dark counters 2 and 5, 5 and 8, 8 and 1, and 1 and 10 touch. Compare with your best. Write the claim, the evidence and the reason. Then say what this test shows and what it does not.  
  *Parent says:* What do you think now, what did you see, and why? What can this model not tell us about real proteins?  
  *Child mode:* Compare your best fold with the best one. Write: I thought... I saw... because... Then write one thing this test does not show.
  - Ask: What does the model not show? (good: It is flat and has only two kinds of bead. Real proteins are three-dimensional and have twenty kinds of amino acid, and other molecules help them fold.; It shows the search problem and the idea that oily parts gather inside.)
  - Note: In the best fold the pairs that touch are 2 and 5, 5 and 8, 8 and 1, and 1 and 10. Two other chains are worth a second round. Write D for dark and L for light. DLLDLLDLLD has a best score of 4 with one best fold. DLDLLDDLDD has a best of 4 with three best folds. LDDLDLLDLD has a best of 3 with nine best folds. An eight-counter chain has 272 folds.

## Activities
### a1 · Water as a list of numbers: draw a molecule from a list (25 min)
- **record:** A list of three atoms with positions, a redrawn picture and a note of what is missing.
- **a1s1 (10 min)**  
  *Parent does:* Put the point of a V on the squared paper and mark it O. Draw two lines of 4 centimetres from it, at about 106 degrees apart, and mark each end H. Write the list. O is at 0 right and 0 up. One H is at 3.2 right and 2.4 up. The other H is at 3.2 left and 2.4 up.  
  *Parent says:* A computer knows only numbers. Here is a water molecule written as a list. Each atom has a label and where it sits.  
  *Child mode:* Draw the V and mark O and the two H atoms. Write each atom's label and position.
  - Note: The numbers are in centimetres on the paper, a scale much larger than a real molecule. A real water molecule has an angle of nearly 105 degrees. A real molecule in three dimensions has a third number for each atom, which here is 0. A water molecule is three labels and nine numbers.
- **a1s2 (10 min)**  
  *Parent does:* Give the list to a friend, who has not seen your drawing. They redraw the molecule from the list alone. Compare the two drawings with a ruler and protractor.  
  *Parent says:* Can a friend redraw the molecule from only the numbers? What is the angle between the two bonds in their drawing?  
  *Child mode:* Give your list to a friend. They draw from the list. Do the drawings match?
  - Ask: Does the redrawn molecule match yours? (good: It should match closely, because the list holds the kinds and positions of the atoms.)
  - Ask: What is missing from the list? (good: Colour, wetness and how the atoms move, because the list only has kinds and positions.)
  - Note: Real atoms have no colour and no sticks. The picture on a screen is drawn from the list. The list is a model, in the way a map is a model of a town.
- **a1s3 (5 min)**  
  *Parent does:* Talk about what the list does not tell you, and what rules a program would need to use it.  
  *Parent says:* If the computer wanted to know what this molecule would do, what else would it need?  
  *Child mode:* What else would a computer need to work out what water does?
  - Ask: What else would a program need? (good: The rules for how atoms push and pull on each other, so that it can move the numbers.)
  - Note: This is why simulations apply rules to the numbers to produce new numbers. The result is only as good as the rules the program uses.
### a2 · How many folds? Counting small chains and watching the count grow (25 min)
- **record:** A table of chain length and number of folds, and the rule you found for how it grows.
- **a2s1 (10 min)**  
  *Parent does:* Draw all the different folds of a chain of 3 counters on squared paper, then of 4 counters. Count turned and flipped copies once. Write the counts: 2 folds for 3 counters and 5 folds for 4 counters.  
  *Parent says:* How many different shapes can 3 counters make? What about 4? Remember that a shape turned round or flipped over is the same shape.  
  *Child mode:* Draw all the folds of 3 counters. Count them. Then draw all the folds of 4 counters.
  - Note: For 3 counters there are 2 folds, a straight line and a bend. For 4 counters there are 5. Counting is checked by a program. The counts for 5 to 10 counters are 13, 36, 98, 272, 740 and 2,034.
- **a2s2 (10 min)**  
  *Parent does:* Write the table of counts. For 3 to 10 counters they are 2, 5, 13, 36, 98, 272, 740 and 2,034. Divide each count by the one before. Write the answers to one decimal place.  
  *Parent says:* Each time we add one counter, the number of folds is about how many times bigger?  
  *Child mode:* Divide each count by the one before. What number do you get each time?
  - Ask: About how many times more folds does each extra counter bring? (good: About 2.7 times, which is almost 3.)
  - Ask: What would 20 counters give, roughly? (good: About 2,034 × 2.7 ten times over, which is some crores of folds.)
  - Note: The count grows by about 2.7 times for each added counter. For 20 counters it comes to roughly 4 crore folds. A real protein has hundreds of amino acids in three dimensions. Its list of folds is longer than the number of atoms in the universe.
- **a2s3 (5 min)**  
  *Parent does:* Talk about how a real protein finds its shape in less than a second.  
  *Parent says:* A protein cannot try all the folds, so how do you think it finds the right one?  
  *Child mode:* How might a real protein find its shape without trying every fold?
  - Ask: How might a real protein do it? (good: Nobody fully knows. The chain probably slides down a smooth path and not a random search.)
  - Note: This is the question Cyrus Levinthal raised, and it is still open. A learning program predicts the final shape and says nothing about the path.

## Projects
### p1 · A device passport: where do the atoms of our old devices go? A look-and-list from the outside (55 min, 3 days)
- **record:** A page for each of three devices. Write its name, age and whether it has a battery. Add the metals it holds and where it should go at the end.
- **schedule:** day 1: List the electronic devices at home and mark which have a battery. (15 min); day 2: Make a passport for three devices: what it holds and who made it. (25 min); day 3: Find the nearest collection point for e-waste and write what to do. (15 min)
- **p1s1 (15 min)**  
  *Parent does:* Walk through the home with a grown-up and list all devices with a battery or a plug. Mark the ones with a battery. Do not open, shake or squeeze any device.  
  *Parent says:* How many devices do we have? Which have a battery? We only look. We never open them.  
  *Child mode:* List the devices. Put a star by those with a battery.
  - Note: Do not open, burn, crush or puncture anything. Button cells and magnets are swallowing dangers, so keep them from children under five. If anyone swallows one, call 112 first.
- **p1s2 (25 min)**  
  *Parent does:* Choose three devices. For each, write its name and how old it is. Write what you can see from the outside, such as a screen, a plug or a name label. Write that most devices hold copper, gold, cobalt, lithium and tin among many elements. Write one line on who made it and who might mend it.  
  *Parent says:* What do you think this device is made of? Which parts are metal?  
  *Child mode:* Fill in a passport for three devices. Do not open any.
  - Ask: Why do old devices matter after they stop working? (good: Their atoms do not vanish. They hold metals that can be reused, and some parts can harm if burned or buried.)
  - Note: A tonne of old circuit boards holds many times more gold than a tonne of gold ore. Look at the label on the back for the maker's name. Many makers are now responsible for collecting what they sold.
- **p1s3 (15 min)**  
  *Parent does:* A grown-up looks up the nearest authorised e-waste collection point or the maker's take-back scheme. Write the steps to take a device there, with the battery left in and the device unopened.  
  *Parent says:* Where should an old device go? Who takes it, and who sorts it?  
  *Child mode:* Write where our old devices should go. Draw the path from home to the collector.
  - Ask: Why should old devices go to a trained collector? (good: Taking them apart with open flames and acid, as some informal workers have to, harms them and their neighbours.)
  - Note: In India, most of the recovery is done by workers outside the formal factories, with great skill and often without protection. The lesson does not blame any family. Choosing an authorised collector helps to protect those workers. If you cannot find one, ask a school, a market association or a local council.

## Challenges
### ch1 · A smarter search: find the best fold with fewer looks (40 min)
- **problem:** Find the best fold of the chain DLDLLDDLDD, whose best score is 4, by looking at as few folds as possible. Count each fold you score as one look.
- **your turn:** Invent a way of finding the best fold that uses fewer looks than any method here. How would you know it works on a different chain? Is a good method the same as a method that always finds the best?
- **constraints:** Use the same chain, counters and squared paper for every method.; Count every fold you draw and score as one look. Do not count thinking time.; Test each method three times and write how many looks it took each time.; A method may not use the answer from a card.
- **general:** Make random folds until you hit the best score.; Start with the dark counters together and fold the rest around them.; Change one bend at a time and keep the change if the score does not fall.
- **creative:** Fold from both ends of the chain at once and join them in the middle.; Write the scores on a small map and look for neighbouring folds with higher scores.; Ask a friend to fold the half you are not folding and combine the best halves.
- **ch1s1 (10 min)**  
  *Parent does:* Try the plain method first. Make random folds one after another and score them. Count the looks until you reach a score of 4. Do this three times.  
  *Parent says:* How many looks did random folding need? Write the three numbers.  
  *Child mode:* Fold at random and score. Count how many folds until you reach 4.
  - Ask: How many looks did random folding need? (good: Very many, because only a few of the 2,034 folds score 4.)
  - Note: Counters are swallowing dangers for children under five. Keep them away. If anyone swallows one, call 112 first. Random folding rarely finds the best fold in fifteen tries. If you run out of time, stop at 15 looks.
- **ch1s2 (20 min)**  
  *Parent does:* Invent a smarter method, such as starting from a good fold and changing only one bend at a time. Write it down. Test it three times and count the looks.  
  *Parent says:* What rule will you follow so you do not start again each time? How many looks did it need?  
  *Child mode:* Write your method. Use it three times. Count the looks.
  - Ask: How many looks did your method need, compared with random folding? (good: Fewer, if the method is good. Changing one bend at a time and keeping the better fold often helps.)
  - Ask: Could your method get stuck? (good: Yes. A fold with no better neighbour may still not be the best.)
  - Note: This is how many search programs work. They can get stuck on a fold that is better than its neighbours and still not the best of all.
- **ch1s3 (10 min)**  
  *Parent does:* Compare the methods. Draw a bar chart of looks for each. Say which would work for a chain of 100 counters, and why.  
  *Parent says:* Which method would still work for a much longer chain?  
  *Child mode:* Draw the bars. Which method used the fewest looks?
  - Ask: Which method scales best to a longer chain? (good: One that uses clues and does not try every fold.)
  - Note: There is more than one good answer. A real protein, with hundreds of amino acids, cannot be searched fold by fold, so clues are needed.

## Worksheets
### Molecules as numbers, folds and a computer's own atoms (core) (core, 15 questions)
1. (mcq) How is a water molecule stored in a computer?  
   Options: As a tiny drop of water / As a coloured picture only / As a list of each atom's kind and position / As a sound  
   **Answer:** As a list of each atom's kind and position. *Why:* A computer holds numbers. Water, H2O, is a list that gives each of its three atoms' kind and where it sits.
2. (fill) Each of 3 atoms needs 3 numbers for its position. The list holds ____ numbers.  
   **Answer:** ['9']. *Why:* 3 atoms × 3 numbers = 9, along with a label for each atom.
3. (truefalse) The coloured balls and sticks on a screen are what atoms really look like.  
   **Answer:** False. *Why:* False. Real atoms have no colour and no sticks. The picture is drawn from the list of numbers.
4. (mcq) Why must each time step in a simulation be much shorter than one jiggle of a bond?  
   Options: Otherwise the sums go wrong / Atoms do not move / Computers are slow / Bonds never move  
   **Answer:** Otherwise the sums go wrong. *Why:* Bonds stretch and shrink millions of millions of times a second. A longer step would miss the motion and the sums would go wrong.
5. (order) Put these chains in order from the fewest to the most possible folds.  
   **Answer:** ['A chain of 4 counters', 'A chain of 6 counters', 'A chain of 8 counters', 'A chain of 10 counters']. *Why:* The folds are 5, 36, 272 and 2,034. Each extra counter brings about 2.7 times as many.
6. (count) A chain of 8 counters has 272 folds. Each extra counter brings 2.7 times as many. How many folds for 9 counters?  
   **Answer:** 734. *Why:* 272 × 2.7 = 734.4, so near 734. The exact count is 740.
7. (mcq) What does a learning program like AlphaFold learn from?  
   Options: The rules of quantum physics / A dictionary / Its own guesses / Shapes of proteins that people have measured  
   **Answer:** Shapes of proteins that people have measured. *Why:* AlphaFold was shown about 1,70,000 chains with their measured shapes and adjusted itself until it could reproduce them.
8. (truefalse) AlphaFold shows the path by which a real chain folds.  
   **Answer:** False. *Why:* False. It predicts the final shape and says nothing about how the chain gets there.
9. (sort) Sort each by whether it was tested on the real thing.  
   **Answer:** a crystal that a program says should be stable → Only predicted; a molecule that killed bacteria in a dish → Tested on the real thing; a score given by a program → Only predicted; a medicine that passed all trials in people → Tested on the real thing. *Why:* A prediction becomes knowledge when someone tests it on the real molecule.
10. (write) A headline says 'A program has designed a medicine'. Give two questions you would ask before believing it.  
   **Answer:** What was tested on the real thing, and by whom? Did it work in animals and in people, and how many candidates failed? Who made the program, and can others check it?. *Why:* A strong answer asks what was tested and who checked.
11. (mcq) Two RNA molecules copy each other when given pieces. Why do scientists not simply call them alive?  
   Options: They are too small / Life has no agreed definition, and they do little else / They are made of metal / They are older than cells  
   **Answer:** Life has no agreed definition, and they do little else. *Why:* The pair copies and even evolves, but needs a supply of pieces and does not do other things that living cells do. Where the line lies is not settled.
12. (odd) Which is the odd one out? Copper, gold, cobalt, wool.  
   **Answer:** Wool, because it is a living animal's fibre and not found in a phone. The others are metals found in phones.. *Why:* A phone holds dozens of elements, including copper, gold, cobalt, lithium and tin.
13. (perspective) A company announces a discovery made by its program and keeps the program secret.  
   **Answer:** Answers vary. A good answer says what each side values and suggests a middle way, such as sharing the method with trusted checkers.. *Why:* Both views have a point. Open checking is how science builds trust.
14. (draw) Draw the journey of the metal in a phone from a mine to a recycler.  
   **Answer:** A mine, a factory, a shop, a home, a collection point and a recycler, joined by arrows, with a note that the atoms stay in use.. *Why:* Atoms do not vanish when a device is thrown away. They move.
15. (mcq) A battery in an old toy looks swollen. What should you do?  
   Options: Squeeze it flat / Leave it alone and show a grown-up / Open it to look / Charge it again  
   **Answer:** Leave it alone and show a grown-up. *Why:* A swollen battery can be dangerous. Never open, burn, puncture or charge a battery.
### Sums that explode, programs that learn and claims to weigh (stretch) (stretch, 15 questions)
1. (mcq) One method makes work 8 times bigger when a molecule doubles. Another makes it over 100 times bigger. Which suits a big molecule?  
   Options: The second, because it is exact / Neither can ever be used / Both are the same / The first, though it is less exact  
   **Answer:** The first, though it is less exact. *Why:* The cheaper method, with work growing 2 × 2 × 2 = 8 times, can reach bigger molecules but gives up some exactness. The exact one, growing 2 × 2 × 2 × 2 × 2 × 2 × 2 = 128 times, is out of reach for thousands of atoms.
2. (count) Work grows 8 times each time a molecule doubles. After 3 doublings, how many times bigger is it?  
   **Answer:** 512. *Why:* 8 × 8 × 8 = 512.
3. (fill) A time step in a molecular simulation is about one ____, which is a millionth of a billionth of a second.  
   **Answer:** ['femtosecond']. *Why:* A bond jiggles so fast that each step must be about a femtosecond.
4. (truefalse) If you find a good fold, you have found the best fold.  
   **Answer:** False. *Why:* False. A good fold may be beaten by one you have not tried. Only checking every fold, or being told the answer, shows the best.
5. (mcq) Each counter brings 2.7 times as many folds. Adding 5 counters makes folds about how many times bigger?  
   Options: Nearly 140 times / About 14 times / About 5 times / About 1,400 times  
   **Answer:** Nearly 140 times. *Why:* 2.7 × 2.7 × 2.7 × 2.7 × 2.7 comes to nearly 143. The count explodes with each added counter.
6. (sort) Sort each by whether AlphaFold does it well or badly.  
   **Answer:** predicting the final shape of a single stable protein → Does well; showing the path a chain takes to fold → Does badly; showing how one changed amino acid alters a protein → Does badly; saying which parts of its answer to trust → Does well. *Why:* AlphaFold gives a confidence score for each part. It is weaker where there is little training data or where the protein has no single shape.
7. (match) Match each term to its meaning.  
   **Answer:** confidence score → how sure a program is about part of its answer; Protein Data Bank → a free store of measured protein shapes; training data → the examples a program learns from; blind test → the answers are hidden until entries are handed in. *Why:* These four ideas explain why a prediction can be trusted a little and checked a lot.
8. (write) Why should credit for AlphaFold's skill go to people who never worked at the company?  
   **Answer:** The program learned from shapes that experimenters measured over many years and shared in an open data bank, and a contest let anyone check predictions. Their work is part of the result.. *Why:* A strong answer names the measurers and the data bank, and says credit is shared.
9. (mcq) A program says a new crystal should be stable. What is needed before it is called a discovery?  
   Options: Nothing more / A bigger program / Someone must make it and test that it is stable / A news report  
   **Answer:** Someone must make it and test that it is stable. *Why:* A prediction becomes a discovery when the real material is made and tested. Some predicted materials turned out to be known ones.
10. (perspective) Medicines designed with help from a program.  
   **Answer:** Answers vary. A good answer values the speed and also the testing in people.. *Why:* Both views are fair. Computers are good at choosing candidates, and trials are still needed.
11. (truefalse) Directed evolution needs the scientist to calculate which change will improve an enzyme.  
   **Answer:** False. *Why:* False. Frances Arnold copied the gene with random small mistakes, tested thousands of versions and kept the best. No calculation was needed.
12. (odd) Which is not a step in making a chip? Coating, shining a pattern, etching, boiling sand in tea.  
   **Answer:** Boiling the sand in tea, because it is not a step. The others are real steps in making a chip.. *Why:* A chip is built layer by layer by coating, shining a pattern, washing and etching.
13. (draw) Write the list for carbon dioxide: carbon in the middle, an oxygen on each side in a straight line.  
   **Answer:** C at 0, 0. One O at 4, 0 and the other O at −4, 0. A list of three atoms with positions.. *Why:* Carbon dioxide is a straight line, so its list is simple.
14. (fill) A chip begins as ____, which is silicon joined to oxygen.  
   **Answer:** ['sand']. *Why:* Heating sand with carbon frees the silicon: SiO2 + 2 C → Si + 2 CO. It is then purified until almost nothing else is left.
15. (mcq) A friend wants to open an old phone to get the gold out. What should you say?  
   Options: Open it with a knife / Do not open it. Take it to an authorised collector / Burn it to melt the metal / Put it in the bin  
   **Answer:** Do not open it. Take it to an authorised collector. *Why:* Batteries and parts can burn, burst or give off harmful fumes. Gold dissolves in a mixture of two strong acids, as in Au + HNO3 + 4 HCl → HAuCl4 + NO + 2 H2O, and that releases poisonous gas. Trained collectors recover the metals safely.
### Credit, trust and the atoms in a device (challenge) (challenge, 15 questions)
1. (perspective) The news said that protein folding is solved.  
   **Answer:** Answers vary. A good answer says what is solved and what is not.. *Why:* Both views carry evidence. Scientists are more careful than the headlines.
2. (write) Why can a computer not simply watch a protein fold for one second?  
   **Answer:** A time step is about one femtosecond, so one second needs about a thousand million million steps, each with sums for every atom. That is far too many for any computer to do.. *Why:* A strong answer gives the size of the number of steps.
3. (count) A femtosecond is a billionth of a millionth of a second. How many make a millionth of a second?  
   **Answer:** 1000000000. *Why:* A millionth of a second is a thousand million femtoseconds, so a thousand million steps.
4. (mcq) A learning program gives a wrong answer as smoothly as a right one. Why?  
   Options: It is lying / It holds only patterns from its examples, not the rules of chemistry / It is tired / It has no examples  
   **Answer:** It holds only patterns from its examples, not the rules of chemistry. *Why:* Where its examples are few, it may be wrong, and it does not know that it is wrong.
5. (truefalse) Failed experiments are seldom published, so a program trained on published results seldom sees them.  
   **Answer:** True. *Why:* True. A program trained on published results learns from successes. It may not know what does not work.
6. (mcq) A predicted material is stable in a calculation at the coldest temperature. Why might it fall apart at room temperature?  
   Options: Atoms jiggle more when warm, and the pattern may not hold / It becomes lighter / Calculations are always wrong / Room temperature is cold  
   **Answer:** Atoms jiggle more when warm, and the pattern may not hold. *Why:* A calculation at the coldest temperature does not show what happens when atoms move more. This is why predicted materials must be made and tested.
7. (write) Two RNA molecules copy each other for ever when given pieces. Is this life? Give two things to consider.  
   **Answer:** There is no agreed definition of life, only working definitions. The pair copies and changes, but it needs a supply of pieces and does not grow, sense or use energy as cells do.. *Why:* A strong answer says the line is not settled and gives reasons on both sides.
8. (order) Put these steps in order for recovering metals from an old device safely.  
   **Answer:** ['The device is taken to an authorised collector', 'Skilled workers sort and take it apart with protection', 'Metals are recovered', 'New things are made from the metals']. *Why:* Each step needs the one before. Safe protection at each step matters most for the workers.
9. (odd) Which is the odd one out? Directed evolution, ball-and-spring simulation, quantum chemistry, keeping seed from the best plants.  
   **Answer:** Ball-and-spring simulation, because it predicts by calculation. The other three can improve things by testing or by choosing.. *Why:* Directed evolution and saving seed from the best plants work by testing copies and keeping the best.
10. (mcq) Why is a tonne of old circuit boards a richer source of gold than a tonne of gold ore?  
   Options: Boards are made of gold / Gold ore has no gold / Boards hold hundreds of grams per tonne, ore a few / Ore is heavier  
   **Answer:** Boards hold hundreds of grams per tonne, ore a few. *Why:* This is why many people recover metals from old devices. It is also why it must be done by trained people, with protection.
11. (perspective) A discovery made by a secret program.  
   **Answer:** Answers vary. A good answer asks for a way to check the claim.. *Why:* Both views are fair. Checking is how science earns trust.
12. (write) Who should be counted among the makers of what a computer discovers? Name two kinds of people.  
   **Answer:** Answers vary. A good answer names the people who built the data, the programmers, the experimenters who test the result and the workers who mined and recovered metals.. *Why:* There is no single answer. The question is about fairness in credit.
13. (mcq) Some workers recover metals from old devices with open flames and acid and no protection. What does this show?  
   Options: The workers are careless / Burning is the best method / Gold cannot be recovered / Choosing an authorised collector protects workers and neighbours  
   **Answer:** Choosing an authorised collector protects workers and neighbours. *Why:* Informal workers have great skill. The fumes harm them and their neighbours, so no family should blame them or use the method.
14. (draw) Graph the number of folds against counters, for 3 to 10 counters. Describe its shape.  
   **Answer:** A curve that starts low and climbs faster and faster, through 2, 5, 13, 36, 98, 272, 740 and 2,034. It bends upward.. *Why:* The number of folds is multiplied by about 2.7 each time, so the curve climbs faster and faster.
15. (fill) A list of numbers for a molecule is a ____ of the molecule, not the molecule itself.  
   **Answer:** ['model']. *Why:* A model is useful and leaves things out, as a map does.

## Videos
- **What Is AlphaFold?** (NEJM, 5 min) id `7q8Uw3rmXyE`: To see what a computer program learned from known protein shapes, and what it can and cannot do. *Check:* 
- **QUICK Foldit Tutorial Walkthrough** (Foldit, 6 min) id `bIc-FoHLtjY`: To see how ordinary people play a game that helps scientists fold proteins. *Check:* 
- **What is E-WASTE Pollution? What Causes Electronic Waste?** (The Dr. Binocs Show, 7 min) id `MQLadfsvfLo`: To see why old phones and gadgets are a problem for the environment and need careful recycling. *Check:* 
- **Overview of protein structure** (Khan Academy, 10 min) id `MODnIkQvyz0`: You will see how a chain of amino acids folds into a shape in four levels. *Check:* Khan Academy video; YouTube's own page confirms the title and channel. The description was not read.
- **Peptide bond formation** (Khan Academy, 8 min) id `nv2kfBFkv4s`: You will see two amino acids join and give off water, the reaction behind every protein chain. *Check:* Khan Academy video; YouTube's own page confirms the title and channel. The description was not read.
- **Conformational stability: Protein folding and denaturation** (khanacademymedicine, 8 min) id `dNHtdiVjQbM`: You will see why a protein holds her folded shape and what undoes it. *Check:* Khan Academy video; YouTube's own page confirms the title and channel. The description was not read.
- **Enzymes** (Khan Academy, 8 min) id `A90HKrgUOg0`: You will see how enzymes speed up reactions, the topic of directed evolution. *Check:* Khan Academy video; YouTube's own page confirms the title and channel. The description was not read.
- **DNA replication and RNA transcription and translation** (Khan Academy, 15 min) id `6gUY5NoX1Lk`: You will see how DNA is copied inside a cell, to compare with molecules that copy themselves. *Check:* Khan Academy video; YouTube's own page confirms the title and channel. The description was not read.
- **Semiconductor introduction** (Khan Academy, 12 min) id `60Qz051rD_w`: You will see why silicon, the material of chips, can act as a switch. *Check:* Khan Academy video; YouTube's own page confirms the title and channel. The description was not read.

## Quiz
1. (mcq) A list gives the kind and the position of every atom in a molecule. What does the program still need before it can move the atoms?  
   Options: Which element each atom is / Where each atom sits / How many atoms there are / The rules for how the atoms push and pull on each other  
   **Answer:** The rules for how the atoms push and pull on each other. *Why:* The list is only a model. Rules turn the numbers into new numbers, and the result is only as good as the rules.
2. (mcq) Why are ball-and-spring models not enough to show a bond breaking?  
   Options: Bonds are made of electrons, and springs do not snap and rejoin / Atoms have no bonds / Springs are too heavy / Computers cannot add  
   **Answer:** Bonds are made of electrons, and springs do not snap and rejoin. *Why:* For reactions the electrons must be calculated, and electrons follow quantum rules. That makes the sums grow very fast.
3. (mcq) A search that changes one bend at a time and keeps any better fold can get stuck. Why?  
   Options: Counters wear out / Squared paper is too small / A fold can beat all its neighbours and still not be the best of all / Dark counters repel each other  
   **Answer:** A fold can beat all its neighbours and still not be the best of all. *Why:* A fold with no better neighbour is not always the best fold. Only checking every fold, or being given the answer, settles it.
4. (mcq) The paper that describes AlphaFold 2 has more than thirty authors, and the 2024 prize named three people. What does this show?  
   Options: Prizes always name everyone / Credit for a discovery can be spread over many more people than a prize names / The program was written by one person / The data bank did not matter  
   **Answer:** Credit for a discovery can be spread over many more people than a prize names. *Why:* The program learned from shapes that thousands of experimenters measured and shared. A prize can name only a few people.
5. (mcq) In the contest called CASP, predictors get proteins whose shapes are measured but not yet published. Why?  
   Options: The proteins are easier / Nobody can find the proteins / To keep the contest short / So that nobody can peek at the answer  
   **Answer:** So that nobody can peek at the answer. *Why:* A blind test is how a strong claim is checked fairly. It keeps predictors honest.
6. (mcq) For a long chain, which way of looking for a good fold is wiser?  
   Options: Use clues, such as moving the dark counters together, and change one bend at a time / Try every fold in turn / Wait for luck / Ask for the answer card  
   **Answer:** Use clues, such as moving the dark counters together, and change one bend at a time. *Why:* A real protein chain has far too many folds to try one by one, so every method needs clues.
7. (mcq) AlphaFold is weaker on protein families that are scarce in its training data. Why?  
   Options: It dislikes them / It learns patterns from its examples and has few to learn from / They are too big / It cannot count  
   **Answer:** It learns patterns from its examples and has few to learn from. *Why:* A learning program is only as good as the examples it saw. Where examples are few, it may be wrong without warning.
8. (mcq) A predicted shape has low confidence for a floppy region. What should a careful user do?  
   Options: Trust it fully / Delete the protein / Ignore all of the shape / Treat that part as unknown  
   **Answer:** Treat that part as unknown. *Why:* The confidence score says how sure the program is. Low-confidence parts should be treated as unknown until tested.
9. (mcq) A program picked a molecule called halicin, and it then killed bacteria in dishes and in mice. Which step turned the prediction into knowledge?  
   Options: Testing it on the real bacteria / Giving it a name / A news report / Running the program again  
   **Answer:** Testing it on the real bacteria. *Why:* A prediction becomes knowledge when someone tests it on the real thing. Many more tests in people are still needed for a medicine.
10. (mcq) Why is the slow testing of a candidate medicine in people important?  
   Options: It makes medicines cost more / It is a rule that does nothing / It shows effects in a whole body, and most fail / It repeats the program  
   **Answer:** It shows effects in a whole body, and most fail. *Why:* A program can judge if a molecule fits a protein but not what else it does in a body.
11. (mcq) In the 1960s Sol Spiegelman copied a virus's RNA in a test tube, round after round, keeping the fastest copies. The RNA became short and fast. What does this show?  
   Options: Molecules hurry on purpose / Copies can change over rounds when the fastest are kept / RNA cannot be copied / Viruses are not made of RNA  
   **Answer:** Copies can change over rounds when the fastest are kept. *Why:* Copying with a choice of the fastest copies changes the molecule over time, with no plan. It is a small model of evolution.
12. (mcq) Designers who support the 'right to repair' say that the best e-waste is a device that was mended. What does this ask of makers?  
   Options: To make devices that cannot be opened / To sell a new device every year / To build things so that a battery or a screen can be replaced, and to supply parts / To stop making batteries  
   **Answer:** To build things so that a battery or a screen can be replaced, and to supply parts. *Why:* A device that is mended keeps its atoms in use longer. It also keeps work for repairers like the stall owner in the story.
13. (mcq) A phone is thrown away. Where do its atoms go?  
   Options: They stay, as metals and other materials, wherever the phone is taken / They disappear / They turn into plastic / They go into the battery only  
   **Answer:** They stay, as metals and other materials, wherever the phone is taken. *Why:* Deleting a photo removes no atoms from a phone. The atoms of the device stay in use or in waste.
14. (mcq) A toddler has swallowed a small button cell. What is the first step?  
   Options: Wait to see if it passes / Give the toddler water / Feed the toddler bread / Call 112 and go to a hospital at once  
   **Answer:** Call 112 and go to a hospital at once. *Why:* A button cell can burn the throat very quickly. It must be treated as an emergency.

## Applications
- A phone's map app finds the shortest way using calculation on a model of the roads. Notice that the map is a list of numbers about roads, and that a closed road not in the list will still fool it.
- A weather forecast on the news is a simulation that is run again each day and checked against what happens. Notice that it gives a chance of rain and not a promise.
- A new vaccine or medicine on the news has gone through trials in people. Look for the word 'trial' and ask what was tested.
- The chip in a phone or a smart TV began as sand. Notice the name of a chip maker on the box and think of the many steps it took.
- A button cell in a watch or a remote is a swallowing danger. Look at where your family keeps spare ones and keep them away from small children.
- A shop that mends phones and televisions is a place where atoms stay in use. Notice what it mends and what it throws away.
- An authorised e-waste collection bin at a mall, a school or a market is a safe place for old devices. Look for one near you and ask which items it takes.

## Spotted around us
- Look at a photo on a phone. Notice that it is a list of numbers and that deleting it removes no atoms from the phone.
- Find the label on a charger. Notice the name of its maker and the word 'recycle'.
- Look at a calculator or a clock with a button cell. Notice where the cell goes, and do not open it.
- Look at a satellite picture of a city on a phone. Notice that it is drawn from numbers.
- Look at the back of an old television at a repair shop. Notice the green boards, from which metals can be recovered.
- Notice a QR code on a package. It is a pattern that stores a number with black and white squares.

## Open questions
- **How does a real protein chain find the right shape so quickly?** Programs now predict the final shape without showing the route. Experiments can catch only glimpses of chains in mid-fold. Several pictures of the folding path compete, and they may each be right for different proteins.
- **Will learning programs lead to many more successful medicines?** The first candidates are in trials. It will take years to see if they succeed more often than candidates found the older way, because most failures come late and for reasons no program yet predicts.
- **Will quantum computers ever do chemistry that ordinary computers cannot?** The theory says they should. Building enough steady qubits has proved extremely hard, and nobody can say when, or if, the needed size will be reached.
- **Is there any experience inside a large learning program?** Science has no agreed definition of mind and no test that could settle the question for a machine. People who study the matter hold opposite views.
- **Did self-copying molecules come before the first living cells?** Chemists have made several kinds of self-copying molecules, but none that copies any strand at all without help. Whether such a molecule could arise unaided on the young Earth is not known.

## Questions to ask kids
- If a computer holds only numbers, where do you think the wetness of water went?
- If a machine gives you an answer, what would you ask before you trusted it?
- How many different folds do you think a chain of 20 beads has?
- Who would you thank for a discovery made by a program?
- If two molecules copy each other, what else would you want to know before calling them alive?
- Who should look after a device when it stops working?
- What is the difference between a good fold and the best fold?
- Would you rather have a quick answer or a checked answer? When?

## Jokes
- Why did the student fold her homework into a chain of ten counters? *She wanted to find the best shape for her answer.*
- Why did the chemist take her computer to the beach? *She wanted to study a model of the waves.*
- How do you make a program run faster? *Tell the teacher the due date has moved.*
- Why did the scientist have two clocks and one computer? *She trusted the clocks to check the computer.*
- What did the farmer say about directed evolution? *'I have been doing it with seeds for years.'*
- Why is a circuit board a good place to look for gold? *It has gold on its fingers.*
- A reporter asked, 'Has AI solved protein folding?' What did the scientist reply? *'Not yet, but it has solved a lot of headlines.'*
- A student asked, 'Who found the best fold?' What did the teacher say? *'We all did, and the answer is hiding under the other 2,033.'*

## Connected maths
- The number of folds is 2, 5, 13, 36, 98, 272, 740 and 2,034 for chains of 3 to 10 counters. Divide 2,034 by 740. Use that number to estimate the folds of a chain of 12 counters. **2,034 ÷ 740 = about 2.75. A chain of 12 has about 2,034 × 2.75 × 2.75 = about 15,400 folds. The exact count is 15,037.**. 2,034 ÷ 740 = 2.748. Two more counters multiply the count by about 2.75 twice, which is 2.75 × 2.75 = 7.56. 2,034 × 7.56 = 15,377. (queues `math.fractions.ratio-and-proportion.L4`)
- A simulation uses a time step of one femtosecond. How many steps are needed for one millionth of a second? How many for one thousandth of a second? **A thousand million steps for a millionth of a second. A million million steps for a thousandth of a second.**. A femtosecond is 10 to the power minus 15 seconds. A millionth of a second is 10 to the power minus 6, so it needs 10 to the power 9 steps, which is 1,000 million. A thousandth is 10 to the power minus 3, so it needs 10 to the power 12 steps. (queues `math.fractions.ratio-and-proportion.L4`)
- A method makes the work 8 times bigger each time a molecule doubles. Another method makes it 100 times bigger. A molecule is doubled 4 times. How many times bigger is the work in each case? **8 to the power 4 is 4,096 times. 100 to the power 4 is 10,00,00,000 times, which is 10 crore.**. 8 × 8 × 8 × 8 = 4,096. 100 × 100 × 100 × 100 = 100,000,000, which is 10 crore. (queues `math.fractions.ratio-and-proportion.L4`)

## Song
A Chain That Folds (sci.chemistry.chemistry-of-earth-and-space.L5): Topic-level song

## Links

## Things to buy
- [Squared paper with 2 centimetre squares, 5 sheets](https://www.amazon.in/s?k=graph+paper+a4) (material): For folding the chain and for the counts. Used in e1, a1, a2, ch1, g1. About ₹10 to ₹20 a sheet. Instead, rule 2 centimetre squares on plain paper.
- [Counters: 5 dark and 5 light buttons](https://www.amazon.in/s?k=buttons+assorted) (material): For the folding chain. Used in e1, ch1, g1. About ₹30 for a pack. Instead, use dark rajma and white beans or paper discs coloured with a pen.
- [A sketch pen](https://www.amazon.in/s?k=sketch+pen) (material): To number the counters. Used in e1. About ₹10. Instead, use a pencil on masking tape.
- [A protractor and a ruler](https://www.amazon.in/s?k=geometry+box) (tool): For the water molecule list. Used in a1. About ₹50 for a geometry box. Instead, use a ruler and a page corner to estimate angles.
- [Printing the game cards and the score sheet](https://www.amazon.in/s?k=a4+printing+paper) (print): For the folding race. Used in g1. About ₹5 a page. Instead, copy the six chains by hand on small pieces of paper.

## Warm-up
- What is a model? → A simplified copy of something that leaves some things out.
- How many numbers does a molecule of three atoms need in three dimensions? → Nine numbers and three labels.
- Name one thing that a battery or a chip holds that makes recycling worth doing. → Metals such as copper, gold, cobalt, lithium or tin.
- Why must you never open an old battery? → It can burn, burst or give off harmful fumes.
- What is a prediction? → A best estimate of something that has not yet been measured.
- What is a good fold and what is the best fold? → A good fold scores well. The best fold scores highest of all and can be found only by checking all of them.

## Plan
- Start options: e1, story, big_questions, terms, g1, ch1
- Default order: intro → e1 → summary → terms → explanations → story → a1 → g1 → how_we_found_out → agreed → challenging → ch1 → big_questions → open_questions → roots → quiz → a2 → p1 → ws-core → ws-stretch → ws-challenge
- Core: e1, a1, g1

## Sources
- The lessons on molecules, brains and computers, the molecules of life and the medicine of tomorrow already mention AlphaFold, Levinthal's sum and the perceptron. This lesson points to them and adds what they lack: how the program learned, the credit question, its limits, and the folding test by hand.
- Semiconductors, Lynn Conway, lithium-ion cells, DNA copying, the RNA world and India's waste-pickers are taught in other lessons and are pointed to in one line each.
- Honest about hype: each large claim is given with what was actually tested. No activity asks a child to use an AI chatbot, and no device or battery is opened.
- A. Rahman, 'Correlations in the motion of atoms in liquid argon', Physical Review, 1964.
- G. N. Ramachandran, C. Ramakrishnan and V. Sasisekharan, 'Stereochemistry of polypeptide chain configurations', Journal of Molecular Biology, 1963.
- J. Jumper and others, 'Highly accurate protein structure prediction with AlphaFold', Nature, 2021.
- F. Khatib and others, 'Crystal structure of a monomeric retroviral protease solved by protein folding game players', Nature Structural and Molecular Biology, 2011.
- J. M. Stokes and others, 'A deep learning approach to antibiotic discovery', Cell, 2020.
- A. Merchant and others, 'Scaling deep learning for materials discovery', Nature, 2023; A. K. Cheetham and R. Seshadri, 'Artificial intelligence driving materials discovery? Perspective on the article', Chemistry of Materials, 2024; J. Leeman and others, PRX Energy, 2024.
- T. A. Lincoln and G. F. Joyce, 'Self-sustained replication of an RNA enzyme', Science, 2009.
- L. M. Adleman, 'Molecular computation of solutions to combinatorial problems', Science, 1994.
- K. A. Dill, 'Theory for the folding and stability of globular proteins', Biochemistry, 1985 (the bead model used in the Folding Chain Test).
- C. P. Baldé and others, 'The Global E-waste Monitor 2024', United Nations Institute for Training and Research and International Telecommunication Union.
- Nobel Prize in Chemistry announcements for 1998, 2013, 2018 and 2024.
