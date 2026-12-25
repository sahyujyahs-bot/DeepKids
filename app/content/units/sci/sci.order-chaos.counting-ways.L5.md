# Why messy wins: counting the ways, from Pingala's rhythms and the Meru Prastara to a shuffled pack and Boltzmann's count
`sci.order-chaos.counting-ways.L5`

**Summary.** Shuffle ten numbered slips once, and they look thoroughly jumbled. Are they? In this lesson you count the 'rising runs' hidden in a shuffled packet, and you find that one shuffle leaves most of the old order in place. You learn the counting rules that Indian poets, doctors and mathematicians worked out long ago: how many rhythms, how many mixtures, how many orders. Then you use those rules on a shuffled pack and on things that mix, and you meet what physicists still argue about.

**Intro.** *Open a new pack of cards. Every suit runs in order, from ace to king. Shuffle the pack well, and the neat order is gone. Now keep shuffling, a hundred times, a thousand times. The neat order does not come back. Shuffling only moves cards about. So why does it turn a neat pack into a jumbled one, but not a jumbled pack back into a neat one?* Some questions begin with 'how many ways?' How many ways to line up for a photo, to fill a rhythm, to pick a team, to order a pack of cards. You cannot answer by trying them all, because there are soon too many. You need rules for counting without listing. People in India found many of these rules first, while counting the rhythms of poetry and the mixtures of medicines. The same rules explain a deep fact about the world: why things mix and do not unmix. Today you will catch a shuffle in the act.

**The big question, asked again at the end.** Shuffling turns a neat pack of cards into a jumbled one, and shuffling again does not bring the neat order back. Why?

**The idea a true answer holds (only IAm sees this).** The neat order is one single order. A pack of 52 cards has so many possible orders that the number has 68 digits, and nearly all of them look jumbled. So a well-shuffled pack almost always shows a jumbled look, just as ten coins show five heads far more often than all heads. The neat order is not impossible. You would wait far longer than the age of the universe to see it.

## Learning outcomes
0. I can use the multiplication rule to count choices made one after another.
1. I can count the orders of a row of different things, and say why the count grows so fast.
2. I can count ways of choosing when order does not matter, and read them from the Meru Prastara.
3. I can explain how Pingala, Virahanka, Mahavira and Bhaskara each used a counting rule.
4. I can tell an exact arrangement from an outside look, and say why the mixed look has nearly all the arrangements.
5. I can count rising runs in a shuffled packet and say what they show about how mixed it is.
6. I can give two views on whether 'messy' is in the world or in the way we describe it.

## Terms
- **arrangement**: One particular way in which a set of things is put in order or place. *e.g.* The photo order Meera, Lata, Anu is one arrangement of three friends. Meera, Anu, Lata is another.
- **multiplication rule**: One choice can be made in a ways and a second in b ways. Together they can be made in a times b ways. *e.g.* A tiffin stall has 3 dosas and 2 chutneys. That makes 3 × 2 = 6 plates.
- **order**: The way things are placed one after another in a row. *e.g.* Putting the slips 1, 2, 3 in a row gives one order. 3, 2, 1 is a different order.
- **factorial**: The number you get by multiplying a whole number by every smaller whole number down to 1. It counts the orders of a row of different things. *e.g.* For 4 friends it is 4 × 3 × 2 × 1 = 24. We write this as 4 factorial.
- **combination**: A choice of some things from a set, where the order of choosing does not matter. *e.g.* Choosing mango and banana for a tiffin is the same as banana and mango. That is one combination.
- **pattern**: A repeated or regular arrangement. *e.g.* A kolam is a pattern of loops around dots. A row of short and long drum beats is a pattern too.
- **syllable**: A single beat of sound in a word. In Sanskrit verse each syllable is light and short, or heavy and long. *e.g.* The word 'Kaveri' has three syllables: Ka, ve, ri.
- **Meru Prastara**: A triangle of numbers in which each number is the sum of the two above it. Each row counts the ways to choose from a set. It is called Pascal's triangle in Europe. *e.g.* Row 4 is 1, 4, 6, 4, 1. It counts the ways to pick none, one, two, three or four of 4 things.
- **Virahanka numbers**: The list 1, 2, 3, 5, 8, 13, 21, going on without end, in which each number is the sum of the two before it. It was described by Indian poets before it was called Fibonacci numbers in Europe. *e.g.* A line of 4 beats can be filled with short (1 beat) and long (2 beat) pieces in 5 ways.
- **beat**: One unit of time in a rhythm. *e.g.* A short syllable lasts one beat and a long syllable lasts two beats. Tap your hand to feel them.
- **kolam**: A pattern drawn on the ground at a doorstep, often by a line that loops around a grid of dots. *e.g.* Many women in Tamil Nadu draw a kolam each morning, using only a few moves at each dot.
- **grammar**: In mathematics, a small set of rules for joining pieces. Used again and again, the rules make a whole family of patterns. *e.g.* A few moves at each dot, used again and again, make an enormous number of kolam designs.
- **microstate**: One exact arrangement of every piece in a set. *e.g.* The exact row heads, tails, tails, heads, tails is one microstate of five coins.
- **macrostate**: What can be told from outside about a set, such as 'three heads and two tails'. Many microstates can fit one macrostate. *e.g.* 'Two heads in four tosses' is a macrostate, and 6 exact rows fit it.
- **entropy**: A measure of how many exact arrangements fit what is seen from outside. It rises as that number rises. *e.g.* A mixed cup of tea and milk has far more exact arrangements than two separate layers. It has higher entropy.
- **logarithm**: A way to describe a huge number by roughly how many digits it has. *e.g.* A number with 68 digits has a logarithm of about 68 in base ten, which is easier to say than the whole number.
- **digit**: One of the signs 0 to 9 used to write numbers. *e.g.* The number 5,040 has four digits. A 4-digit lock uses four wheels.
- **molecule**: A tiny group of atoms joined together. Molecules are too small to see. *e.g.* A drop of water holds a vast number of water molecules.
- **riffle shuffle**: A shuffle that cuts a packet in two and lets the halves fall together, one slip or card at a time from each. *e.g.* In the Shuffle Fingerprint Test you riffle ten slips by building a new row from two halves.
- **rising run**: A set of slips or cards that can be read off in counting order in one pass from left to right. *e.g.* In the row 3 1 2 4 5 the slips 1, 2 form one rising run, and 3, 4, 5 form another. There are 2 runs.
- **mixed**: Spread so evenly that you cannot tell where each piece started. *e.g.* A spoon of sugar stirred into tea is mixed when no sweet patch is left.
- **random**: Without a pattern that can be used to predict what comes next. *e.g.* A toss of a fair coin is random. We cannot say whether the next toss will be heads.
- **description**: What you say about a thing, using the words and measures you chose. *e.g.* 'Reds then blacks' describes a pack sorted by colour. It does not describe the numbers.
- **password**: A secret word or code that opens an account or a lock. *e.g.* A password of 8 small letters has about 20,900 crore possibilities.
- **information**: What tells you which of several possible things is the case. *e.g.* A single bit of information is the answer to one yes or no question.
- **antibody**: A defence molecule made by the body that sticks to a germ. *e.g.* Your body can make antibodies against germs it has never met before.
- **gene**: A piece of the instructions in a living being's cells, passed from parents to young. *e.g.* A gene may help to set the colour of a flower or how your body handles a sugar.
- **DNA**: The long molecule in cells that carries the genes, written in four letters. *e.g.* DNA is like a very long recipe book. A cell reads the pages that it needs.
- **atom**: A tiny piece of matter. Everything around you is built from atoms. *e.g.* A grain of salt holds an enormous number of atoms.
- **standpoint**: A place from which something is looked at. *e.g.* A pot can be described as clay from one standpoint and as a container from another.
- **combination lock**: A lock with wheels or dials that opens only for one chosen code. *e.g.* A bicycle lock with three wheels of digits 0 to 9 has 1,000 possible codes.
- **pack of cards**: A set of 52 cards in four suits, used in many games. Each suit has 13 cards. *e.g.* A pack has 52 cards. Its number of orders is written with 68 digits.
- **universe**: Everything that exists, as far as we know, all the space and all that it holds. *e.g.* The universe is about 1,380 crore years old. Even that is far too short to see most orders of a pack.
- **gravity**: The pull that makes things fall and keeps planets in their paths. Newton described how it acts, and Einstein described it as the bending of space and time. A theory that joins gravity with quantum physics does not yet exist. *e.g.* A ball thrown up comes down. Gravity is why. Nobody has a final account of what gravity is.
- **particle**: A very small piece of matter, such as an atom or a part of an atom. *e.g.* A closed box of air holds a vast number of moving particles.

## Explanations
### When choices are made one after another, the numbers of choices multiply · *defined*
**Definition:** The multiplication rule says: if one choice can be made in a ways and a second choice in b ways, the two together can be made in a times b ways.

A tiffin stall offers 3 kinds of dosa and 2 chutneys. For each dosa you can have either chutney. So there are 3 times 2, which is 6 different plates. Add a choice of 4 drinks, and each of the 6 plates can go with any drink: 6 times 4 is 24 meals. You did not list them. You multiplied. This one rule drives the whole lesson. Its power comes from repeating. A lock with 3 dials, each showing 0 to 9, has 10 times 10 times 10 settings, which is 1,000. A fourth dial makes it 10,000.
- e.g. A four-digit bank PIN has 10,000 possible settings, from 0000 to 9999.
- e.g. A vehicle number plate with 2 letters and 4 digits has 26 times 26 times 10,000 settings, which is 67,60,000.
- e.g. Tossing a coin 10 times in a row can come out in 2 multiplied by itself 10 times, which is 1,024 ways.
### The orders of a row: multiply the counts down to 1 · *defined*
**Definition:** The number of ways to put n different things in a row is n times (n minus 1) times (n minus 2), continuing down to 1. This number is called n factorial.

Three friends stand in a row for a photo. Any of the 3 can take the first place. That leaves 2 for the second place, and then 1 for the last. By the multiplication rule there are 3 times 2 times 1, which is 6 orders. For 4 friends it is 4 times 6, which is 24. For 5 it is 120. About the year 1150 CE the mathematician Bhaskara, in his book Lilavati, set this as a problem. The god Vishnu holds four objects in four hands: a conch, a discus, a mace and a lotus. In how many ways can they be held? The answer is 24.
- e.g. Bhaskara's next problem gives Shiva ten objects in ten hands. The answer is 36,28,800.
- e.g. Six books on a shelf have 720 possible orders.
- e.g. The letters of the word KOLAM have 120 possible orders, and only one of them spells KOLAM.
### Order-counts grow so fast that a small pile soon outruns the age of the universe · *defined*
**Definition:** Factorials grow faster than doubling: each new item multiplies the count by a larger number than the one before.

Suppose you shuffle a packet once every second and wait for one particular order to turn up. With 10 cards there are 36,28,800 orders, so you would expect to wait about 42 days. With 12 cards, about 15 years. With 15 cards, about 41,000 years. With 20 cards, about 7,700 crore years. The universe is about 1,380 crore years old. A full pack has 52 cards. Its number of orders is written with 68 digits, roughly an 8 followed by 67 zeros. If all 800 crore people alive had shuffled once a second since the universe began, they would have seen a share too small to be worth naming.
- e.g. Adding one card to a 20-card packet multiplies the number of orders by 21.
- e.g. When you shuffle a pack well, the order in your hand has almost certainly never existed before in the history of cards.
- e.g. Doubling 20 times gives about ten lakh. Twenty factorial is more than two lakh crore times as large as that.
### Choosing without caring about order: count the orders, then divide out the repeats · *defined*
**Definition:** A combination is a choice of some things from a set, where the order of choosing does not matter.

From 4 fruits you may pack 2 in your tiffin. First fruit: 4 choices. Second: 3 choices. That is 12. But 'mango then banana' and 'banana then mango' are the same tiffin. Every pair was counted twice, so divide by 2. There are 6 pairs. To choose 3 from 5, take 5 times 4 times 3, which is 60, and divide by the 6 orders of three things. That gives 10. Indian scholars used this early. The medical texts of Charaka and Sushruta count the mixtures of six tastes as 63. About 850 CE the Jain mathematician Mahavira, in Karnataka, wrote the general rule in his Ganita Sara Sangraha.
- e.g. Six tastes taken 1, 2, 3, 4, 5 or 6 at a time give 6, 15, 20, 15, 6 and 1 mixtures, and these add to 63.
- e.g. Varahamihira, in the 6th century CE, wrote that choosing 4 perfume ingredients from 16 can be done in 1,820 ways.
- e.g. A cricket selector choosing 11 players from a squad of 15 has 1,365 possible teams.
### Pingala's question: how many rhythms can long and short syllables make? · *defined*
**Definition:** If each of n places can be filled in 2 ways, the number of patterns is 2 multiplied by itself n times.

Sanskrit verse is built from syllables of two kinds: light, which are short, and heavy, which are long. More than 2,000 years ago a scholar named Pingala wrote a book of rules for verse, the Chandahshastra. He asked: with a line of n syllables, how many different patterns of light and heavy are there? Each syllable is one of two kinds, so the multiplication rule gives 2 for one syllable, 4 for two, 8 for three, 16 for four. Pingala also gave a way to list every pattern in a fixed order, and a way to find any pattern from its place in the list. That is very like the way computers write numbers with only two signs.
- e.g. A line of 8 syllables has 256 possible patterns of light and heavy.
- e.g. A switchboard with 5 switches, each on or off, has 32 settings.
- e.g. Scholars are unsure of Pingala's dates. Guesses range over several centuries, and many place him about the 3rd or 2nd century BCE.
- **Historians of mathematics, such as Kim Plofker:** Pingala's listing is a true system for patterns of two kinds, the first known. It was made for poetry and was not used as a way of writing numbers.
- **Some popular writers:** They say Pingala invented the binary numbers of computers. That goes too far: he ordered patterns of syllables and did not do arithmetic with them.
### The Meru Prastara: a triangle of numbers that counts combinations · *defined*
**Definition:** The Meru Prastara is a triangle of numbers in which each number is the sum of the two above it. Row n lists how many ways there are to choose 0, 1, 2 and up to n things from n.

Take lines of 4 syllables. How many have no heavy syllable? Just 1. Exactly one heavy? 4. Exactly two? 6. Three? 4. All four? 1. The row is 1, 4, 6, 4, 1, and it adds up to 16. Pingala hinted at a way to get such rows. In the 10th century CE the commentator Halayudha spelt it out. Write 1 at the top. Below, write each number as the sum of the two numbers above it. He called the triangle Meru Prastara, the staircase of Mount Meru. The same triangle was drawn in Persia and China, and in Europe it carries the name of Blaise Pascal, who wrote about it in 1654.
- e.g. The first row is 1. The next rows are 1, 1 and then 1, 2, 1 and then 1, 3, 3, 1 and then 1, 4, 6, 4, 1.
- e.g. Row 6 is 1, 6, 15, 20, 15, 6, 1, which holds Sushruta's taste mixtures.
- e.g. Each row adds up to double the row above: 2, 4, 8, 16.
- **School books in most countries:** They call it Pascal's triangle, after the French thinker who proved many of its properties.
- **Historians of mathematics:** Halayudha in India, al-Karaji in Persia about 1000 CE and Jia Xian in China about 1050 CE all described it centuries before Pascal. No one person owns it.
### Virahanka's count: rhythms measured in beats give 1, 2, 3, 5, 8, 13 · *defined*
**Definition:** The number of ways to fill n beats using one-beat and two-beat pieces is the sum of the numbers for n minus 1 beats and n minus 2 beats.

Poets in Prakrit, the everyday languages of old India, counted a short syllable as 1 beat and a long one as 2. A new question arose: in how many ways can a line of a fixed number of beats be filled? For 1 beat there is 1 way. For 2 beats, 2 ways: short-short, or long. For 3 beats, 3 ways. For 4 beats, 5. Then 8, 13, 21. Each number is the sum of the two before it. The reason is neat. Every pattern ends in a short or in a long. Remove a final short, and a pattern one beat shorter is left. Remove a final long, and a pattern two beats shorter is left.
- e.g. A mridangam player filling 8 beats with one-beat and two-beat strokes has 34 patterns to choose from.
- e.g. Virahanka wrote the rule about 1,300 years ago. Gopala and the Jain monk Hemachandra restated it in about 1135 CE and 1150 CE.
- e.g. The numbers also show up in living beings. The spirals of a sunflower head or a pineapple usually number 8, 13, 21 or 34.
- **Most school books:** They call these the Fibonacci numbers, after Leonardo of Pisa, who wrote of them in Italy in 1202 CE with a puzzle about rabbits.
- **Parmanand Singh, an Indian historian of mathematics, in 1985:** He showed from the old texts that Virahanka, Gopala and Hemachandra all gave the rule before 1202. Some mathematicians now say Virahanka numbers or Hemachandra numbers.
### A kolam is built from a few moves, and a few moves give a vast number of designs · *defined*
**Definition:** A grammar, in mathematics, is a small set of rules for joining pieces. Applied again and again, the rules generate a whole family of patterns.

Each morning many women in Tamil Nadu draw a kolam at the doorstep: a line that loops around a grid of dots. The drawer uses only a few moves at each dot, such as curving left, curving right or crossing. By the multiplication rule, a few choices at each of 25 dots give more designs than anyone could draw in a lifetime. In the 1970s Gift Siromoney, Rani Siromoney and Kamala Krithivasan, working in Chennai, studied kolams as a kind of language. They wrote rules that generate whole families of kolams, and their work helped to found the computer science of pictures.
- e.g. If a drawer had just 3 possible moves at each of 9 dots, that would allow up to 19,683 designs, though not all of them close into a neat loop.
- e.g. Kolam drawers carry these rules in their hands and memory, with no written formula.
- e.g. Weavers of Kanchipuram silk combine a small stock of border motifs into saris that rarely repeat.
### An exact arrangement and an outside look are different things, and one look can hide many arrangements · *defined*
**Definition:** A microstate is one exact arrangement of every piece. A macrostate is what can be told from outside, such as 'five heads and five tails'. Many microstates can share one macrostate.

Lay 10 coins in a row. An exact record, such as 'heads, tails, tails, heads', is a microstate. There are 1,024 of them. Now stand back and report only the number of heads. That is a macrostate, and there are just 11: from 0 heads to 10. The Meru Prastara tells how the 1,024 are shared out. Its tenth row reads 1, 10, 45, 120, 210, 252, 210, 120, 45, 10, 1. So 'all heads' is one single arrangement, and 'five heads' is 252 different ones. If every exact row is equally likely, 'five heads' turns up 252 times as often as 'all heads'.
- e.g. A teacher who knows only that 'half the class is absent' does not know which children are away. Very many lists of names fit that report.
- e.g. The temperature of a tumbler of water is an outside look. An enormous number of exact arrangements of water molecules give the same reading.
- e.g. An earlier lesson on entropy counts the rows for 4 and 6 coins by hand.
### With many pieces, nearly every arrangement looks the same from outside · *defined*
**Definition:** As the number of pieces grows, the share of arrangements that lie close to an even mix rises towards the whole.

With 10 coins, rows with 4, 5 or 6 heads make up about two-thirds of all rows. With 100 coins, rows with 40 to 60 heads make up about 96 in every 100. With 10,000 coins, rows with 4,800 to 5,200 heads, which is within 4 in a hundred of an exact half, make up more than 9,999 in every 10,000. The uneven rows are still there. They have simply become a vanishing share. A spoonful of air holds a number of molecules with about 20 digits. For numbers like that, 'the air is evenly spread' covers so nearly all the arrangements that nobody will ever see anything else.
- e.g. Stir sugar into tea and it spreads evenly. The arrangements with all the sugar in one corner exist, and they are far too few ever to turn up.
- e.g. The air in your room could, by the rules of motion, all gather in one half. For that, every one of an enormous number of molecules would have to be on the same side at once.
- e.g. This is why a drop of ink in water spreads and does not gather again.
### Boltzmann's count: entropy tracks the number of digits in the number of arrangements · *defined*
**Definition:** Entropy is a measure of how many exact arrangements fit what is seen from outside. It rises with the logarithm of that number, which is roughly its count of digits.

In the 1870s the Austrian physicist Ludwig Boltzmann proposed that entropy, a quantity engineers already measured in steam engines, is really a count of hidden arrangements. But the counts are absurdly large, and they multiply. Two dice together have 6 times 6 arrangements. Engineers' entropy adds: two tanks of steam have twice the entropy of one. Boltzmann's answer was the logarithm. In plain words, a logarithm counts how many digits a number has. Multiply two numbers, and their digit-counts roughly add. So entropy is like the number of digits in the number of ways. The formula is carved on his gravestone in Vienna.
- e.g. One thousand has 4 digits and one lakh has 6. Multiply them and you get 10 crore, which has 9 digits, close to 4 plus 6.
- e.g. The form of the formula on the gravestone was written out by Max Planck.
- e.g. In Boltzmann's day leading scientists such as Ernst Mach doubted that atoms existed at all, so counting their arrangements seemed like counting ghosts.
- **Ludwig Boltzmann:** Heat and entropy are the visible results of countless atoms in motion. Count the arrangements and the laws of heat follow.
- **Ernst Mach and Wilhelm Ostwald, in the 1890s:** Science should describe only what can be observed. Nobody had seen an atom, so a theory built on atoms was a guess. Experiments on tiny jiggling grains after 1905 changed most minds.
### Every exact order is equally rare, and 'tidy' is a small club that we have named · *defined*
**Definition:** In a fair shuffle each exact order has the same chance. An order seems special only when it belongs to a small group that people can recognise or describe.

A new pack runs ace to king in each suit. After a good shuffle, the chance of getting that exact order back is 1 in a number with 68 digits. Here is the surprise. The chance of the jumbled order that you actually got was exactly the same. Any one order is as rare as any other. So why are we amazed by one and bored by the other? Because we have names for only a few orders: 'sorted', 'all the reds first', 'alternating'. All the rest fall under one word, 'jumbled'. Tidy orders are not less likely one by one. There are just very few of them.
- e.g. In 1814 the French mathematician Pierre-Simon Laplace gave this example: letter tiles found spelling CONSTANTINOPLE. That order is no rarer than any other. We suspect a person arranged them because meaningful orders are so few.
- e.g. A lottery ticket numbered 111111 has the same chance as 583027, yet few people would buy it.
- e.g. A row of heads and tails that looks 'random' is one exact row, as rare as ten heads in a row.
### Most orders cannot be described in fewer words than it takes to list them · *idea*
What makes an order 'tidy'? In the 1960s Ray Solomonoff, Andrei Kolmogorov and Gregory Chaitin each reached the same idea. An order is tidy if it can be described briefly. 'Ace to king in each suit' is six words for 52 cards. A jumbled order has no short description. You must read out all 52 cards. Counting shows why nearly all orders are like that. There are far fewer short descriptions than there are orders, so there are not enough short descriptions to go round. Scientists have several working definitions of 'random' and no final one. A row that passes every known test for randomness may still follow a rule nobody has spotted.
- e.g. The digits of pi look patternless and pass tests of randomness, yet a short computer program can print them. So they are tidy in this sense.
- e.g. A photograph of a plain blue sky makes a small computer file, and a photograph of gravel makes a large one, because gravel has no short description.
- **Andrei Kolmogorov and Gregory Chaitin:** The disorder of a thing is the length of its shortest full description. This can be defined exactly, though it cannot always be worked out.
- **Physicists who follow Boltzmann:** Disorder is a count of arrangements that share an outside look. It depends on what we measure, and not on any description in words.
### One shuffle leaves a fingerprint: rising runs · *defined*
**Definition:** A rising run is a set of cards that can be read off in counting order in one pass from left to right. A sorted packet has 1 rising run, and each riffle shuffle can at most double the number.

A riffle shuffle cuts a packet in two and lets the halves fall together. The cards of each half stay in their old order among themselves. So after one riffle of a sorted packet, you can pick out one half reading left to right, and then the other. That is 2 rising runs, never more. After two riffles there are at most 4, and after three at most 8. A well-mixed packet of 10 has about 5 or 6 runs on average. Of the 36,28,800 orders of 10 cards, only 1,014 have two runs or fewer. So after one riffle the packet looks jumbled, yet it sits inside a tiny corner of all the possible orders.
- e.g. The order 1, 6, 2, 7, 3, 8, 4, 9, 5, 10 looks mixed. Read off 1, 2, 3, 4, 5 in one pass and 6, 7, 8, 9, 10 in a second: 2 runs.
- e.g. Card magicians use this. After a volunteer riffles a pack once or twice and moves one card, the magician finds the card that breaks the runs.
- e.g. For a full pack, one riffle can reach fewer orders than a 16-digit number, out of a 68-digit number of orders.
### How many shuffles mix a pack? Seven, by one measure, and it depends on what 'mixed' means · *debated*
In 1992 Dave Bayer and Persi Diaconis worked out how fast riffle shuffles mix 52 cards. Diaconis had been a travelling magician before he became a mathematician. They used a model of the riffle made in 1955 by Edgar Gilbert and Claude Shannon, and they counted rising runs. Their answer: for the first five shuffles the pack stays far from mixed. Around the seventh it suddenly becomes close to mixed. In 2000 Lloyd Trefethen and Nick Trefethen measured 'mixed' in another way, by how much information about the old order is left. By that measure six shuffles do most of the work. The overhand shuffle, where clumps drop from hand to hand, needs thousands of rounds.
- e.g. Casinos took note. Many now use machines or more shuffles than before.
- e.g. Spreading the cards face down and swirling them about a table mixes a pack well in about a minute, according to Diaconis's tests.
- **Dave Bayer and Persi Diaconis:** Ask how well a perfect guesser could still profit from the old order. By that test, seven riffles are needed for 52 cards.
- **Lloyd Trefethen and Nick Trefethen:** Ask how much information about the old order remains. By that test, six are about enough. The answer depends on the question.
### Could a mixed thing ever return to tidy? Poincaré, Zermelo and Boltzmann · *debated*
In 1890 the French mathematician Henri Poincaré proved something startling. A closed box of moving particles, left for long enough, must come back almost exactly to where it started. So the ink should one day gather into a drop again. In 1896 Ernst Zermelo used this against Boltzmann: if everything returns, he said, entropy cannot always rise. Boltzmann agreed that a return is possible. Then he worked out the waiting time. For even a thimble of gas it has more digits than there are atoms in the thimble. Compare your packet of 20 cards, which would take about 7,700 crore years of shuffling. Science has no final definition of time. This argument shows only that some waits are longer than any clock has run.
- e.g. With 3 slips, the sorted order comes back about once in 6 shuffles. With 10, about once in 36 lakh.
- e.g. In very small systems of a few molecules, scientists do see entropy dip for a moment and recover.
- **Ernst Zermelo, in 1896:** A law of nature should have no exceptions. If the starting state must return, then 'entropy always rises' is not a true law.
- **Ludwig Boltzmann:** The second law is a law of overwhelming odds. A return is allowed and will never be seen, because the wait is beyond all imagining.
### Is 'messy' in the world, or in how we choose to describe it? · *debated*
Entropy counts the exact arrangements that fit an outside look. But who chooses what to look at? Sort a pack by colour only, and 'reds then blacks' is tidy. Look at the numbers as well, and the same pack is jumbled. In 1957 the American physicist Edwin Jaynes argued that entropy measures our missing information. It depends on which features we decide to track. Most physicists accept part of this and resist the rest. A steam engine's output does not change with what its driver knows. Heat flows from a hot tumbler to a cold hand whether or not anyone is watching. In physics an 'observer' means anything that measures, such as a thermometer, and not a mind.
- e.g. A room that looks messy to a visitor may be in an exact order known to its owner, who can find any book at once.
- e.g. Two gases that we cannot tell apart count as 'already mixed'. If a new test tells them apart, the calculated entropy of mixing changes.
- **Edwin Jaynes:** Entropy is a measure of what we do not know about the exact arrangement, given what we chose to measure.
- **Many working physicists and engineers:** Entropy can be measured with a thermometer and a heater. Any careful person gets the same number, so it belongs to the thing and not to the person.
### Counting ways keeps secrets safe: a longer password beats a fancier one · *defined*
**Definition:** The strength of a password is the number of possible passwords of its kind, because a guesser may have to try them all.

A password of 8 small letters can be any of 26 multiplied by itself 8 times, about 20,900 crore possibilities. A fast computer can try them all quite soon. What makes a password stronger? Use capitals and digits as well, and each place has 62 choices. The count rises about a thousand times. Now keep to small letters and make it 12 long instead. The count rises about four and a half lakh times. Length wins, because each extra place multiplies the whole count again. In 1948 Claude Shannon measured information the same way that Boltzmann measured entropy: by the number of digits in the count of possibilities.
- e.g. Four random common words make a password that is long, easy to remember and hard to guess.
- e.g. A password taken from a dictionary word is weak, because guessers try the few lakh real words first.
- e.g. A 4-digit PIN is protected by the bank's limit of three wrong tries, since 10,000 is a small count.
### Living cells use the multiplication rule to make millions of defenders from a few hundred pieces · *defined*
**Definition:** Combinatorial joining is the way certain defence cells cut and join a few gene pieces, chosen from several sets, so that each cell makes a different antibody.

Your body can make antibodies, which are defence molecules, against germs it has never met. For years this was a puzzle. A person has only about 20,000 genes, and can make many millions of different antibodies. In 1976 the Japanese scientist Susumu Tonegawa found the answer. In each young defence cell, the gene for an antibody is put together from pieces. One piece is picked from each of several sets, and the pieces are joined. A few hundred pieces, multiplied together, give roughly 20 lakh combinations. Small changes made at the joins raise the number far higher. Each cell then carries one kind of antibody, and the cells whose antibody fits an invader multiply.
- e.g. Three sets of roughly 40, 25 and 6 pieces give about 6,000 versions of one half of an antibody. A second half adds a few hundred more choices, and the two counts multiply.
- e.g. DNA is written in 4 chemical letters. A stretch only 10 letters long can be any of 10,48,576 sequences.
- e.g. Tonegawa received a Nobel Prize in 1987.
### Boltzmann's daring guess, and the 'lone observer' problem that sank it · *idea*
If messy arrangements so outnumber tidy ones, why is the universe not a plain, even soup? In 1895 Boltzmann offered a guess, crediting his assistant, a Dr Schuetz. Perhaps the universe is mostly soup, and endlessly old. By chance, a region sometimes falls into order, and we live in one such lucky patch. Counting defeats the idea. A small patch of order is enormously more common than a large one. So a chance patch just big enough for one observer, with false memories of a wide world, would be far more common than a real ordered universe. Almost no physicist believes we are such lone observers. So the tidy start of the universe needs another explanation, and none is agreed.
- e.g. In a row of coins, a chance run of 5 heads is common, and a chance run of 50 heads almost never happens.
- e.g. Arthur Eddington made the counting objection in 1931. In 2004 Andreas Albrecht and Lorenzo Sorbo gave the problem its popular name, the Boltzmann brain.
- **Ludwig Boltzmann, in 1895:** Our ordered world may be a rare chance dip in an endless disordered universe.
- **Most cosmologists today:** The counting shows that chance dips cannot explain a whole ordered universe. The orderly beginning is a fact that still awaits a cause.
- **Roger Penrose:** The beginning was special in a precise way, with gravity smooth everywhere. Some deeper law, not yet found, must have required it.
### Seven ways of saying from three: Jain thinkers counted viewpoints too · *defined*
**Definition:** From n things, the number of ways to choose one or more is 2 multiplied by itself n times, minus 1.

Jain philosophers taught that a thing can be described truly from more than one standpoint. A pot 'is', as clay. It 'is not', as a cloth. And some of its nature cannot be put into words. From these three basic statements they built exactly seven. There are the three alone, the three pairs, and all three together. That is 3 plus 3 plus 1. It is the same count as choosing one or more things from three: 2 times 2 times 2, minus the empty choice. Sushruta's 63 mixtures of six tastes follow the same rule. So an ancient rule of careful speech and an ancient rule of medicine rest on one piece of counting.
- e.g. From three toppings you can make 7 different dosas with at least one topping.
- e.g. The teaching of seven statements is called saptabhangi, and Samantabhadra's Aptamimamsa is one early text that sets it out.
- e.g. From 4 basic statements the same rule would give 15, and from 5 it would give 31.
- **Jain teachers:** The seven statements guard against claiming the whole truth from one side. Each begins with 'in some way'.
- **Critics in other Indian schools, such as Shankara:** To say that a thing both is and is not seemed to them a contradiction, and no better for being said seven ways.

## Mostly agreed
- A perfect riffle shuffle, done eight times, returns a pack of 52 cards to its starting order. *How we know:* In a perfect riffle the pack is cut exactly in half and the cards interleave one by one, with the top card staying on top. The path of every card can be traced, and all 52 return after eight rounds. Skilled card handlers can perform it. So a very neat shuffle does not mix at all.
- In a group of 23 people, it is more likely than not that two share a birthday. *How we know:* With 23 people there are 253 different pairs, counted by the 'choose 2' rule. Multiplying out the chance that every pair misses gives a little under half, so a match has a chance of about 51 out of 100.
- The spirals on sunflower heads, pine cones and pineapples usually come in Virahanka's numbers. *How we know:* Counts by botanists over more than a century find 8, 13, 21, 34 or 55 spirals in most specimens, with some exceptions. Growing tips that place each new seed at a fixed turn from the last produce these counts.
- Random-looking is not the same as random. *How we know:* When people are asked to write a 'random' row of heads and tails, they switch too often and avoid long runs. Statisticians can tell such made-up rows from real tosses by counting the runs.

## How we found out
**Pingala, Virahanka, Mahavira, Halayudha, Hemachandra, Parmanand Singh, About the 3rd century BCE to 1985.** For a long time, school books around the world gave the counting triangle to Blaise Pascal of France, and the numbers 1, 2, 3, 5, 8 to Leonardo of Pisa, called Fibonacci. The idea that these began in Europe was easy to believe. European books were the ones that later mathematicians read, and few of them knew Sanskrit or Prakrit. The Indian work had begun with poetry. Pingala, perhaps around the 3rd or 2nd century BCE, counted patterns of long and short syllables. Virahanka, about the 7th century CE, found the adding rule for beats. Halayudha, in the 10th century CE, drew the Meru Prastara. Mahavira, about 850 CE, gave the rule for choosing. Hemachandra restated Virahanka's rule about 1150 CE. Fibonacci's book came in 1202 CE, and Pascal's in 1654. In 1985 the Indian scholar Parmanand Singh set the texts side by side in an international journal of the history of mathematics. Since then many historians have accepted that the Indian prosodists came first.  
*What people believed before:* People held that the counting triangle and the 1, 2, 3, 5, 8 numbers were first found in Europe. It was believable because the European books were the ones later scientists read. The dated Indian texts on verse show the same rules centuries earlier.

## Challenging perspectives
- **Entropy is a measure of our missing information, and not a property that things have by themselves.** (Edwin Jaynes, 1957; *debated*)  
  For: The count of arrangements depends on which features we choose to track, and new knowledge can change the calculated entropy.  
  Against: Engines, melting ice and stars behave the same whoever is watching, and careful measurers agree on the number.
- **Our orderly universe is a chance dip in an endless disordered one.** (Ludwig Boltzmann, 1895; *rejected*)  
  For: Given endless time, every arrangement, however rare, turns up somewhere.  
  Against: Small dips vastly outnumber large ones, so we should then expect to be a single lone observer, and nothing we see suggests that.
- **Pingala invented the binary numbers used by computers.** (Writers of popular articles; *minority*)  
  For: He listed patterns of two kinds in a fixed order and gave rules to convert between a pattern and its place.  
  Against: He did not write numbers that way or do arithmetic with them. The link to computers is a likeness that later readers noticed.
- **Seven riffle shuffles are needed to mix a pack.** (Dave Bayer and Persi Diaconis, 1992; *debated*)  
  For: By their measure the pack is far from mixed until about the seventh shuffle.  
  Against: By another reasonable measure six do most of the work, and real hands do not riffle like the model.

## Roots
We have been learning how to count arrangements, and why the messy ones win. Now we ask what this tells us about the words 'messy' and 'tidy', and about what you are made of.

**Deep truth.** After one riffle, the ten slips looked jumbled to your eye. Yet you counted only 2 rising runs. Only 1,014 of the 36,28,800 possible orders have so few. So the slips looked mixed long before they were mixed. 'Messy' was a report from your eye, and the count told a different story.  
*Habit it breaks:* We call a thing 'mixed', 'messy' or 'random' at a glance, as if those were plain properties like its colour. The glance is a judgement about what we can recognise. The test shows old order still sitting inside something that looks jumbled.  
*Evidence:* In the Shuffle Fingerprint Test, the number of rising runs was at most 2 after one riffle and at most 4 after two. It usually reached 5 or 6, the number for a well-mixed packet, only after about five riffles or more.

- *who am i:* Your body is made of the same few kinds of atom as air, water and soil. What makes you is their arrangement, one among a number of possible arrangements too large to write. You keep that arrangement going every minute by eating, breathing and mending.
- *what is life:* A living cell uses the counting rules. From a few hundred gene pieces your defence cells build millions of different antibodies. Life makes endless variety by rearranging a small stock of parts, and then keeps the arrangements that work.
- *what is this world:* A handful of kinds of particle, arranged in different ways, gives rock, rain, a kolam and a crow. The world's variety lies in the arranging. Why the arrangement began so tidy is a question nobody has answered.

Thirty-four rhythms come from two strokes. Twenty lakh antibodies come from a few hundred pieces. Every order of a pack comes from the same 52 cards. In each case the pieces are few and shared, and the difference between one thing and another is only how the pieces sit. A rhythm and its neighbour on the list, or you and the air you breathe out, are the same stock arranged two ways. That is a plain result of counting. It points further. If all variety is one stock rearranged, then the many things of the world are one thing appearing in many orders. Consciousness is that one ground, and each arrangement arises within it. Many scientists do not take this last step, and their view is given below.

- **A chapter of the Tao Te Ching on how the Way gives rise to the many things:** The chapter says that the Way gives rise to one, then to two, then to three, and from three to all the many things. (The passage describes variety growing from very few beginnings. The multiplication rule shows how fast that can happen: two strokes give 34 rhythms in eight beats, and three choices at nine dots give thousands of designs.)
- **The Vaisheshika school, founded on the sutras of Kanada, as explained by its later teacher Prashastapada:** All the variety of material things arises from a few kinds of tiny, partless atoms. They join first in pairs, and the pairs join in threes, and the groups keep joining up to the things we see. (This is an account of the world as combinations. It matches the lesson's finding that a small stock of pieces, joined in different ways, is enough for endless different things.)
- **Lucretius, On the Nature of Things, books 1 and 2, written in Rome in the 1st century BCE:** The poet compares atoms to the letters of the alphabet. The same few letters, placed in different orders, make all the different words of his poem. (The lesson counts exactly this: the letters of KOLAM make 120 orders, and 4 chemical letters make every gene.)
- Science (settled): With very many pieces, nearly all possible arrangements look alike from outside, which is why mixed things stay mixed.
- Science (open): Why the universe began in a highly ordered arrangement is unexplained.
- Other view, Jacques Monod, a French biologist, in 'Chance and Necessity', 1970: Living beings, people included, are arrangements that chance threw up and that the laws of chemistry kept. Nothing lies behind the arranging. The universe did not have us in mind, and whatever meaning there is, people must make for themselves.
- Practice, Hear the count in the rain (3 min): Sit with your child where you can hear a mixed sound: traffic, rain, a fan, birds. Say: 'Close your eyes. For one minute, listen for anything that repeats.' After a minute say: 'Now listen for a minute to the sounds that do not repeat at all.' Then ask: 'Which was easier to hold on to? Which was there more of?'
- Ask: What in your room looks messy and is really in an order that someone knows?
- Ask: If you and a tree are built from the same few kinds of atom, what is the difference between you?
- Ask: When you call something 'random', what have you checked?

## Deep and big questions
- *deep:* Your jumbled order of ten slips was exactly as unlikely as the sorted order. So why did only one of them surprise you? (hint: Ask what you would have had to say to describe each order to a friend.)
- *deep:* If you find letter tiles on a table spelling a word, you are sure a person arranged them. What exactly makes you sure? (hint: Count roughly how many of all the possible orders spell anything.)
- *deep:* A messy room is in one exact arrangement, and so is a tidy room. Is 'messy' a fact about the room or about the person looking? (hint: Imagine the owner who knows where everything is, and then a visitor.)
- *big:* Every tune that will ever be played on eight notes already has a place in a list that could be counted. Does that make composing a kind of finding? (hint: Think about the difference between knowing how many doors there are and knowing which is worth opening.)
- *deep:* The rules of motion allow all the air in your room to gather in one corner. Is it right to say this 'cannot' happen? (hint: Ask what you mean by 'cannot', and how long you would be willing to wait.)
- *big:* Pascal's name is on a triangle that Halayudha described 600 years earlier. Who should a discovery be named after? (hint: Think of the first to find it, the first to prove things about it, and the one whose book others read.)
- *big:* You are one arrangement of atoms among an unimaginable number of possible ones. What kept the atoms in that arrangement today? (hint: Think about eating, breathing and mending, and where the mess goes.)
- *deep:* If tidy arrangements are so few, how did the universe come to start in one? (hint: Boltzmann tried 'by chance'. Look at why that failed, and ask what other kinds of answer there could be.)

## Story: Thirty-Four Ways to Fill Eight Beats
*A made-up story set in Mylapore, Chennai. The teacher and the children are imagined. What is real: filling 8 beats with one-beat and two-beat strokes can be done in exactly 34 ways and 16 beats in 1,597, the rule was written by Virahanka and later by Hemachandra, and some kinds of crickets and fireflies do keep time together with no leader.*

On Saturday mornings Sharada akka taught mridangam on a terrace in Mylapore, under a roof of coconut thatch. That day she did not ask anyone to play. She drew eight short lines on the slate.

'Eight beats,' she said. 'You may fill them with only two strokes. Ta takes one beat. Dhim takes two. How many different ways are there to fill all eight?'

'Sixteen,' said Imran at once. He was ten, and he liked to be first.

Kayal, who was nine, did not guess. She began to write them out. Ta ta ta ta ta ta ta ta. Dhim ta ta ta ta ta ta. Ta dhim ta ta ta ta ta. After twelve lines she could no longer tell which ones she had already written.

'You are both starting at the wrong end,' said Sharada akka. 'Start small. One beat?'

'Only ta,' said Kayal. 'One way.'

'Two beats?' 'Ta ta, or dhim. Two ways.' 'Three?'

The morning crows were loud on the parapet, and the smell of filter coffee came up the stairs from the flat below. They worked it out on the floor with pebbles and bottle caps. A pebble was ta, and a cap was dhim. Three beats: three ways. Four beats: five ways.

Kayal stared at the slate. 'One, two, three, five. Three is one and two. Five is two and three.'

'Why should it be?' asked Sharada akka. She waited.

It was Imran who saw it. 'Every pattern has to end in something. If it ends in ta, cover the ta, and what is left fills one beat fewer. If it ends in dhim, cover that, and what is left fills two beats fewer. So the count for five beats is the count for four and the count for three, added.'

Then it went quickly. Eight. Thirteen. Twenty-one. Thirty-four. Kayal checked the eight-beat answer by laying out every pattern in pebbles and caps, and the rows covered half the terrace floor.

'Thirty-four ways to fill eight beats,' said Sharada akka. 'A poet called Virahanka wrote down that rule about thirteen hundred years ago, for long and short syllables. A Jain monk, Hemachandra, wrote it again later. The world calls the numbers by the name of an Italian who came after them both.'

Imran had gone quiet. Then he said, 'For sixteen beats the rule gives one thousand five hundred and ninety-seven. I worked it out. So every pattern anyone will ever play is already on the list. Nobody makes anything. They only pick.'

Sharada akka pulled the mridangam on to her lap and played one of the thirty-four. It lurched like a cart with a broken wheel. She played another. It cantered like a horse. 'Counting told you how many doors there are,' she said. 'It did not tell you which rooms are worth entering. And my own teacher thought the horse was dull. Ears differ.'

Kayal wanted to test this. She shook four pebbles and two caps in her hands and laid them in a row with her eyes shut, then clapped what they said. She did it ten times. Nine came out as mush. One was nearly a rhythm.

'So most of them are mush,' she said. 'The ones you would know again are only a few.'

Just then a drum began somewhere down the street. Dhim ta ta dhim ta ta. Dhim ta ta dhim ta ta. Kayal lifted her head. 'Someone is practising.'

'How do you know it is someone?' asked Sharada akka. 'You cannot see them.'

'Because it came twice the same. Pebbles would not do that.'

'Rain on a tin roof keeps time for a while,' said Imran. 'Nobody chooses that.'

'And there are crickets who all sing on the same beat through the night,' said Sharada akka, 'with no teacher and no slate.'

Kayal looked at her row of pebbles and caps, and then at the street. She had been certain. A pattern meant a chooser. Now she was less sure. When something tidy turns up among so many untidy possibilities, does it always mean that someone chose it?

**For the parent:** Among all the ways to fill a rhythm, the ones a listener would know again are a small few. That is why a repeated pattern makes us think of a cause. But rain and crickets make patterns too, so the cause need not be a person who chose.

- Ask: Imran said nobody makes a rhythm, they only pick one from the list. What would you say to him?
- Ask: Kayal's random rows were mostly mush. Who decides what counts as mush?
- Ask: What would you want to check before deciding whether a pattern was made by a chooser, by a rule of nature, or by chance?

## Games
### g1 · Pattern Hunt: find all 13 ways to fill six beats (20 min)
- **rules:** A short piece S lasts 1 beat. A long piece L lasts 2 beats. A pattern must add up to exactly 6 beats. S S L L is allowed, since 1 + 1 + 2 + 2 = 6. S S L S is not allowed, since it adds up to 5.; On your turn toss a coin. Heads, your new pattern must begin with S. Tails, it must begin with L.; Write a pattern that begins with the right piece, adds to exactly 6 beats, and is not already on the score sheet.; The player on your left checks it. Do the beats add to 6? Is it new? Playing alone, check it yourself. If yes, write it on the next line and score 1 point. If not, cross it out and your turn ends.; If you cannot find a new pattern for your coin toss, say 'pass'. Your turn ends and nobody loses a point.; The game ends when the sheet has 13 patterns. If five full rounds pass without a new pattern, turn over the key card and write down the missing patterns together. Nobody scores for these.; Points are only a tally of who found which pattern. The first players have a better chance, since many patterns are still waiting early on. So nobody wins a prize. The whole family wins together when all 13 are found. Playing alone, count the tosses you needed to find all 13.; There are 8 patterns that begin with S and 5 that begin with L. When a coin toss says L and all the L patterns are found, pass. With good players, all 13 patterns usually take about 17 turns in all.
- **Printable score sheet: Score sheet, to copy by hand: 13 numbered lines, and a column for the name of the player who found each pattern:** Lines 1 to 13, each with room for a pattern such as S S L S. [picture]; A column for the player's name. [picture]; A row at the bottom for each player's total. [picture]
- **Printable cards: The key card: all 13 patterns, to be turned over only at the end:** S S S S S S [picture]; S S S S L [picture]; S S S L S [picture]; S S L S S [picture]; S S L L [picture]; S L S S S [picture]; S L S L [picture]; S L L S [picture]; L S S S S [picture]; L S S L [picture]; L S L S [picture]; L L S S [picture]; L L L [picture]
- **g1s1 (4 min)**  
  *Parent does:* Draw the score sheet with 13 numbered lines. Write the key card on a separate sheet, face down. Toss a coin to see who goes first.  
  *Parent says:* Short is one beat and long is two beats. How many beats must each pattern have?  
  *Child mode:* Draw the score sheet. Write the key card and put it face down.
  - Note: Use a folded slip marked S and L instead of a coin if you prefer.
- **g1s2 (14 min)**  
  *Parent does:* Play by the rules. Toss, find a pattern, have it checked, and write it on the sheet. Look for a way to find all the patterns, so that none is missed.  
  *Parent says:* How could you be sure you have found every pattern that begins with S? Is there a system?  
  *Child mode:* Toss the coin. Write a pattern that begins with the right piece and adds to 6.
  - Note: A player who lists the patterns in a system, such as always putting S first and then L, will find them more easily. Let the children find this out for themselves.
- **g1s3 (2 min)**  
  *Parent does:* When all 13 are found or the five-round rule applies, turn over the key card and compare. Count 1, 2, 3, 5, 8, 13 in your head: the number of patterns for 1 to 6 beats.  
  *Parent says:* Each count is the sum of the two before it. Why?  
  *Child mode:* Check the key card. Count the patterns.
  - Note: Every pattern ends in a short or a long piece. Remove a final short piece and a pattern of 5 beats is left, of which there are 8. Remove a final long piece and a pattern of 4 beats is left, of which there are 5. So 8 + 5 = 13.

## Experiments
### e1 · The Shuffle Fingerprint Test: how many riffles before the starting order is lost? (52 min)
- **question:** How many rising runs are left in a row of ten slips after 1, 2, 3 and up to 7 riffle shuffles?
- **predict:** Guess how many riffles it will take before the starting order cannot be found any more. Say why you think so.
- **fair test:** The ten slips, the way of splitting the row and the way of counting runs stay the same. Only the number of riffles changes, from 1 to 7. The test is run three times from the sorted row, because each coin toss differs. A practice round comes first, to check that the counting is right.
- **safety:** Keep small slips and coins away from children under 5, who may swallow them. If anyone swallows something, call 112 first.
- **record:** Fill in the table. Work out the average for each number of riffles. Write what I think, what I saw, and why. Then write one thing that ten slips cannot tell us about a whole pack of cards.
- **results table:** Riffles | Runs in Run 1 | Runs in Run 2 | Runs in Run 3 | Average
- **e1s1 (5 min)**  
  *Parent does:* Cut ten slips of paper about the size of a postage stamp. Write the numbers 1 to 10 on them, one on each slip. Lay them in a row from left to right in order, 1 first.  
  *Parent says:* Today you will shuffle ten slips again and again, and count one thing each time. Which will look more mixed after one shuffle, in your view? Why?  
  *Child mode:* Number ten slips from 1 to 10. Lay them in order in a row.
  - Ask: How many riffle shuffles do you think it will take before you cannot find the starting order any more? Why? (good: Gives a number such as 7 and a reason, such as 'each shuffle moves slips about'.; Says one shuffle already looks mixed, and wonders if that is true.)
  - Note: Ask the child for a guess about how many shuffles it takes before the starting order can no longer be found.
- **e1s2 (8 min)**  
  *Parent does:* Learn the riffle by the row method. Split the row into the left 5 slips and the right 5 slips, and slide the two halves apart. Build a new row, left to right: toss a coin. Heads, take the leftmost slip from the left half. Tails, take the leftmost slip from the right half. Put it at the right end of the new row. When one half is empty, add the rest of the other half in order. This is one riffle.  
  *Parent says:* Each half keeps its own order. The coin only decides how the two halves are woven together. Why does each half keep its order?  
  *Child mode:* Split into two halves. Toss a coin for each slip to build a new row.
  - Note: Instead of a coin, use two folded slips marked L and R in a bowl and put the slip back each time.
  - Think: After one riffle, can you still see long runs of the starting order?
- **e1s3 (6 min)**  
  *Parent does:* Learn to count rising runs. Look at the row. Find slip 1 and put a finger on it. Look for slip 2. If slip 2 is to the right of slip 1, you are still in the same run. If slip 2 is to the left, a new run begins. Go on in the same way to 3, 4, 5 and up to 10. Count the runs. Practise with the sorted row, which has 1 run. Then riffle once and count again.  
  *Parent says:* A rising run is a set of slips you can read in counting order, left to right, in one pass. A sorted row has 1 run. How many runs does your row have after one riffle?  
  *Child mode:* Count the rising runs. A sorted row has 1 run. Riffle once and count again.
  - Note: This is the practice round. The result after one riffle should be 2 runs or fewer. If your child counts more than 2, check the count together, or check that the halves kept their order.
- **e1s4 (10 min)**  
  *Parent does:* Run 1. Lay the slips in order. Riffle once and count the rising runs. Write the count in the table. Riffle again on the new row and count. Go on until you have riffled 7 times, writing the count after each riffle.  
  *Parent says:* After each riffle, count the runs and write the number. Does the count go up every time?  
  *Child mode:* Run 1: riffle 7 times. Count and write the runs after each riffle.
  - Note: Splitting is always into the left 5 and right 5 of the current row. After one riffle there are at most 2 runs, after two riffles at most 4, and after three at most 8. If you find more, recount.
  - Think: Why can the count never be more than twice the count of the step before?
- **e1s5 (16 min)**  
  *Parent does:* Runs 2 and 3. Start again from the sorted row each time. Do all 7 riffles and write the counts. With three people, each person can do one run at the same time. Write all counts in the table.  
  *Parent says:* Do it again from the start. Will the counts be the same as Run 1, or different?  
  *Child mode:* Do Run 2 and Run 3 from the sorted row. Write the counts.
  - Note: The counts vary from run to run, because each coin toss is different. A program check of this method gave average counts of about 2.0, 3.3, 4.3, 4.8, 5.1, 5.3 and 5.4 after 1 to 7 riffles. A fully mixed row of 10 slips averages 5.5.
- **e1s6 (7 min)**  
  *Parent does:* For each number of riffles, find the average of your three counts. Write the averages in the last column. Write three sentences: what I think, what I saw, why. Finish with: what can ten slips not tell us about a whole pack?  
  *Parent says:* After how many riffles did the average stop climbing very much? What can ten slips not tell us about a full pack of 52 cards?  
  *Child mode:* Work out the average for each row. Write what you think, what you saw and why.
  - Note: The averages should climb quickly and then level off near 5 or 6, which is what a fully mixed row gives. With only ten slips and three runs the later counts wobble, so the levelling shows only in the averages. A full pack needs more riffles, and the answer depends on what we mean by mixed.
  - Think: If one shuffle looks mixed to the eye, why does the count say it is not?

## Activities
### a1 · Build the Meru Prastara: ten rows of a triangle (19 min)
- **record:** Keep the triangle. Ring the row sums, and write one thing you noticed.
- **a1s1 (6 min)**  
  *Parent does:* Write 1 at the top. In the next row write 1 1. In every row after that, write 1 at each end, and fill the middle by adding the two numbers just above. Build rows up to row 5: 1 5 10 10 5 1.  
  *Parent says:* The first row is row 0. Each new number is the sum of the two above it. Can you predict row 4 before you add?  
  *Child mode:* Write the first rows. Add two neighbours to make each new number.
  - Note: Row 4 is 1 4 6 4 1 and row 5 is 1 5 10 10 5 1. Check each addition.
- **a1s2 (8 min)**  
  *Parent does:* Build rows 6 to 10. Check by adding each row: the sums are 1, 2, 4, 8, 16, 32, 64, doubling each time. Write the sum beside each row.  
  *Parent says:* What do you notice about the row sums? Why do they double?  
  *Child mode:* Build rows 6 to 10. Write the sum beside each row.
  - Note: Row 6 is 1 6 15 20 15 6 1. Row 10 is 1 10 45 120 210 252 210 120 45 10 1. The sums are powers of 2, so row 10 adds to 1,024.
- **a1s3 (5 min)**  
  *Parent does:* Use your triangle. In row 6, the number in place 3 (counting 0, 1, 2, 3) is 20. It tells how many ways there are to choose 3 things from 6. Use row 10 to find how many ways there are to choose 4 things from 10. Then check one small case with real objects, such as choosing 2 of 4 spoons.  
  *Parent says:* Why does the number in row 6, place 3, count the ways to choose 3 things from 6?  
  *Child mode:* Use row 10 to find how many ways there are to choose 4 of 10 things.
  - Note: Choosing 4 from 10 is 210 ways. Check: 10 × 9 × 8 × 7 ÷ 24 = 210.
  - Think: Why does each number count the ways to choose, and not only the sum of two numbers above it?
### a2 · How many codes? Locks and passwords (20 min)
- **record:** Keep the list of codes. Write the five counts and the time to try all 4-wheel codes.
- **a2s1 (6 min)**  
  *Parent does:* Draw a lock with two wheels, each with the digits 1, 2, 3 and 4. List every possible code in a grid with four rows and four columns. Count them. Then guess how many codes a three-wheel lock with the same digits would have. Check by listing the codes that begin with 1.  
  *Parent says:* Two wheels with 4 digits each. Use the multiplication rule: how many codes? What will a third wheel do?  
  *Child mode:* List every code of a two-wheel lock. Count them.
  - Note: There are 4 × 4 = 16 codes. A third wheel multiplies by 4 again, so 4 × 4 × 4 = 64.
- **a2s2 (8 min)**  
  *Parent does:* Work out these counts with the multiplication rule. A bicycle lock has 3 wheels of digits 0 to 9: how many codes? A school bag lock has 4 wheels of digits 0 to 9: how many? How many 4-digit codes have no repeated digit? A password has 8 small letters: how many passwords?  
  *Parent says:* Each wheel multiplies the count by 10. How many for 3 wheels? For 4?  
  *Child mode:* Count the codes of a 3-wheel lock, a 4-wheel lock, a lock with no repeats, and an 8-letter password.
  - Note: 3 wheels: 1,000 codes. 4 wheels: 10,000 codes. No repeated digits: 10 × 9 × 8 × 7 = 5,040. 8 small letters: 26 × 26 × 26 × 26 × 26 × 26 × 26 × 26 = 2,08,82,70,64,576, about 20,900 crore.
- **a2s3 (6 min)**  
  *Parent does:* Work out how long a person would need to try every 4-wheel code if they tried one code every 3 seconds. Give the answer in hours and minutes. Then say why a lock with 4 wheels is much harder to guess than one with 3.  
  *Parent says:* Ten thousand codes at 3 seconds each. How long is that?  
  *Child mode:* Work out how long it takes to try every 4-wheel code at 3 seconds each.
  - Note: 10,000 × 3 = 30,000 seconds, which is 8 hours and 20 minutes. A thief would on average need half of it. This only shows why more wheels help.
  - Think: Is a longer password always better, or does a person need to remember it?
### a3 · Sixty-three mixtures of six tastes (19 min)
- **record:** Keep the table. Write the total and the pattern you noticed.
- **a3s1 (5 min)**  
  *Parent does:* Write the six tastes on six cards: sweet, sour, salty, hot, bitter and dry. These are the six tastes named in the Sushruta Samhita, an old Indian book of medicine. A mixture is any group of one or more tastes. List all mixtures of one taste, then of two tastes.  
  *Parent says:* How many mixtures of one taste? How many of two tastes? Is 'sweet and sour' the same mixture as 'sour and sweet'?  
  *Child mode:* Write the six taste cards. List the mixtures of 1 taste and of 2 tastes.
  - Note: There are 6 mixtures of one taste and 15 of two. Order does not matter. Use paper cards only. No food is needed.
- **a3s2 (10 min)**  
  *Parent does:* List the mixtures of 3 tastes. Then use the multiplication idea to find the counts for 4, 5 and 6 tastes without listing them all. Fill in the table of sizes 1 to 6.  
  *Parent says:* Is there a pattern in the counts 6, 15, 20, 15, 6, 1? Where have you seen these numbers?  
  *Child mode:* List the mixtures of 3 tastes. Work out the other counts. Add them up.
  - Note: The counts are 6, 15, 20, 15, 6, 1, which is row 6 of the Meru Prastara without its first 1. They add to 63.
- **a3s3 (4 min)**  
  *Parent does:* Add the counts. The total is the number of mixtures that can be made from six tastes. Then guess how many mixtures can be made from three tastes, and check by listing.  
  *Parent says:* Why is the total 63 and not 64?  
  *Child mode:* Add the counts. Predict and check for three tastes.
  - Note: The total is 63, because the 64th choice would be using no taste at all. For three tastes the count is 7. Jain thinkers used this count of 7 for the ways of speaking about a thing.
  - Think: Why does adding one more taste double the number of mixtures, nearly?

## Projects
### p1 · My Counting Book of Ways: five days, five questions (75 min, 5 days)
- **record:** Keep the book. Write the five counts on the inside of the back cover.
- **schedule:** day 1: Make page 1 on outfits and the multiplication rule. (15 min); day 2: Make page 2 on the orders of four friends. (15 min); day 3: Make page 3 on choosing two fruits from five. (15 min); day 4: Make page 4 on the patterns of five beats. (15 min); day 5: Make the cover and the last page, and read the book aloud. (15 min)
- **p1s1 (15 min)**  
  *Parent does:* Day 1. Page 1: outfits. A child has 3 shirts and 2 pairs of shorts. Draw all the outfits and count them. Then find your own choices, such as 3 curries and 4 rotis, and write the multiplication.  
  *Parent says:* How many outfits are there? How can you find the number without drawing every one?  
  *Child mode:* Make page 1. Draw outfits and write the multiplication.
  - Note: 3 × 2 = 6 outfits. Ask the child to invent a second example from home, such as dosas and chutneys.
- **p1s2 (15 min)**  
  *Parent does:* Day 2. Page 2: orders. Four friends line up for a photo. Draw some of the orders, and work out how many there are using 4 × 3 × 2 × 1.  
  *Parent says:* How many choices for the first place? For the second?  
  *Child mode:* Make page 2. Work out the orders of 4 friends.
  - Note: 4! = 24 orders. The child need not draw them all.
- **p1s3 (15 min)**  
  *Parent does:* Day 3. Page 3: choosing. A tiffin box holds 2 fruits chosen from 5. List every pair, with a different symbol for each fruit. Count them. Then check by 5 × 4 ÷ 2.  
  *Parent says:* Is mango with banana the same tiffin as banana with mango?  
  *Child mode:* Make page 3. List every pair of 2 fruits from 5.
  - Note: There are 10 pairs.
- **p1s4 (15 min)**  
  *Parent does:* Day 4. Page 4: beats. A line of 5 beats can use short (1 beat) and long (2 beat) pieces. List every pattern and count them. Check that the count is the sum of the counts for 3 and 4 beats.  
  *Parent says:* What do you notice about 2, 3, 5, 8? Where have you seen it?  
  *Child mode:* Make page 4. List every 5-beat pattern.
  - Note: There are 8 patterns for 5 beats. They are S S S S S, S S S L, S S L S, S L S S, L S S S, S L L, L S L, L L S.
- **p1s5 (15 min)**  
  *Parent does:* Day 5. Make a cover with a title and a small kolam. Add a last page: 'What I noticed about counting ways'. Bind the book and read it aloud to someone at home.  
  *Parent says:* What did you notice that is the same across all the pages?  
  *Child mode:* Make a cover. Write the last page. Bind the book.
  - Note: Praise the book for what it shows, not for neatness.
  - Think: Where else in your day can you ask 'How many ways?'

## Challenges
### ch1 · A lock with at least a lakh of codes (45 min)
- **problem:** Design a bag lock with at most 4 wheels that gives at least 1,00,000 codes. Show with a paper model that its symbols are easy to read from arm's length. There is more than one good answer.
- **safety:** Keep paper scraps, tape and clips away from children under 5, who may swallow them. If anyone swallows something, call 112 first.
- **your turn:** Design your own lock and test it with three people. How many codes does it give? Would you choose it for your own bag, or would you rather have a shorter code you can remember?
- **constraints:** A lock may have at most 4 wheels.; The symbols on a wheel must be big enough to read from arm's length. Test this with at least three people.; The code must be easy to set.; Write the number of codes with the multiplication rule, and check it with a calculator.
- **general:** Make the wheel carry 18 symbols (digits and letters A to H) so that 4 wheels give 1,04,976 codes.; Use three wheels of 26 letters and one wheel of 10 digits: 26 × 26 × 26 × 10 = 1,75,760 codes.; Use 4 wheels of 20 symbols each, such as 10 digits and 10 small pictures: 20 × 20 × 20 × 20 = 1,60,000 codes.
- **creative:** Give each wheel pictures, not letters, such as a fish or a flower, so that children can read the wheel.; Make the wheels of different sizes, with 12 symbols on one and 18 on another.; Use a code that is a short word, with letters on the wheels.
- **ch1s1 (10 min)**  
  *Parent does:* Work out the number of codes for a lock with 4 wheels of 10 digits. Then find how many symbols each wheel would need to give at least 1,00,000 codes. Try 18 symbols per wheel, and write 18 × 18 × 18 × 18.  
  *Parent says:* How many codes do 4 wheels with 10 symbols give? How many more do we need? What would give us a lakh?  
  *Child mode:* Count the codes of a 4-wheel lock with 10 digits. Try 18 symbols on each wheel.
  - Note: 4 wheels of 10 digits give 10,000 codes. 4 wheels of 18 symbols give 1,04,976 codes, which is more than a lakh. 5 wheels of 10 digits give exactly 1,00,000, but need 5 wheels.
- **ch1s2 (20 min) · grown-up needed**  
  *Parent does:* Cut a strip of card and mark 18 equal spaces along it. Write the digits 0 to 9 and the letters A to H, one in each space. Make the symbols as big as you can. Measure how wide each space is. Also make a strip with only 10 digits, using the same strip length.  
  *Parent says:* With 18 symbols the spaces are narrower. Does this make the symbols harder to read?  
  *Child mode:* Make a strip with 18 symbols and a strip with 10 digits. Measure each space.
  - Note: A grown-up cuts the card with blunt scissors. A strip 18 centimetres long gives spaces of 1 centimetre for 18 symbols and 1.8 centimetres for 10 symbols.
- **ch1s3 (15 min)**  
  *Parent does:* Ask three people to read symbols from each strip at arm's length, and say which strip is easier to read. Write what they say. Decide on a design, and write the number of codes by the multiplication rule.  
  *Parent says:* Is the 18-symbol wheel still easy to read? Would you choose it?  
  *Child mode:* Ask three people to read each strip. Choose a design.
  - Note: Ask only about the strips, never about anyone's eyesight. Different designs can be right: more wheels, more symbols, or both.
  - Think: How many tries could a thief make in a minute? What would you change about your design?

## Worksheets
### Counting the ways (core) (core, 15 questions)
1. (fill) A cook has 4 rice dishes and 3 curries. She serves one of each. How many different meals are there? ____  
   **Answer:** ['12']. *Why:* 4 × 3 = 12. Each of the 4 rice dishes can go with any of the 3 curries.
2. (fill) Four books on a shelf can stand in ____ different orders.  
   **Answer:** ['24']. *Why:* 4 × 3 × 2 × 1 = 24. There are 4 choices for the first place, 3 for the next, then 2, then 1.
3. (mcq) What is 7 × 6 × 5 × 4 × 3 × 2 × 1?  
   Options: 49 / 720 / 5,040 / 1,000  
   **Answer:** 5,040. *Why:* This is 7 factorial, the number of orders of 7 different things. It is 5,040. 720 is 6 factorial, and 49 is only 7 × 7.
4. (truefalse) Choosing 2 fruits from 4 for a tiffin gives 12 different tiffins, because the order of choosing matters.  
   **Answer:** False. *Why:* The answer is 6. Mango then banana is the same tiffin as banana then mango, so each pair was counted twice. 12 ÷ 2 = 6.
5. (match) Match each word to its meaning.  
   **Answer:** factorial → the count of orders of a row of different things; combination → a choice in which the order does not matter; microstate → one exact arrangement of every piece; macrostate → what can be told from outside, such as the number of heads. *Why:* Each word names one way of counting or describing. Factorial and combination count, and microstate and macrostate describe an arrangement.
6. (order) Put these in order from the smallest to the largest.  
   **Answer:** ['2 factorial', '3 factorial', '4 factorial', '5 factorial']. *Why:* 2! = 2, 3! = 6, 4! = 24, 5! = 120. Each step multiplies by a larger number than the one before.
7. (sort) Does the order matter? Sort each situation.  
   **Answer:** lining up four friends for a photo → Order matters; picking two friends to play a game → Order does not matter; a three-digit lock code → Order matters; choosing three mangoes from a basket → Order does not matter. *Why:* A photo and a lock code change when the order changes. A game pair and a handful of mangoes do not.
8. (count) Add the row 1, 4, 6, 4, 1 (row 4 of the Meru Prastara). What is the sum?  
   **Answer:** 16. *Why:* 1 + 4 + 6 + 4 + 1 = 16, which is 2 × 2 × 2 × 2. Each row doubles the sum of the row before.
9. (fill) Short pieces last 1 beat and long pieces 2 beats. A line of 3 beats can be filled in ____ ways.  
   **Answer:** ['3']. *Why:* The ways are S S S, S L and L S. For 1 beat there is 1 way, for 2 beats there are 2, and for 3 beats there are 3.
10. (mcq) Each syllable of a line of 4 syllables is light or heavy. How many different lines are there?  
   Options: 16 / 8 / 4 / 24  
   **Answer:** 16. *Why:* Each of 4 places has 2 choices, so 2 × 2 × 2 × 2 = 16. Pingala asked this kind of question more than 2,000 years ago.
11. (write) In your own words, say the difference between an exact arrangement and an outside look.  
   **Answer:** An exact arrangement says where every piece is, such as the exact heads and tails in a row of coins. An outside look says only something like 'three heads', which many exact rows fit.. *Why:* A strong answer says that one outside look fits many exact arrangements.
12. (draw) Draw all the exact rows of two coins, and group them by the number of heads.  
   **Answer:** Four rows: H H, H T, T H and T T, grouped as 2 heads (1 row), 1 head (2 rows) and 0 heads (1 row).. *Why:* The groups show that one outside look, one head, hides 2 exact rows.
13. (perspective) Is a messy room messy in the room, or only in the eye of the person who looks?  
   **Answer:** Answers vary. A strong answer notes that 'messy' depends on what we choose to look at, as well as on the room itself.. *Why:* Both views are fair. Counting arrangements helps only after we say what counts as tidy.
14. (truefalse) A packet of slips in sorted order has exactly 1 rising run.  
   **Answer:** True. *Why:* All the slips can be read off in counting order in one pass from left to right, so there is 1 run.
15. (mcq) A row reads 3 1 2 4 5. How many rising runs does it have?  
   Options: 1 / 3 / 5 / 2  
   **Answer:** 2. *Why:* Slips 1 and 2 can be read in one pass. Then 3 sits to the left of 2, so a new run starts. 3, 4 and 5 are in order. That makes 2 runs.
### Rows, runs and big numbers (stretch) (stretch, 15 questions)
1. (fill) Choosing 3 things from 5, with order not mattering: 5 × 4 × 3 ÷ 6 = ____.  
   **Answer:** ['10']. *Why:* 5 × 4 × 3 = 60, and the 3 chosen things can be put in 6 orders, so 60 ÷ 6 = 10.
2. (count) Use row 7: 1 7 21 35 35 21 7 1. In how many ways can you choose 2 things from 7?  
   **Answer:** 21. *Why:* The place for 2 in row 7 is 21. Check: 7 × 6 ÷ 2 = 21.
3. (write) Explain why the number of ways to fill 5 beats is the sum of the numbers for 4 beats and 3 beats.  
   **Answer:** Every pattern for 5 beats ends in a short piece or a long piece. Remove a final short piece and a pattern of 4 beats is left. Remove a final long piece and a pattern of 3 beats is left. So the count for 5 is the count for 4 plus the count for 3.. *Why:* A strong answer uses the last piece of the pattern to split the patterns into two groups.
4. (mcq) With 100 coins, about 96 of every 100 exact rows have between 40 and 60 heads. What does this tell us?  
   Options: Every row has 50 heads / Nearly every exact row looks like an even mix from outside / Rows with 40 heads cannot happen / A mixed row is rarer than a sorted one  
   **Answer:** Nearly every exact row looks like an even mix from outside. *Why:* The outside look 'near half and half' fits the great majority of exact rows. This is why mixed things are the usual outcome.
5. (count) How many different exact rows can 7 coins make, when each coin shows heads or tails?  
   **Answer:** 128. *Why:* 2 × 2 × 2 × 2 × 2 × 2 × 2 = 128. Each coin doubles the count.
6. (fill) How many exact rows of 6 coins have exactly 2 heads? ____  
   **Answer:** ['15']. *Why:* Choose which 2 of the 6 places hold heads: 6 × 5 ÷ 2 = 15.
7. (order) Put these rows of 4 slips in order, from the fewest rising runs to the most.  
   **Answer:** ['1 2 3 4', '2 1 4 3', '4 3 2 1']. *Why:* 1 2 3 4 has 1 run. 2 1 4 3 has 3 runs. 4 3 2 1 has 4 runs, since every slip must go back to the left.
8. (truefalse) A riffle shuffle can turn a sorted row into a row that still has only 1 rising run.  
   **Answer:** True. *Why:* If every slip of the left half is dropped before any slip of the right half, the order does not change. This is rare, but it can happen.
9. (write) 'Reds then blacks' looks tidy in a sorted pack. Why does that order look less special if you also use the numbers?  
   **Answer:** 'Tidy' depends on what we choose to describe. By colour only, the order is rare. By colour and number, it is one order out of an enormous number, like any other.. *Why:* A strong answer says that tidy depends on the description we choose.
10. (mcq) Which is the best reason to say 'tidy is a small club that we have named'?  
   Options: Tidy orders are lucky / Mixed orders are impossible / Tidy orders are sorted by a machine / Only a few orders have a short, easy description  
   **Answer:** Only a few orders have a short, easy description. *Why:* Every exact order is equally likely in a fair shuffle. A few seem special because we can describe them in a few words.
11. (count) A password has 4 small letters. How many different passwords can be made?  
   **Answer:** 456976. *Why:* 26 × 26 × 26 × 26 = 4,56,976. Each place has 26 choices.
12. (fill) A packet of 8 different slips can be put in ____ different orders.  
   **Answer:** ['40,320']. *Why:* 8 × 7 × 6 × 5 × 4 × 3 × 2 × 1 = 40,320.
13. (truefalse) The triangle of numbers called Meru Prastara was drawn only in India.  
   **Answer:** False. *Why:* The same triangle was drawn in Persia and China, and in Europe it carries the name of Blaise Pascal. Halayudha spelt it out in India in the 10th century CE.
14. (perspective) Is the sorted order of a pack special?  
   **Answer:** Answers vary. A strong answer sees that every exact order has the same chance, and that we notice the ones with a short description.. *Why:* Both views are fair. The sorted order is special in how we describe it, and is not special in its chance.
15. (draw) Draw the first five rows of the Meru Prastara, from the row with one 1 down to row 4.  
   **Answer:** The rows are 1, then 1 1, then 1 2 1, then 1 3 3 1, then 1 4 6 4 1. Each number is the sum of the two above it.. *Why:* Each number is the sum of the two above it, with 1 at each end.
### Hard questions about counting (challenge) (challenge, 15 questions)
1. (perspective) Could a mixed thing ever come back to tidy? Three scientists gave answers.  
   **Answer:** Answers vary. A strong answer says that the return is possible in principle and that the wait is beyond any lifetime.. *Why:* All three answers have part of the truth. The argument led physicists to say that the law of mixing is about chances.
2. (write) Letter tiles on a table spell a word. You are sure a person arranged them. What makes you sure?  
   **Answer:** Of all the ways to place the tiles, very few spell a word. A random pile would almost never give one. So the arrangement is described by a short rule, and it is far more likely that someone made it than that chance did.. *Why:* A strong answer notes that few of the possible arrangements make a word.
3. (mcq) A test row of 10 slips has 2 rising runs. Which statement is fairest?  
   Options: It is a perfectly mixed row / It cannot be a riffle / It has been shuffled at least 7 times / It is probably close to the starting order  
   **Answer:** It is probably close to the starting order. *Why:* Only 1,014 of the 36,28,800 orders of 10 slips have 2 runs or fewer. So the row is probably close to the starting order.
4. (count) A hall has 23 people, and every pair shakes hands once. How many handshakes?  
   **Answer:** 253. *Why:* 23 × 22 ÷ 2 = 253. Each pair is counted once.
5. (write) Why is a longer password better than a fancier one? Use numbers.  
   **Answer:** Each extra place multiplies the number of passwords by the number of symbols. A password of 8 small letters has 26 choices in each of 8 places, and a password of 9 has 26 times as many. Adding a type of symbol only changes the 26 to a larger number.. *Why:* A strong answer says that each extra place multiplies the count, and a bigger set of symbols helps less than adding places.
6. (mcq) From 3 viewpoints, how many different statements can you make, if each statement uses one or more viewpoints?  
   Options: 3 / 7 / 6 / 8  
   **Answer:** 7. *Why:* The rule is 2 × 2 × 2 − 1 = 7, because each viewpoint is in or out and the empty choice is not allowed. Jain thinkers made this count of seven ways of speaking.
7. (fill) Adding one more card to a packet of 10 cards multiplies the number of orders by ____.  
   **Answer:** ['11']. *Why:* 11 factorial is 11 × 10 factorial, so the count is multiplied by 11.
8. (write) Every tune on eight notes has a place in a countable list. Is composing then a kind of finding?  
   **Answer:** One view: the tune was there in the list, and the composer finds it. Another: the list is only counting, and a composer chooses and gives it meaning. A strong answer gives a reason for each view and says which they prefer.. *Why:* A strong answer gives both views with reasons.
9. (fill) Five tiles A to E are put in a row. In how many orders is A first? ____  
   **Answer:** ['24']. *Why:* Put A first. The other 4 tiles can go in the remaining places in 4 × 3 × 2 × 1 = 24 orders.
10. (truefalse) After many riffles, the average number of rising runs in a row of 10 slips levels off near 5 or 6.  
   **Answer:** True. *Why:* A fully mixed row of 10 slips has an average of 5.5 runs. The counts approach this value and then stay close to it.
11. (fill) Work out 16 × 15 × 14 × 13 ÷ 24. This counts the ways to choose 4 things from 16: ____  
   **Answer:** ['1,820']. *Why:* 16 × 15 × 14 × 13 = 43,680. Divided by the 24 orders of 4 things, it is 1,820.
12. (write) Boltzmann's count uses the number of digits of the number of arrangements. Why use the digits and not the number itself?  
   **Answer:** The numbers are so huge that they are hard to say. The number of digits is small and easy to compare, and it grows steadily as the number of arrangements is multiplied.. *Why:* A strong answer says that digits make a huge number manageable.
13. (perspective) Pascal's name is on the triangle in Europe. Indian scholars described it earlier. How should schoolbooks credit it?  
   **Answer:** Answers vary. A strong answer says that credit should follow the evidence, and that naming several people is fair and accurate.. *Why:* Credit follows the evidence. Many cultures found the same triangle, and each deserves a mention.
14. (mcq) Antibodies are made from a few hundred pieces, yet there are millions of kinds. Why?  
   Options: Choices from several sets multiply, as in a tiffin menu / Each piece is a different antibody / The body makes only a few / The pieces are copied perfectly  
   **Answer:** Choices from several sets multiply, as in a tiffin menu. *Why:* If one piece is chosen from each of several sets, the numbers of choices multiply, so a few hundred pieces give millions of different defenders.
15. (write) Plan a fair test of how many riffles 20 slips need. Say what you keep the same.  
   **Answer:** Keep the way of splitting, the way of counting runs and the number of slips the same. Change only the number of riffles. Do at least three runs and use the average, since each run differs.. *Why:* A strong answer changes only the number of riffles and uses several runs.

## Videos
- **The Virahāṅka– Fibonacci Numbers!** (Khan Academy India, 9 min) id `tIOo7qySqEw`: To see how the Virahanka numbers grow one step at a time, long before Fibonacci wrote his book. *Check:* 
- **The Best (and Worst) Ways to Shuffle Cards** (Numberphile, 9 min) id `AxJubaijQbI`: To see how a riffle shuffle mixes a pack in layers, and why the way you shuffle matters. *Check:* 
- **What is entropy? - Jeff Phillips** (TED-Ed, 5 min) id `YM-uykVfq_E`: To hear why entropy is a count of the many ways energy and particles can be arranged. *Check:* 

## Quiz
1. (mcq) A bus can go from Tambaram to Guindy by 3 different roads, and from Guindy to Adyar by 4 different roads. How many different ways are there to travel from Tambaram to Adyar by way of Guindy?  
   Options: 7 / 12 / 16 / 24  
   **Answer:** 12. *Why:* Each of the 3 roads to Guindy can be followed by any of the 4 roads on. That is 3 × 4 = 12. If you chose 7, you added the choices, which is what we do when only one leg is chosen.
2. (mcq) Six runners finish a race, with no ties. How many different finishing orders are possible?  
   Options: 720 / 36 / 120 / 6  
   **Answer:** 720. *Why:* 6 × 5 × 4 × 3 × 2 × 1 = 720. There are 6 choices for first place, 5 for second, then 4, then 3.
3. (mcq) Why does the number of orders of a row grow so fast as the row gets longer?  
   Options: Each new item adds the same number / The orders repeat / Bigger rows are tidier / Each new item multiplies the count by a bigger number than before  
   **Answer:** Each new item multiplies the count by a bigger number than before. *Why:* Adding a 10th item multiplies by 10, adding an 11th by 11. Doubling would be slower.
4. (mcq) A class of 8 children must send a pair to a quiz. How many different pairs are possible?  
   Options: 16 / 56 / 28 / 14  
   **Answer:** 28. *Why:* 8 × 7 = 56 if the order of choosing mattered. A pair is the same pair either way round, so every pair was counted twice: 56 ÷ 2 = 28.
5. (mcq) A magazine says: 'Pingala invented the binary numbers used by computers.' Which reply is fairest?  
   Options: He ordered patterns of two kinds in a fixed order, but did not do arithmetic with them / He did invent them, exactly as computers use them / He never studied patterns of two kinds / Nobody before Europe used patterns of two kinds  
   **Answer:** He ordered patterns of two kinds in a fixed order, but did not do arithmetic with them. *Why:* Pingala gave a true system for listing patterns of two kinds, the first known, made for poetry. Writing numbers that way and calculating with them came later. The link to computers is a likeness that later readers noticed.
6. (mcq) A drop of ink spreads in a glass of water and never gathers into a drop again. Which counting idea explains this best?  
   Options: Ink is pushed away by water / Ink gathers again only when it is watched / Ink prefers the corners / Nearly all arrangements look evenly spread, and the gathered ones are a vanishing share  
   **Answer:** Nearly all arrangements look evenly spread, and the gathered ones are a vanishing share. *Why:* The gathered arrangements exist, but they are far, far fewer than the spread-out ones. With so many molecules, the spread look covers nearly all the arrangements, so that is what turns up.
7. (mcq) Why do we divide by 6 when we choose 3 things from 7 and the order does not matter?  
   Options: Because 3 times 2 is 6 / Because there are 6 things left over / Each group of 3 was counted 6 times, once for each order / To make the number smaller  
   **Answer:** Each group of 3 was counted 6 times, once for each order. *Why:* Counting orders gives 7 × 6 × 5 = 210. The same group of 3 appears in 6 orders, so divide by 6 to get 35.
8. (mcq) Why is 'half heads, half tails' the most likely outside look for 10 tossed coins?  
   Options: The coins prefer it / More exact rows fit it than fit any other look / Each coin must land that way / Exact rows with half heads are likelier  
   **Answer:** More exact rows fit it than fit any other look. *Why:* Every exact row is equally likely. The look '5 heads' fits 252 exact rows, more than any other look. That is why it is the most likely.
9. (mcq) Anil's password is 8 small letters. Rani's is 12 small letters. Whose password has more possibilities, and by about how much?  
   Options: They have the same number / Anil's, 4 times as many / Rani's, about 4 and a half lakh times as many / Rani's, 4 times as many  
   **Answer:** Rani's, about 4 and a half lakh times as many. *Why:* Each extra place multiplies the count by 26. Four extra places multiply it by 26 × 26 × 26 × 26, which is 4,56,976. If you chose 4 times, you added places and did not multiply.
10. (mcq) A drawer of kolams may choose from 4 moves at each of 6 dots. About how many different move-lists are possible, before dropping those that do not close into a loop?  
   Options: 4,096 / 24 / 1,296 / 10  
   **Answer:** 4,096. *Why:* Each of the 6 dots has 4 choices, so 4 × 4 × 4 × 4 × 4 × 4 = 4,096. If you chose 24, you multiplied 4 by 6, which counts the moves and not the places.
11. (mcq) A photograph of a plain blue sky makes a small computer file, and a photograph of gravel makes a large one. Why?  
   Options: Gravel has a short description / The blue sky can be described briefly, and gravel has no short description / Files are sorted by colour / The sky is brighter  
   **Answer:** The blue sky can be described briefly, and gravel has no short description. *Why:* A tidy picture can be described in a few words, so its file is small. Gravel has no short description, so you must list almost all of it. This is the idea of 'tidy' as 'briefly describable'.
12. (mcq) Which shuffle needs the most rounds to mix a pack of 52 cards?  
   Options: The riffle shuffle, which needs about 7 / They all need exactly 7 / Spreading the cards and swirling them, which needs about a minute / The overhand shuffle, which needs thousands of rounds  
   **Answer:** The overhand shuffle, which needs thousands of rounds. *Why:* In the overhand shuffle clumps of cards stay together, so the old order fades very slowly. The riffle works fast because it weaves the two halves together.

## Applications
- At a tiffin stall or a thali restaurant, count the choices on the menu and multiply to find how many different meals are possible. A menu of 4 dosas, 3 chutneys and 2 drinks gives 24.
- When you set a lock or a password, count the codes. Ask a grown-up how many wheels or letters would make it hard to guess, and what makes it easy to remember.
- At a festival, watch how many different kolam or rangoli designs are drawn on a street. Look for the few moves that make so many patterns.
- When a deck of cards is shuffled before a game, notice how many times the dealer shuffles. Think about how much of the old order is left.
- When a ticket-seller on a bus gives change from a few coins, count the ways to make the change. You can use short and long pieces in the same way as a rhythm.

## Spotted around us
- Look at a thali or a lunch box. Count the different choices of curry, vegetable and bread, and multiply to find how many different meals a cook could make.
- Find a lock on a gate, a school bag or a bicycle. Count the wheels and the symbols on each wheel, and work out the number of codes.
- Listen to a drum or a clap pattern, in a song or on the radio. Tap the beats and see how many long and short sounds make a bar.
- Watch someone shuffle a pack of cards. Notice how the halves fall together, and imagine reading off two rising runs.
- Look at a kolam on a doorstep. Find the dots, the moves around them, and see whether you can tell where the drawer started.
- Look at a row of children lining up for assembly. Think of how many different orders they could stand in, and how few of them look tidy.

## Open questions
- **Why did the universe begin in such an orderly arrangement?** Chance cannot explain it, by the counting argument. Several physicists have proposed deeper laws, and none has been tested.
- **Is entropy a property of things, or of what we know about them?** The count depends on which features are tracked, yet measured entropy is the same for every careful measurer. The two facts have not been fully reconciled.
- **What is the right definition of 'random'?** There are definitions by chance, by tests and by shortest description. They do not always agree, and the shortest description of an order cannot always be found.
- **How many different single-loop kolams can be drawn on a grid of a given size?** Exact counts are known only for small grids, found by computer search. No general formula has been found.

## Questions to ask kids
- If you had 5 shirts and 3 pairs of shorts, how many outfits? How could you check without drawing them all?
- Why does shuffling a pack once leave much of the old order?
- What is one thing in your day that has 'a few rules and a great many outcomes'?
- Which would you trust more for a bag lock: 3 wheels of letters, or 4 wheels of digits? Why?
- How could you tell if a row of slips has been shuffled well?
- Is a messy room messy in the room, or in the eye? What would you count?

## Jokes
- What do you call ten slips in every possible order? *A very long afternoon.*
- How many ways can four children sit on one bench? *Twenty-four, and they will try them all before the bell.*
- Why was the drummer never bored by eight beats? *Thirty-four patterns, and one very patient neighbour.*
- A girl shuffled ten slips once and said, 'Look how mixed they are!' What did her brother say? *'Count the runs before you boast.'*
- Why did the tiffin stall owner smile when he added a chutney? *It multiplied his menu. It did not merely add to it.*
- How many codes can you try in an afternoon? *Not as many as the lock has.*
- Why did the kolam artist never run out of designs? *She had a few rules and a great many ways to use them.*
- What did the mathematician say about the pack of cards? *'So many orders, so little time.'*

## Connected maths
- A packet of 10 slips has 36,28,800 possible orders. If you shuffle once every second and wait for one particular order, how many days would you expect to wait? **About 42 days.**. There are 86,400 seconds in a day. 36,28,800 ÷ 86,400 = 42. A packet of 12 slips has 12 times 11 as many orders, so the wait would be about 15 years. (queues `math.logic.counting-ways.L5`)
- There are 6 tastes. How many different mixtures of one or more tastes can be made? Show how the answer comes from row 6 of the Meru Prastara, which is 1, 6, 15, 20, 15, 6, 1. **63 mixtures.**. The counts for 1, 2, 3, 4, 5 and 6 tastes are 6, 15, 20, 15, 6 and 1. They add to 63. The whole row adds to 64, which is 2 multiplied by itself 6 times, and the extra 1 is the empty mixture. (queues `math.patterns.pascals-triangle.L5`)
- A password of 8 small letters has 26 × 26 × 26 × 26 × 26 × 26 × 26 × 26 choices. A password of 8 symbols from small letters, capitals and digits has 62 choices for each place. About how many times as many passwords is the second kind? **About 1,000 times as many.**. The first kind has about 20,900 crore passwords. The second has some 218 lakh crore. 218 lakh crore divided by 20,900 crore is about 1,045. (queues `math.number-sense.powers-and-roots.L5`)

## Song
Never the Same Way Twice (sci.order-chaos.L5): Topic-level song

## Links

## Things to buy
- [Plain paper, a pencil and a ruler](https://www.amazon.in/s?k=notebook+pen+set) (material): For the slips, the grids and the book. About ₹40 for everything. Used in e1, a1, a2, a3, p1, ch1. Use any copy-book and a school ruler.
- [A coin or two folded slips marked L and R](https://www.amazon.in/s?k=playing+coin+set) (material): For the riffle in the test and for the game. A one-rupee coin costs nothing if you have one. Keep it away from children under 5. Used in e1, g1. Fold two slips, mark L and R, and draw one from a bowl each time.
- [A pack of playing cards, optional](https://www.amazon.in/s?k=playing+cards+pack) (material): To try a real riffle shuffle after the slips. About ₹30 to ₹60. Used in e1. Use the ten slips only.
- [A simple calculator, optional](https://www.amazon.in/s?k=basic+calculator) (tool): To check big counts in the lock challenge. About ₹100 to ₹250. Used in a2, ch1. Use the calculator on a phone or work by hand.
- [A few sheets of thick card or an old cereal box](https://www.amazon.in/s?k=chart+paper+sheets) (material): For the lock strips and the cover of the book. About ₹10 a sheet, or free. Used in ch1, p1. Cut up a clean cardboard box.
- [A stapler or a needle and thread, for the book](https://www.amazon.in/s?k=small+stapler) (tool): To bind the counting book. A stapler costs about ₹60. Used in p1. Punch two holes and tie the pages with string.
- [Printing the game sheet and the worksheets](https://www.amazon.in/s?k=a4+paper+ream) (printing): About 6 sheets. A shop prints each sheet for ₹2 to ₹5. Used in g1, ws-core, ws-stretch, ws-challenge. Copy the score sheet by hand.

## Warm-up
- A shirt can be paired with any of 2 shorts. With 3 shirts, how many outfits? → 6. 3 × 2 = 6.
- How many orders can 3 different slips make? → 6. 3 × 2 × 1 = 6.
- True or false: a shuffled pack's exact order is as likely as any other. → True. Every exact order has the same chance.
- How many exact rows can 3 coins make? → 8. 2 × 2 × 2 = 8.
- How many rising runs does the row 1 2 3 have? → 1. It is sorted.
- What word means 'one exact arrangement of every piece'? → A microstate.

## Plan
- Start options: e1, story, big_questions, cards, g1, ch1
- Default order: intro → e1 → summary → terms → explanations → story → a1 → g1 → how_we_found_out → agreed → challenging → a3 → ch1 → big_questions → open_questions → roots → quiz → a2 → p1 → ws-core → ws-stretch → ws-challenge
- Core: e1, a1, g1

## Sources
- Bhaskara II, Lilavati, about 1150 CE, the section on permutations
- Mahavira, Ganita Sara Sangraha, about 850 CE
- Parmanand Singh, 'The so-called Fibonacci numbers in ancient and medieval India', Historia Mathematica, 1985
- Kim Plofker, Mathematics in India, 2009
- Gift Siromoney, Rani Siromoney and Kamala Krithivasan, 'Array grammars and kolam', Computer Graphics and Image Processing, 1974
- Dave Bayer and Persi Diaconis, 'Trailing the dovetail shuffle to its lair', Annals of Applied Probability, 1992
- Lloyd N. Trefethen and Lloyd M. Trefethen, 'How many shuffles to randomize a deck of cards?', Proceedings of the Royal Society A, 2000
- Ludwig Boltzmann, papers of 1877 and 1895 to 1896 on the statistical meaning of entropy and the reply to Zermelo
- Edwin Jaynes, 'Information theory and statistical mechanics', Physical Review, 1957
- Claude Shannon, 'A mathematical theory of communication', 1948
- Nobumichi Hozumi and Susumu Tonegawa, 'Evidence for somatic rearrangement of immunoglobulin genes', 1976
- Andreas Albrecht and Lorenzo Sorbo, 'Can the universe afford inflation?', Physical Review D, 2004
- Pierre-Simon Laplace, A Philosophical Essay on Probabilities, 1814
