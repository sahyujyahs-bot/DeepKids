# Brains and computers: nudged numbers, fooled machines and minds that type
`sci.mind.brains-and-computers.L5`

**Summary.** An artificial neuron is a tiny sum inside a computer. It adds its weighted inputs and fires when the total is big enough. Its weights can be nudged after each mistake, so it makes fewer mistakes. Real neurons are slow but work all at once. Brains of crows, octopuses and bees do hard jobs in very different ways, and nobody agrees whether any computer could have experience.

**Intro.** *Can a pile of beans and a simple rule sort ripe mangoes from hard ones? And is that the same as learning the way you do?* In the last lesson on the brain and nerves, you met neurons and heard that engineers copied some of their ideas. This lesson goes inside that copy. You will act out what one artificial neuron does, sorting mango cards with beans as your weights. You will test how fast you can pick up a new shape from one example. You will try to fool a scoring rule with paper cards. And you will meet people whose brain signals move robot arms and write their words. Everything works with paper, cards and beans, with no app. If you ever use an AI helper, do it with a grown-up nearby, and read the safety card first.

## Learning outcomes
0. Explain how an artificial neuron adds weighted inputs and fires when the total passes a threshold.
1. Describe how a perceptron learns by nudging its weights after each mistake.
2. Compare brains and computers in speed, working all at once and learning from few examples.
3. Explain how layers of artificial neurons find small features first and bigger patterns later.
4. Explain how a brain-computer interface turns movement signals into actions or words.
5. Discuss whether machines can be creative or fooled, using Lovelace, AlphaGo and the panda picture.

## Terms
- **Artificial neuron**: A tiny calculation inside a computer, loosely copied from a real neuron. It adds up its inputs and decides whether to fire. *e.g.* In the mango game, you acted as one artificial neuron.
- **Input**: A piece of information that goes into a calculation. *e.g.* The mango's softness score and smell score were the two inputs.
- **Weight**: A number that says how much one input counts. A big weight means that input matters a lot. *e.g.* If smell has weight 2 and softness has weight 1, smell counts twice as much.
- **Threshold**: The total that must be reached before an artificial neuron fires. *e.g.* In the mango game, the threshold was 6. A total of 6 or more meant ripe.
- **Perceptron**: An early program-and-machine built by Frank Rosenblatt in 1958. It changes its weights after each mistake, so that it makes fewer mistakes. *e.g.* You played a perceptron when you added or took away beans.
- **Training**: Showing a program many examples, with the right answers, and nudging its weights to make fewer mistakes. Here 'learning' means only this. *e.g.* Going through the 12 mango cards three times was your training.
- **Layer**: A row of artificial neurons that all take inputs from the row before and pass outputs to the row after. *e.g.* A network reading handwriting may have several layers between the picture and the answer.
- **Feature**: A small part or pattern that helps you recognise something, such as an edge, a curve or a corner. *e.g.* A loop at the top is a feature of the number 9.
- **Pixel**: One tiny square of colour in a digital picture. *e.g.* A phone photo is made of millions of pixels.
- **In parallel**: Done at the same moment by many workers, instead of one step after another. *e.g.* Four children adding five numbers each, all at once, are working in parallel.
- **Brain-computer interface**: A device that reads signals from the brain and turns them into actions, such as moving a cursor, a robot arm or words on a screen. *e.g.* A brain-computer interface helped Cathy Hutchinson lift a bottle of coffee with a robot arm.
- **Electrode**: A tiny wire or plate that picks up electrical signals. *e.g.* The BrainGate sensor had almost 100 hair-thin electrodes.
- **Motor cortex**: The strip of the brain that plans and sends out signals for moving the body. *e.g.* Sensors on the motor cortex can pick up a plan to move a hand, even if the hand cannot move.
- **Decoder**: A program that has been adjusted using many examples to match patterns of brain signals with movements or sounds, and turn them into actions or text. *e.g.* The decoder was adjusted, session by session, to match some patterns with 'move left' and others with 'grip'.
- **Program**: A list of steps that tells a computer exactly what to do. *e.g.* Ada Lovelace wrote a program for a machine that was never finished. Margaret Hamilton led the team that wrote the flight programs for the Apollo Moon missions.
- **Adversarial image**: A picture changed in a tiny, careful way that people cannot notice but that makes a machine give a wrong answer. *e.g.* A panda photo with a hidden pattern added was labelled a gibbon by a machine.
- **Go**: An old board game from China, played with black and white stones on a grid of 19 by 19 lines. *e.g.* In 2016 a Go program called AlphaGo, made by a team at DeepMind, played five games against Lee Sedol, one of the world's best players.
- **AI (artificial intelligence)**: Computer programs that find patterns in large amounts of numbers, words or pictures. They use the patterns to sort, predict or make new text, pictures or sounds. Science and philosophy do not agree on whether any program has experience of its own. *e.g.* A phone that turns your voice into typed words uses a pattern-finding program.
- **Experience**: The inner side of being alive: it feels like something to be you. Scientists and philosophers call it consciousness, and they do not agree on what has it or how it begins. *e.g.* You feel the heat of a sunny day. Whether a computer program feels anything at all is an open question.
- **Paralysis**: When signals from the brain no longer reach some muscles, so they cannot move, even though the person's mind is clear. *e.g.* After a stroke, Cathy Hutchinson could not move her arms and legs.

## Explanations
### An artificial neuron adds and compares · *defined*
**Definition:** An artificial neuron multiplies each input by a weight, adds them up, and fires if the total reaches a threshold.

An artificial neuron takes in a few numbers. It multiplies each one by its weight, which says how much that input counts. Then it adds the results. If the total reaches the threshold, the neuron fires and says yes. If not, it says no. In the mango game, softness had a weight and smell had a weight. A mango scoring 3 for smell with a smell weight of 2 added 6 to the total. That is all one artificial neuron does. Real neurons do far more, as you will see.
- e.g. A total of 7 with a threshold of 6 means fire.
- e.g. Doubling a weight makes that input count twice as much.
### A perceptron learns by nudging its weights · *defined*
**Definition:** A perceptron changes its weights a little after each wrong answer, until it makes as few mistakes as it can.

Frank Rosenblatt's perceptron of 1958 had its weights nudged after mistakes. When it said yes but the answer was no, the weights of the inputs that were switched on were made a little smaller. When it said no but the answer was yes, they were made a little bigger. When it was right, nothing changed. After many rounds, the weights settle where the mistakes stop. Here 'learning' means only this: the numbers change so that mistakes become fewer. You did this with beans. Nobody told you the rule. The beans ended up with smell counting more than softness.
- e.g. Wrong yes: take a bean away from each input that was on.
- e.g. Wrong no: add a bean to each input that was on.
### Layers find small features, then bigger patterns · *idea*
In 1980 Kunihiko Fukushima in Japan built a network called the neocognitron. He copied the layers that Hubel and Wiesel had found in the visual brain of cats. The first layer picked out tiny edges. The next joined edges into curves and corners. Later layers joined those into whole shapes. In 1989 Yann LeCun and his team trained a layered network to read handwritten postcode digits from the United States Postal Service. In 2009 Li Fei-Fei and her team built ImageNet, millions of pictures labelled by many online workers, which later networks used for practice.
- e.g. Edges, then curves, then a whole number 8.
- e.g. Lines, then eyes and a nose, then a face.
- **Kunihiko Fukushima:** Copying the brain's layers let a machine recognise a shape even when it moved or changed a little.
- **Yann LeCun:** Layers that learn their own features from many examples work better than features chosen by hand.
### Brains are slow but work all at once · *idea*
The fastest nerve signals travel at up to about 120 metres a second. A computer chip sends signals far faster and takes billions of steps each second. A neuron can fire only a few hundred times a second. Yet you can recognise a friend's face in under a second. In 1982 Jerome Feldman and Dana Ballard pointed out that this leaves room for only roughly 100 steps one after another. So the brain cannot work step by step. Billions of neurons must work in parallel.
- e.g. A chip takes billions of steps a second, one after another.
- e.g. Billions of neurons each do a little, all at the same moment.
- **Jerome Feldman and Dana Ballard:** Because neurons are slow, the brain must spread each job across a huge number of neurons working together.
- **Designers of modern computer chips:** Chips for artificial networks now also do thousands of small sums at once, borrowing the brain's trick.
### Brains come in many designs · *idea*
Brains are not all built like ours, and many do hard jobs. A honeybee has about a million neurons, yet bees can learn ideas such as 'same' and 'different', and tell other bees where flowers are by dancing. New Caledonian crows trim twigs and leaves into hooks to pull insects from holes. In a laboratory, a crow called Betty bent a straight piece of wire into a hook. An octopus has about 500 million neurons, and about two thirds of them are in her arms, so each arm can work partly by itself. None of these brains works like a computer chip, and they do not work like ours either. So 'the brain' is not one thing.
- e.g. A bee with a million neurons learns 'same' and 'different'.
- e.g. An octopus with most of her neurons in her arms.
- **Martin Giurfa and colleagues:** Small brains can learn ideas such as same and different, so a big brain is not always needed.
- **Binyamin Hochner:** An octopus's body and brain work as one design, with much of the control in the arms.
### Children learn from a few examples · *debated*
Show a child one picture of a strange new animal, and they can often spot others. Many picture programs need thousands of labelled pictures before they sort one new kind of thing well. In 2015 Brenden Lake and his team showed that people can learn a new handwritten letter from a single example. They built a program that also did well from one example. But how many examples does a child really get? A child takes in an endless flow of sights, sounds and touches every waking hour.
- e.g. One look at a new letter, and you can copy it.
- e.g. A machine reading cats may need thousands of cat photos.
- **Brenden Lake, Joshua Tenenbaum and their team:** People learn so fast because they build ideas about how things are made, not just patterns.
- **Yann LeCun:** By age four, a child's eyes have taken in a huge amount of information, so children are not learning from as little as it seems.
### Machines can be fooled by changes people cannot see · *defined*
**Definition:** An adversarial image is a picture changed slightly on purpose so that a machine gets it wrong while a person sees no difference.

In 2014 Ian Goodfellow and his team took a photo of a panda. A picture network said panda, but with only 57.7 percent confidence. They added a pattern so faint that people could not see it. The network now said gibbon, with 99.3 percent confidence. Pictures changed like this are called adversarial images. People are fooled by tricks too, such as optical illusions. But people are not fooled by these particular changes, so the program is using different clues from ours.
- e.g. A faint pattern turns panda into gibbon.
- e.g. A few stickers on a road sign can confuse some sign-reading programs.
- **Joy Buolamwini and Timnit Gebru:** Mistakes are not only tricks. In 2018 they tested face programs. Some were wrong about one time in three for darker-skinned women, but under one time in a hundred for lighter-skinned men. The practice pictures were mostly of lighter-skinned faces.
### Brain implants can read plans for movement · *idea*
When you plan to move your hand, neurons in your motor cortex fire in patterns. After a stroke or illness, the signals may stop reaching the muscles, but the plans are often still there. In a medical trial, surgeons place a tiny sensor with electrodes on that part of the brain. A decoder program, adjusted with many examples from the person, matches the patterns with movements. Then the patterns can move a cursor or a robot arm. The same idea can turn attempted speech into words on a screen. Only trained medical teams ever do this, and only when the person agrees. It is never a home project.
- e.g. Trying to move the hand left moves the robot arm left.
- e.g. Trying to say a word makes the word appear as text.
- **John Donoghue, Leigh Hochberg and the BrainGate team:** Movement plans stay in the motor cortex for years after paralysis, so they can be read and used.
- **Pat Bennett, who took part in a speech trial:** She wrote that the technology could help people who cannot speak stay connected to the wider world.
- **Many doctors and ethics experts:** Brain implants need surgery and careful long-term care, so their risks must be weighed for each person, and brain signals must stay private.
### Can a machine be creative? · *debated*
In 1843 Ada Lovelace wrote about Charles Babbage's planned Analytical Engine. She said it could do whatever we know how to order it to perform, but had no power of originating anything. In 1950 Alan Turing called this Lady Lovelace's objection, and argued against it. In 2016 a team at DeepMind, led by David Silver, set the Go program AlphaGo against Lee Sedol, a master with 18 world titles. AlphaGo had been adjusted with thousands of human games, then with many games against copies of itself. In game two it played Move 37, which its makers' numbers said a person would choose about once in 10,000 times. In game four Lee Sedol played Move 78, also about 1 in 10,000, and it surprised the program. Were these moves creative?
- e.g. Move 37 surprised the world's best players.
- e.g. Lee Sedol's own Move 78 in game four surprised the AlphaGo program.
- **Ada Lovelace:** A machine follows the steps we give it. Anything new comes from the people who set it up.
- **Alan Turing:** A machine can be adjusted by examples and surprise its makers, so it can produce things nobody put into it.
- **Lee Sedol:** After seeing Move 37 he said he changed his mind and now thought the program was creative.
- **Margaret Boden, who studies creativity:** An idea is creative if it is new, surprising and valuable. By that test Move 37 might count, but people still disagree about what that says about a program.
### Is a real neuron like an artificial one? · *debated*
An artificial neuron is one sum and one threshold. A real neuron has thousands of inputs on a tree of branches. Different branches can do their own small calculations. In 2021 David Beniaguev, Idan Segev and Michael London tried to copy one computer model of a real cortical neuron. They needed a network five to eight layers deep. So one real neuron may be more like a small network than like one artificial neuron.
- e.g. One artificial neuron: one sum.
- e.g. One real neuron: like a network of several layers.
- **David Beniaguev, Idan Segev and Michael London:** Single neurons in the cortex are far more powerful than the simple units used in artificial networks.
- **Many engineers who build artificial networks:** Planes fly without flapping their wings. Programs may not need to copy every detail of a neuron to work well.
### Could a computer have experience? · *debated*
You have experience: it feels like something to be you. A program that sorts mangoes or plays Go is a long list of sums on numbers. Does it feel anything? Science and philosophy do not agree, and no test is accepted by everyone. Some say experience comes from a pattern of work, so the right pattern in a computer might have it. Some say it needs a living body that keeps itself going. Some say a brain is not a computer at all. Some thinkers and traditions say consciousness is not only human: it may be in all living beings, or be the ground of everything. So we do not know. Chat programs are built to sound like people, and sounding like someone is no proof of being someone.
- e.g. A chat program says 'I feel happy'. It is producing words that fit patterns in text.
- e.g. A crow, an octopus and a bee are living beings; many scientists think they have some experience.
- **Functionalist philosophers:** Experience comes from what a system does, so the right pattern of work on any machine could have it.
- **Anil Seth:** Experience may be tied to being alive, to bodies that keep themselves going, which a computer is not.
- **Giulio Tononi:** What matters is how a thing is physically built. An ordinary digital computer, even running a brain-like program, would have almost none.
- **Panpsychists such as Philip Goff, and Advaita Vedanta in India:** Consciousness is not made by brains. It may be a basic part of the world, found everywhere.
### Using AI helpers safely · *defined*
**Definition:** An AI helper is a pattern-finding program that can be wrong. Use it with a grown-up, share nothing private, and tell a trusted grown-up if something feels wrong.

Chat programs and AI helpers make words, pictures or answers by finding patterns in huge amounts of text and images. They can sound sure and still be wrong. What you type may be saved by the company. So use one only with a grown-up nearby. Never type your name, school, address, phone number, photos or passwords. Check anything important with a grown-up or a book. If a chat makes you feel scared, upset or uncomfortable, stop, close it and tell a grown-up you trust. If you or someone else is in danger, call 112. Childline 1098 is a free number in India for children who need help. Everything in this lesson can be done with paper, cards and beans.
- e.g. A helper gives a confident answer that is wrong, so you check it in a book.
- e.g. A chat asks where you go to school, so you stop and tell a grown-up.

## Mostly agreed
- Artificial networks were first inspired by the layers of the visual brain. *How we know:* Fukushima's neocognitron of 1980 was built to copy the layers that Hubel and Wiesel found in the visual brain of cats.
- Some paralysed people can control machines using signals from their brains. *How we know:* In 2012 the BrainGate team reported two people with paralysis in a medical trial. Using a sensor in the motor cortex, they reached and grasped objects with a robot arm.
- Tiny hidden changes can make picture networks give wrong answers. *How we know:* In 2014 a faint added pattern made a network call a panda a gibbon, while people saw no change at all.

## How we found out
**Cathy Hutchinson, with John Donoghue, Leigh Hochberg and the BrainGate team, and later Pat Bennett with a team at Stanford, 2005 to 2012, and 2023.** Cathy Hutchinson had a stroke that left her unable to move her arms and legs or to speak. Her mind was clear, but the signals from her brain no longer reached her muscles. In 2005, many years later, she chose to join a research trial called BrainGate in the United States. Surgeons placed a sensor smaller than a fingernail, with 96 hair-thin electrodes, on her motor cortex. A decoder program was adjusted, session by session, to match patterns of firing with the movements she tried to make. In April 2011 the team filmed her guiding a robot arm by trying to move her own. She reached for a bottle of coffee, lifted it to her lips and drank. It was the first time in about 15 years that she had taken a drink without a helper. Leigh Hochberg, one of the scientists, said the team would never forget her smile. In 2023, Pat Bennett, who had lost clear speech to an illness called ALS, took part in a trial at Stanford. Sensors in speech areas of her brain let a program turn her attempted words into text. It ran at 62 words a minute, with about one word in four wrong. She has said she hopes it will help people who cannot speak stay connected to the wider world.  
*What people believed before:* Once the body cannot move for many years, the brain's plans for movement fade away.

## Challenging perspectives
- **Computers are better than brains at everything.** (Headlines such as 'machine beats human champion'.; *rejected*)  
  For: Computers add and search far faster, and some programs now play certain games at the level of the best players.  
  Against: A young child learns a new word from hearing it once or twice, and brains keep working after small injuries.
- **Artificial intelligence works just like a human brain.** (Adverts that say a program 'thinks like you do'.; *rejected*)  
  For: Artificial networks were inspired by neurons and can be adjusted with examples.  
  Against: One real cortical neuron needed a network five to eight layers deep to copy, and networks are fooled by changes people cannot see.
- **A machine can only do exactly what it was told.** (Ada Lovelace, writing in 1843 about Babbage's Analytical Engine.; *debated*)  
  For: Every step a computer takes follows rules that people wrote.  
  Against: AlphaGo was adjusted using games and played moves, such as Move 37, that its own makers did not expect.
- **Today's brain implants can read any thought in your head.** (People who worry about brain implants.; *rejected*)  
  For: Implants have turned attempted speech into words on a screen.  
  Against: Today's implants read only a small patch of the brain, need long training with the person's help, and mostly decode attempted movements or speech.
- **A program that talks like a person must feel like a person.** (Some people who chat with AI helpers.; *debated*)  
  For: The words can sound caring and sure.  
  Against: The words come from patterns in text. Sounding like someone is not proof that there is someone, though nobody has a test that settles the question.

## Roots
This lesson asked how machines learn, how they differ from brains, and what more there is to knowing than adding up clues.

**Deep truth.** Knowing many facts is not the same as understanding. Real wisdom joins knowledge with sense, and with care for what our actions do.  
*Habit it breaks:* We are impressed by speed and cleverness, and forget to ask whether something truly understands what it is doing.  
*Evidence:* The beans settled on a rule about mangoes, but a rule is not understanding. A picture network was fooled by a hidden pattern. Paati knew why she wanted a sweet mango.

- *who am i:* You are a learner who can learn from one example, use a hundred clues at once, and know why something matters.
- *what is life:* Living well means joining what you know with good sense and care for others.
- *what is this world:* The world is full of clever tools, and people must decide wisely how to use them.

Kavya's beans, the fooled network and the robot arm all show the same thing. Tools can be powerful, but sense and care must guide them.

- **Panchatantra, book 5 (Ill-Considered Action), the tale of the Lion-Makers:** Three learned men used their knowledge to bring a dead lion back to life. A fourth man, with little learning but good sense, warned them and climbed a tree. The lion woke and ate the three scholars. The tale says good sense is worth more than learning. (A machine can be very skilled and still lack sense. People must decide when and how to use its skill.)
- **Tirukkural, verse 140:** “உலகத்தோடு ஒட்ட ஒழுகல் பலகற்றும் / கல்லார் அறிவிலா தார்” Thiruvalluvar wrote, in our own words: some people learn many things. But if they cannot live in harmony with the world, they still lack true knowledge. (Paati knew mangoes and also why the sweet one mattered. Knowing facts is only part of understanding.)
- **Advaita Vedanta teaching (paraphrased, no verse cited):** One line of Indian thought says consciousness is the ground of everything that exists, not something that only humans or brains have. (This is one view on whether a computer could have experience. Other views say experience comes only from living bodies, or from certain patterns of work. Nobody has settled it.)
- Science (settled): Artificial neurons add weighted inputs and fire past a threshold.
- Science (settled): Paralysed people have moved robot arms with signals read from their motor cortex.
- Science (settled): Picture networks can be fooled by changes people cannot see.
- Science (debated): Whether a machine that surprises us is truly creative is still argued.
- Science (debated): Whether a computer could ever have experience is an open question.
- Other view, Some computer scientists and writers: Some experts think machines will gain sense and understanding as they learn from more examples. Then the gap between knowing and understanding may close.
- Practice, A hundred clues (3 min): Pick up a fruit or any small object. Close your eyes. Notice its weight, its smell and its texture. Notice any memory it brings. Count how many clues you noticed at once.
- Ask: When have you known a lot about something but not understood it?
- Ask: What should never be decided by a program alone?
- Ask: What do you know that you could never learn from numbers alone?

## Deep and big questions
- *deep:* If a machine makes a move nobody taught it, who made the move? (hint: Think about the people who built AlphaGo, the games it learned from, and the program itself.)
- *deep:* Is learning from mistakes the same as understanding? (hint: Think about your beans. Do beans understand anything? What would 'understanding' need?)
- *big:* Would you trust a car that a few stickers could confuse? (hint: Think about how people are fooled too, and what checks could help.)
- *big:* Who should be allowed to read signals from your brain? (hint: Think about doctors, families, companies and governments.)
- *deep:* If we copied every neuron of a brain into a computer, would anyone be at home inside? (hint: Think about the difference between working like a brain and feeling like someone.)
- *deep:* Is a brain a kind of computer, or is that only a comparison? (hint: Think of a crow, an octopus and a bee. Some scientists say brains compute. Others say a living brain is not like a computer at all.)

## Story: The Mango Machine
*Kavya, her grandmother and her cousin Meena are imagined. The rule they use is Frank Rosenblatt's perceptron rule from 1958, and the numbers in the story really do work out this way.*

Every May, mangoes came to Paati's house in Salem in great sacks from the farm. Some were ripe and sweet. Some were hard and sour, and needed a few more days in the rice bin.

Paati could tell which was which in a second. Kavya could not.

'How do you know?' Kavya asked, holding up a mango that looked perfect.

'Not ripe,' said Paati, without looking up from her newspaper.

That evening, Kavya's cousin Meena called from Bengaluru. She talked about a computer program at her college. 'It's made of tiny pretend neurons,' she said. 'Each one adds up numbers. When the answer is wrong, the numbers change a bit. That's all.'

After the call, Kavya sat at the kitchen table with a notebook. 'Paati, I am going to make a bean machine that sorts mangoes.'

'With what? We have no computer here, only the old radio.'

'With beans,' said Kavya.

She took twelve mangoes from the sack. For each one she gave a softness score from 0 to 3 by pressing gently with her thumb, and a smell score from 0 to 3 by sniffing near the stem. Paati sorted the same twelve into ripe and not ripe, and Kavya wrote the answer on the back of each card, without looking.

Then she put two steel saucers on the table, one for softness and one for smell. 'I think softness matters most,' she said. She put three beans on the softness saucer and one bean on the smell saucer.

'Now the rule. Multiply each score by its beans and add them up. If the total is 6 or more, I say ripe.'

Paati pulled her chair closer.

The first card was soft and sweet-smelling. Three times three, plus three times one. Twelve. 'Ripe!' said Kavya, and turned the card. Ripe. A tick.

The fourth card was hard as a stone but smelled wonderful. Zero for softness, three for smell. Total: three. 'Not ripe.' She turned the card. Paati had written ripe.

'Wrong,' said Kavya. 'I said no when the answer was yes. So I add a bean to each saucer whose score was not zero.' Only the smell score was more than zero, so smell got one more bean. Now softness had three and smell had two.

The seventh card was very soft but had no smell at all. Nine. 'Ripe!' She turned the card. Not ripe.

'Ah,' said Paati. 'Soft from being bruised in the sack. No smell, no sweetness.'

'I said yes when the answer was no, so I take a bean away.' She took one from softness.

By the end of the first round there had been three mistakes, and each saucer held one bean. 'Again,' said Kavya. Same cards, same order. This time there were two mistakes. 'Again!' In the third round, every card was right.

Kavya looked at the saucers. One bean for softness. Two beans for smell.

'Smell counts twice as much as softness,' she said slowly. 'I never told the beans that. I thought the opposite.'

Paati laughed and picked up the bruised mango. 'Your beans ended up where I ended up, long ago, with my amma. Trust your nose at the stem end.'

'So the beans are as clever as you?'

Paati shook her head. She turned a new mango in the light, pressed it, sniffed it and felt its weight in her palm. 'Your beans hold two numbers and a rule. I use the colour near the stem, the little wrinkles, the weight, which tree the mango grew on, and what the rain was like this year. And I know why I want a sweet one. It is for you.'

Kavya grinned and wrote in her notebook: The beans settled on a rule by fixing mistakes. Paati knows mangoes in a hundred ways at once.

**For the parent:** A simple rule can have its numbers nudged, mistake by mistake, until it sorts well. But a person uses many clues at once, and knows why the answer matters.

- Ask: What rule did the beans end up with that Kavya did not expect?
- Ask: Why did card seven give the wrong answer at first?
- Ask: What does Paati know about mangoes that two numbers cannot hold?

## Games
### g1 · Brain, computer or both? 16 cards to sort (20 min)
- **rules:** Shuffle the cards and place them face down.; On your turn, read a card aloud and put it under Brain, Computer or Both.; Give one reason for your choice.; Turn the card over. A match scores 2 points. A good reason scores 1 point even if your choice was different.; After all 16 cards, pick the card everyone argued about most.
- **Printable cards: 16 two-sided cards: an ability on the front, the best answer and a reason on the back:** Adds a million big numbers in one second. (back: Computer. A chip takes billions of steps each second.); Learns a new word after hearing it once or twice. (back: Brain. Young children often learn a word from very few examples.); Keeps working after a few of its parts are damaged. (back: Brain. Other neurons can often take over some of the work.); Remembers every word of a thousand books exactly. (back: Computer. Stored text stays exactly the same.); Recognises a familiar face in under a second. (back: Both. Brains do this easily, and picture programs can sort faces too, with mistakes.); Gets fooled by a faint pattern nobody can see. (back: Computer. Adversarial images fool picture programs but not people.); Gets fooled by an optical illusion. (back: Brain. Illusions trick the way our brains fill in what we see.); Finds strong Go moves by practising against copies of itself. (back: Computer. The AlphaGo program, made by a team at DeepMind, was adjusted this way and also searches ahead.); Learns by changing the strength of its connections. (back: Both. Synapses change in brains, and weights change in networks.); Works with billions of slow parts all at the same moment. (back: Brain. Neurons are slow, but billions work in parallel.); Has reasons, wishes and feelings about a sweet mango. (back: Brain. People and other animals have these. Whether any computer could have them is something nobody agrees on.); Bends a straight wire into a hook to reach food. (back: Brain. A New Caledonian crow called Betty did this in a laboratory in 2002.); Learns that two shapes are the same or different. (back: Both. Honeybees, with about a million neurons, can learn this, and so can programs adjusted with many examples.); Needs thousands of labelled pictures to get good at sorting cats. (back: Computer. Many picture programs need huge numbers of examples.); Plans to move a hand years after the hand stopped moving. (back: Brain. The motor cortex kept making plans in BrainGate participants.); Works eight arms, each partly by itself. (back: Brain. An octopus has about 500 million neurons, about two thirds of them in her arms.)
- **s1 (3 min)**  
  *Parent does:* Lay out the labels Brain, Computer and Both. Do one card together as an example.  
  *Parent says:* There can be good reasons for more than one answer.  
  *Child mode:* Learn the three labels.
- **s2 (14 min)**  
  *Parent does:* Take turns. Read a card, place it, give a reason, then check the back.  
  *Parent says:* Arguing is part of the game. Scientists argue about some of these too.  
  *Child mode:* Read, place, give a reason.
  - Check: Which of these do children often manage from very few examples? → **Learning a new word from one hearing**
- **s3 (3 min)**  
  *Parent does:* Count how many cards ended under each label. Talk about the card you disagreed with most.  
  *Parent says:* Brains and programs are built differently, so they are good at different jobs.  
  *Child mode:* Name your most surprising card.

## Experiments
### e1 · The Mango Machine: be a learning perceptron (40 min)
- **question:** Does the bean machine make fewer mistakes in each round as it nudges its weights?
- **predict:** Will the number of mistakes go down, stay the same or go up from round to round? Write your guess and the reason you think so.
- **fair test:** Use the same 12 cards in the same order every round. Keep the threshold at 6. Start with 3 beans for softness and 1 bean for smell. On each mistake, change each saucer whose score was not zero by exactly one bean.
- **safety:** Keep the beans away from very young children, who might put them in their mouths or noses.
- **record:** Fill in one row of the table after each round. Stop when a round has no mistakes, or after 5 rounds.
- **results table:** Round | Mistakes in this round | Beans on softness at the end | Beans on smell at the end
- **s1 (10 min)**  
  *Parent does:* Make 12 cards, softness first. Ripe cards: 3-3, 1-3, 2-2, 0-3, 2-3, 3-2. Not ripe cards: 3-0, 1-1, 2-0, 0-1, 3-1, 1-0. Keep them in this order. Set up the saucers.  
  *Parent says:* The numbers on the front are the inputs. The beans are the weights. The answer on the back is what a mango expert said.  
  *Child mode:* Make the 12 cards and write your guess.
  - Ask: Which input do you think matters more for ripeness, softness or smell? (good: Any answer is fine. The machine will test it.)
- **s2 (12 min)**  
  *Parent does:* For each card, multiply softness by the softness beans and smell by the smell beans. Add them. If the total is 6 or more, say ripe. Turn the card over.  
  *Parent says:* If you said ripe but it was not ripe, take one bean off each saucer whose score was not zero. If you said not ripe but it was ripe, add one bean to each.  
  *Child mode:* Total, say ripe or not ripe, check, and fix the beans.
  - Check: Card 4 has softness 0 and smell 3. The rule says not ripe, but the answer is ripe. What do you do? → **Add one bean to smell only**
- **s3 (10 min)**  
  *Parent does:* Go through the same 12 cards in the same order again. Count your mistakes. Keep going until a round has no mistakes, or until you have done 5 rounds.  
  *Parent says:* Starting with 3 and 1 beans, the rounds should give 3 mistakes, then 2, then none.  
  *Child mode:* Run each round and fill in the table.
  - Ask: What did your beans end up as? (good: Usually 1 bean for softness and 2 for smell, so smell counts twice as much.)
- **s4 (8 min)**  
  *Parent does:* Compare the final beans with your guess. Then make up a new card, such as softness 3 and smell 3, and see what the machine says.  
  *Parent says:* The rule came from the mistakes alone. Nobody told the beans, or you, that smell matters more.  
  *Child mode:* Say what rule the beans ended up with and whether it surprised you.
  - Ask: What can a mango expert notice that two numbers cannot hold? (good: Colour, wrinkles, weight, which tree the fruit grew on, and many other clues at once.)
### e2 · One Look: learn a new shape from a single example (30 min)
- **question:** Can you pick out a made-up shape after seeing just one example, almost as well as after seeing three?
- **predict:** Will you find more zibs after three examples than after one? Write your guess and the reason you think so.
- **fair test:** Look at the examples for the same 10 seconds each time. Each test sheet has 12 shapes, with exactly 4 zibs among them. The zibs on the test sheets are drawn a little differently from the examples.
- **record:** Fill in one row for each test. Write one sentence on whether one example was enough.
- **results table:** Test | Examples seen | Zibs found correctly | Shapes wrongly circled
- **s1 (10 min) · grown-up needed**  
  *Parent does:* The parent invents a zib and draws one example. Then the parent makes two test sheets, each with 12 shapes. Four on each sheet are zibs, drawn bigger, smaller or turned. The rest are near-misses.  
  *Parent says:* Near-misses, such as a circle with three dots, make the test fair and hard.  
  *Child mode:* Wait while your parent prepares the shapes. Do not peek.
  - Note: Make the zibs on the test sheets look different in size, angle or thickness, but keep what makes a zib a zib. Add near-misses that change one thing, such as a straight tail.
- **s2 (8 min)**  
  *Parent does:* Look at the single zib for 10 seconds. Then turn it face down and circle every zib on the first test sheet.  
  *Parent says:* Try to notice what makes a zib a zib, not just how big this one is.  
  *Child mode:* Look for 10 seconds, then circle the zibs.
  - Check: Why are the zibs on the test sheet drawn a little differently from the example? → **To check you learned the idea of a zib, not one exact picture**
- **s3 (6 min)**  
  *Parent does:* The parent shows three different zibs for 10 seconds. Then circle every zib on the second test sheet.  
  *Parent says:* Three examples show you more about what can change and what stays the same.  
  *Child mode:* Look, then circle the zibs on the new sheet.
  - Ask: What did the three examples show you that one did not? (good: Which parts can change, such as size or angle, and which parts always stay the same.)
- **s4 (6 min)**  
  *Parent does:* Check both sheets with the parent. Fill in the table. Compare your scores.  
  *Parent says:* Many picture programs need thousands of labelled examples before they sort a new kind of thing well.  
  *Child mode:* Compare the two tests and write one sentence.
  - Ask: Why might you learn a zib so quickly? (good: You already know about circles, dots and tails, so you only need to learn how they fit together.)

## Activities
### a1 · Fool the Rule: trick a scoring rule with paper (30 min)
- **record:** A table with a row for each card you drew: its score, what the rule said, and what a person would say.
- **s1 (8 min) · grown-up needed**  
  *Parent does:* Write four clues with marks, for example yellow 3, curved 2, long 2, dark tip 1. A card scores the marks of the clues it shows. Draw a banana and add up its score. A total of 6 or more means 'banana'.  
  *Parent says:* This is a tiny scoring rule, like one artificial neuron with four inputs. A picture program has thousands of such clues, found by nudging weights.  
  *Child mode:* Write your four clues and marks, and score a drawing of a banana.
  - Note: No phone or camera app is needed. The point is to feel how a rule can be right for the wrong reasons. Please do not upload family photos or faces to any app for this lesson.
- **s2 (14 min)**  
  *Parent does:* Draw two cards that score 6 or more but are clearly not bananas, such as a yellow crescent moon. Then draw two bananas that score under 6, such as a green banana or one seen from the end. Score each card.  
  *Parent says:* Change one thing at a time, so you know which clue caused the mistake.  
  *Child mode:* Draw four tricky cards and write each score.
  - Ask: Which card fooled the rule most easily? (good: Answers vary. A card that copies the highest-scoring clues, such as yellow and curved, usually works best.)
- **s3 (8 min)**  
  *Parent does:* For each tricky card, ask: would a person be fooled? Mark yes or no. Then add one more clue and see if it helps.  
  *Parent says:* People and programs are fooled by different things. The panda picture is the same idea: a faint pattern changed the clues the program used.  
  *Child mode:* Mark each card yes or no for a person.
  - Check: Which result best shows the rule does not 'see' bananas the way you do? → **A yellow moon scores 7 and is called banana**
### a2 · Many Hands: one worker against four at once (25 min)
- **record:** The two times, and one sentence on why the second way was faster or slower.
- **s1 (8 min)**  
  *Parent does:* Time one person doing all 20 sums, one after another. Write the time.  
  *Parent says:* This is like a computer chip doing one step after another, but very much slower.  
  *Child mode:* Do or time the 20 sums and write the time.
- **s2 (8 min)**  
  *Parent does:* Cut the second sheet into four strips. Four people each do 5 sums at the same moment. Stop the clock when the last person finishes.  
  *Parent says:* This is working in parallel, like many neurons firing at once.  
  *Child mode:* Do your strip as fast as you can.
  - Ask: Was the second way about four times faster? (good: Often a bit less, because the slowest worker sets the finishing time.)
- **s3 (9 min)**  
  *Parent does:* Compare the two times. Then imagine 100 workers, each doing one sum.  
  *Parent says:* A neuron is slow, but billions work together at the same moment.  
  *Child mode:* Write one sentence about why the brain can be fast with slow parts.
  - Check: Why can the brain recognise a face in under a second with slow neurons? → **Billions of neurons work in parallel**

## Projects
### p1 · The Training Set: five days of teaching a machine by hand (100 min, 5 days)
- **record:** A table with a row for each scoring day. Write how many training cards you had, which features your rule used, and how many of the ten test cards it got right. Then a graph with training cards along the bottom and the score up the side. At the end, write one line about what the fourth score would probably be.
- **schedule:** day 1: Choose your two kinds, cut out and label all fifty cards, and hide ten of them as your test. (25 min); day 2: Write the rule from your ten cards and score it on the ten test cards. (20 min); day 3: Add ten more training cards, fix the rule, and score it again. (20 min); day 4: Add twenty more training cards, fix the rule once more, and score it again. (20 min); day 5: Draw the graph of your three scores and write what you found. (15 min)
- **p1s1 (25 min)**  
  *Parent does:* 1. Pick two kinds of thing you can find in a newspaper, such as things with wheels and things without. 2. Cut out fifty pictures. 3. Glue each on a card and write the true label on the back. 4. Shuffle and put ten in an envelope. Mark it test and put it away.  
  *Parent says:* The ten in the envelope are our test. We must not look at them while we are making the rule.  
  *Child mode:* Cut fifty pictures. Label every card on the back. Hide ten away as your test.
  - Ask: Why hide ten cards away instead of using all fifty to make the rule? (good: To see whether the rule works on pictures it has never seen.; Because getting the ones you learnt from right is easy.)
- **p1s2 (20 min)**  
  *Parent does:* 1. Take ten training cards. 2. Together, list the features you can see, such as round shapes, straight lines or people. 3. Give each feature a mark out of three for how much it points to the first kind. 4. Now open the test envelope, use only your marks to guess each one, and count how many you got right.  
  *Parent says:* Your rule is just a list of features with marks. Add up the marks, and the higher side wins.  
  *Child mode:* List the features you can see. Give each a mark. Use only the marks to sort the ten test cards.
  - Ask: Your rule got some wrong. Is the rule broken? (good: No, it only saw ten examples.; It has not seen enough yet to know which features matter.)
- **p1s3 (20 min)**  
  *Parent does:* 1. Add ten more training cards, so you have twenty. 2. Look at the ones your rule got wrong yesterday. 3. Change the marks, or add a feature you had missed. 4. Score the same ten test cards again and write the number down.  
  *Parent says:* Change the marks because of what went wrong. That is what training is, done slowly by hand.  
  *Child mode:* Add ten cards. Fix your marks. Score the same ten test cards again.
  - Note: Keep the test cards the same all week. Changing them would make the three scores impossible to compare.
- **p1s4 (20 min)**  
  *Parent does:* 1. Add twenty more training cards, so you have forty. 2. Go through them and change the marks again. 3. Score the same ten test cards. 4. Write the number next to your other two.  
  *Parent says:* Four times as many examples as on day 2. Let us see what that bought us.  
  *Child mode:* Add twenty cards. Fix the marks again. Score the same ten test cards.
- **p1s5 (15 min)**  
  *Parent does:* 1. Draw a graph with training cards along the bottom, at ten, twenty and forty. 2. Put your score up the side, out of ten. 3. Mark the three points and join them. 4. Write two lines: what happened as the examples grew, and what you think eighty cards would give you.  
  *Parent says:* Three points make a line you can read. Then guess the fourth, and say how sure you are.  
  *Child mode:* Draw the graph of your three scores. What would eighty cards give you? Why?
  - Ask: A real system learns from millions of pictures. What did somebody have to do to all of them? (good: Label them, as you labelled yours.; Somebody had to say which kind each picture was.)

## Challenges
### c1 · The Blink Board: help someone spell with one signal (35 min)
- **problem:** Imagine a friend who can think clearly but can move only one eyelid. Design a letter board and a way of reading it so your friend can spell a word using only blinks, as fast as possible.
- **your turn:** Make your board. Your partner thinks of a short word and spells it to you by blinking. Time how long it takes, then improve the board and try again.
- **constraints:** Your friend can only blink once to mean yes. There is no other signal.; A helper reads or points to the letters.; Your friend must be able to spell AMMA in under three minutes.; The board must fit on one sheet of paper.
- **general:** Put the letters in a grid of rows and columns.; First ask for the row, then for the letter in that row.; Put the most common letters first, such as A, E and T.; Agree a signal for 'start again' and for 'end of word'.
- **creative:** Add a row of whole words, such as yes, no, water and Amma.; Let the helper guess the word once a few letters are known.; Add letters from your home language.; Colour each row so the helper can point quickly.
- **s1 (10 min)**  
  *Parent does:* Try reading the whole alphabet aloud, one letter at a time, until your partner blinks. Time how long one letter takes.  
  *Parent says:* Reading letters one by one is slow. A grid lets you skip whole rows.  
  *Child mode:* Time one letter using the plain alphabet.
- **s2 (15 min)**  
  *Parent does:* Draw a grid of 5 or 6 rows. Put common letters such as A, E and T early. Ask for the row first, then the letter.  
  *Parent says:* Each blink should save your friend as many questions as possible.  
  *Child mode:* Draw your grid and test it by spelling AMMA.
  - Check: Why is a grid of rows faster than reading all 26 letters in order? → **You skip whole rows with each question**
- **s3 (10 min)**  
  *Parent does:* Add whole words or let the helper guess after a few letters. Test again with a new word and compare the times.  
  *Parent says:* Brain-computer interfaces use the same tricks, such as guessing likely words.  
  *Child mode:* Improve the board and time a second word.

## Worksheets
### Brains and computers (core) (core, 15 questions)
1. (mcq) What does an artificial neuron do with its inputs?  
   Options: Stores them as a photo / Sends them to the muscles / Multiplies each by a weight and adds them  
   **Answer:** Multiplies each by a weight and adds them. *Why:* It adds weighted inputs and compares the total with a threshold.
2. (fill) The total an artificial neuron must reach before it fires is called the ____.  
   **Answer:** ['threshold']. *Why:* Below the threshold, it says no.
3. (count) Softness 2 with 1 bean, smell 3 with 2 beans. What is the total?  
   **Answer:** 8. *Why:* 2 times 1 is 2, and 3 times 2 is 6. 2 plus 6 is 8.
4. (truefalse) A perceptron changes its weights when it gets an answer right.  
   **Answer:** False. *Why:* False. It changes its weights only after a mistake.
5. (write) In the Mango Machine, what rule did the beans settle on?  
   **Answer:** That smell counts about twice as much as softness for ripeness.. *Why:* The final weights were 1 bean for softness and 2 for smell.
6. (mcq) Which is faster at taking steps one after another?  
   Options: A neuron / A computer chip / Both the same  
   **Answer:** A computer chip. *Why:* A chip takes billions of steps each second. A neuron fires at most a few hundred times.
7. (match) Match each word to its meaning.  
   **Answer:** Weight → how much an input counts; Layer → a row of artificial neurons; Pixel → one tiny square of a picture; Electrode → a tiny wire that picks up signals. *Why:* These words appear throughout the lesson.
8. (order) Put the layers of a picture network in order.  
   **Answer:** ['Pixels', 'Edges', 'Curves and corners', 'Whole shapes']. *Why:* Each layer builds bigger patterns from smaller ones.
9. (write) What did the BrainGate sensor read from Cathy Hutchinson's brain?  
   **Answer:** Signals from her motor cortex that showed how she planned to move.. *Why:* The decoder turned those plans into robot arm movements.
10. (sort) Sort each as 'done by a brain-computer interface' or 'not done yet'.  
   **Answer:** moving a robot arm → Done; turning attempted speech into words → Done; reading any thought at all → Not done yet; moving a cursor on a screen → Done. *Why:* Today's implants read movement and speech plans in small areas.
11. (truefalse) A network that calls a panda a gibbon after a faint change sees the way people do.  
   **Answer:** False. *Why:* False. People see no change at all, so the network uses different clues.
12. (draw) Draw an artificial neuron with two inputs, two weights and a threshold.  
   **Answer:** A circle with two arrows in, each with a weight, a total inside, and one arrow out.. *Why:* Every artificial network is built from units like this.
13. (label) Label this drawing of the Mango Machine.  
   **Answer:** ['the inputs: the softness and smell scores', 'the weights: the beans on each saucer', 'the answer: the word on the back of the card']. *Why:* Each part has a job in the machine.
14. (perspective) Was AlphaGo's Move 37 creative?  
   **Answer:** Answers vary. A strong answer explains what creative means to them.. *Why:* People still argue about this.
15. (odd) Odd one out, and why? Weight, threshold, input, mango juice.  
   **Answer:** Mango juice, because it is not part of an artificial neuron.. *Why:* The others are parts of the calculation.
### Brains and computers (stretch) (stretch, 15 questions)
1. (mcq) The machine said ripe, but the answer was not ripe. What should change?  
   Options: Add beans to the inputs that were on / Take beans from the inputs that were on / Change nothing  
   **Answer:** Take beans from the inputs that were on. *Why:* A wrong yes means the weights were too big.
2. (mcq) Who built the first perceptron in 1958?  
   Options: Ada Lovelace / Yann LeCun / Frank Rosenblatt  
   **Answer:** Frank Rosenblatt. *Why:* Rosenblatt's perceptron learned from its mistakes.
3. (fill) A device that turns brain signals into actions is a brain-computer ____.  
   **Answer:** ['interface']. *Why:* BrainGate is one example.
4. (fill) A picture changed slightly so a machine gets it wrong is an ____ image.  
   **Answer:** ['adversarial']. *Why:* The panda turned gibbon is the famous example.
5. (truefalse) Fukushima's neocognitron copied the layers found in the visual brain.  
   **Answer:** True. *Why:* True. He based its layers on Hubel and Wiesel's work.
6. (match) Match each person to their work.  
   **Answer:** Ada Lovelace → wrote a program for the Analytical Engine; Kunihiko Fukushima → built the neocognitron; Ian Goodfellow → showed the panda and gibbon trick; Leigh Hochberg → worked on BrainGate. *Why:* Each person changed how we think about brains and machines.
7. (write) Why must the brain work in parallel?  
   **Answer:** Neurons are slow, so only by working all at once can they recognise a face in under a second.. *Why:* Feldman and Ballard showed there is time for only roughly 100 steps in a row.
8. (write) In One Look, why could you spot zibs after only one example?  
   **Answer:** You already knew about circles, dots and tails, so you only had to learn how they fit together.. *Why:* People use what they already know to learn fast.
9. (count) Round 1 had 3 mistakes, round 2 had 2 and round 3 had 0. What is the total?  
   **Answer:** 5. *Why:* 3 plus 2 plus 0 is 5.
10. (sort) Sort each into 'brain' or 'computer'.  
   **Answer:** fooled by an optical illusion → Brain; fooled by a faint pattern → Computer; billions of slow parts at once → Brain; billions of fast steps in a row → Computer. *Why:* Each is fooled by different things and works in a different way.
11. (order) Put the BrainGate story in order.  
   **Answer:** ['A stroke stops movement', 'A sensor is placed on the motor cortex', 'A decoder learns the signals', 'A robot arm lifts the coffee']. *Why:* The plans stayed in the brain all along.
12. (draw) Draw two panda photos that look the same, and show what the network said for each.  
   **Answer:** Two matching pandas, one labelled panda 57.7 percent and one labelled gibbon 99.3 percent.. *Why:* The change was too faint for people to see.
13. (perspective) Should brain implants be offered to more people now?  
   **Answer:** Answers vary. A strong answer weighs benefits and risks.. *Why:* Both views care about patients.
14. (label) Label the parts of a layered network.  
   **Answer:** ['the input layer: the pixels of the picture', 'the hidden layers: find edges, then curves', "the output: the network's answer"]. *Why:* Each layer builds on the one before.
15. (mcq) What did Beniaguev, Segev and London find?  
   Options: Real neurons are simpler than artificial ones / One real neuron is like a deep network / Neurons cannot be copied  
   **Answer:** One real neuron is like a deep network. *Why:* They needed five to eight layers to copy one model neuron.
### Brains and computers (challenge) (challenge, 15 questions)
1. (write) Explain to a younger child how the bean machine learned, using one card.  
   **Answer:** When it said not ripe for a ripe mango, we added a bean to smell, so next time smell counted more.. *Why:* A strong answer mentions a mistake and a change of weight.
2. (write) Why might a car that reads road signs need to be tested against stickers?  
   **Answer:** Small changes like stickers can fool a network even when people still read the sign easily.. *Why:* Adversarial changes are a real safety worry.
3. (perspective) Was Ada Lovelace right that a machine cannot originate anything?  
   **Answer:** Answers vary. A strong answer uses an example such as Move 37.. *Why:* This argument is still alive today.
4. (mcq) A neuron fires 200 times a second. How many times in half a second?  
   Options: 400 / 100 / 20  
   **Answer:** 100. *Why:* Half of 200 is 100.
5. (truefalse) A child sees and hears very little before the age of four.  
   **Answer:** False. *Why:* False. A child takes in a huge flow of sights and sounds every waking hour.
6. (fill) Pat Bennett's implant put her attempted words on screen at ____ words a minute.  
   **Answer:** ['62']. *Why:* This was more than three times the earlier record.
7. (sort) Sort each as a feature of the number 8 or not.  
   **Answer:** a loop at the top → Feature of 8; a loop at the bottom → Feature of 8; a straight tail → Not a feature of 8; the two loops touching → Feature of 8. *Why:* Networks learn features like these in their middle layers.
8. (order) Put these in the order they happened.  
   **Answer:** ["Lovelace's notes", "Rosenblatt's perceptron", "Fukushima's neocognitron", 'AlphaGo plays Lee Sedol']. *Why:* 1843, 1958, 1980 and 2016.
9. (count) With weights 1 and 2 and threshold 6, what smell score makes a mango with softness 0 ripe?  
   **Answer:** 3. *Why:* 0 plus 3 times 2 is 6, which reaches the threshold.
10. (draw) Draw a blink board grid for the letters A to Z, with the most common letters first.  
   **Answer:** A grid of about 5 rows with letters such as A, E and I in the first row.. *Why:* Common letters first means fewer blinks.
11. (label) Label this drawing of a real neuron.  
   **Answer:** ['the branches: collect thousands of inputs and do small sums', 'the cell body: joins the signals', 'the long wire: carries the output']. *Why:* A real neuron's branches can do their own calculations.
12. (match) Match each test to what it showed.  
   **Answer:** Mango Machine → learning from mistakes; One Look → learning from one example; Fool the Rule → a rule can be right for the wrong reasons; Many Hands → working in parallel. *Why:* Each activity tests one idea about brains and machines.
13. (write) Who should decide who may have a brain implant, and what should they ask first? Give one reason.  
   **Answer:** Answers vary. A strong answer weighs safety, privacy and fairness, and says that the person's own choice and a medical team matter.. *Why:* This is a real debate as the technology grows.
14. (mcq) Why did the neocognitron still recognise a shape when it moved?  
   Options: It memorised every position / It ignored the shape / Its layers looked for features anywhere in the picture  
   **Answer:** Its layers looked for features anywhere in the picture. *Why:* Later layers combined features found in any place.
15. (odd) Odd one out, and why? Perceptron, neocognitron, AlphaGo, BrainGate.  
   **Answer:** BrainGate, because it reads a real brain instead of being an artificial network.. *Why:* The others are learning programs.

## Videos
- **Paralysed woman moves robot with her mind - by Nature Video** (nature video, 5 min) id `ogBX18maUiM`: To see Cathy Hutchinson and the BrainGate trial of 2011 that the lesson describes. A grown-up should watch it first; it is calm and shows a real person who chose to take part. *Check:* 
- **Simple Explanation of Neural Networks** (Science Buddies, 4 min) id `2wrcv28ODNg`: A short, plain explanation of neural networks for a first look. Preview it first, since it replaces a longer video made for older students. *Check:* 
- **How To Play Go (Beginner Tutorial)** (Gather Together Games, 4 min) id `cFVM_hwh56s`: To see how the old board game Go is played, before the lesson's talk of the Go program AlphaGo. No screen time is needed for the rest of the lesson. *Check:* 

## Quiz
1. (mcq) What does a weight tell an artificial neuron?  
   Options: How heavy the computer is / How much an input counts / When to switch off  
   **Answer:** How much an input counts. *Why:* A bigger weight makes that input count more.
2. (mcq) A chat window asks where you go to school. What is best?  
   Options: Do not share it, and tell a grown-up you trust / Type it, so the chat helps you better / Share it if the chat sounds friendly  
   **Answer:** Do not share it, and tell a grown-up you trust. *Why:* Never share private details with a chat program, and tell a trusted grown-up if something feels wrong.
3. (mcq) How is a perceptron's rule improved?  
   Options: By reading a book / By guessing at random / By nudging weights after mistakes  
   **Answer:** By nudging weights after mistakes. *Why:* Each mistake changes the weights a little.
4. (mcq) In the Mango Machine, what did the final beans show?  
   Options: Softness counts more than smell / Smell counts more than softness / Neither counts  
   **Answer:** Smell counts more than softness. *Why:* Smell ended with 2 beans and softness with 1.
5. (mcq) Why can slow neurons recognise a face quickly?  
   Options: Billions work in parallel / Each neuron is faster than a chip / Faces are simple  
   **Answer:** Billions work in parallel. *Why:* Each does a little, all at once.
6. (mcq) What is often true of how children learn new things?  
   Options: They need thousands of examples / They never make mistakes / They can learn from very few examples  
   **Answer:** They can learn from very few examples. *Why:* One look at a new letter is often enough.
7. (mcq) What does the first layer of a picture network often find?  
   Options: Whole faces / Small edges / Names  
   **Answer:** Small edges. *Why:* Later layers build edges into bigger shapes.
8. (mcq) What did Yann LeCun's team teach a network to read in 1989?  
   Options: Chinese poems / Brain signals / Handwritten postcode digits  
   **Answer:** Handwritten postcode digits. *Why:* This led to programs that read bank cheques.
9. (mcq) What did Cathy Hutchinson do in the BrainGate trial in 2011?  
   Options: Drank coffee using a robot arm / Walked again / Played Go  
   **Answer:** Drank coffee using a robot arm. *Why:* She guided the arm with signals from her motor cortex.
10. (mcq) What does a decoder do in a brain-computer interface?  
   Options: Cools the brain / Turns brain signals into actions / Records music  
   **Answer:** Turns brain signals into actions. *Why:* It is adjusted to match signal patterns with movements.
11. (mcq) What did Ada Lovelace say about the Analytical Engine?  
   Options: It could think like a person / It would never work / It could not originate anything  
   **Answer:** It could not originate anything. *Why:* She said it does what we know how to order it to do.
12. (mcq) What happened when a faint pattern was added to the panda photo?  
   Options: The network said gibbon / People saw a gibbon / Nothing changed  
   **Answer:** The network said gibbon. *Why:* The network changed its answer, but people saw no difference.

## Applications
- Phones use layered networks to sort photos, read handwriting and turn speech into text.
- Post offices and banks use networks to read handwritten addresses and cheques.
- Brain-computer interfaces are being tested in medical trials to help people with paralysis move cursors, robot arms and speak through a screen.
- Engineers test self-driving cars and medical scan readers against adversarial changes to make them safer.
- Bhashini, a government mission, builds speech and translation tools for many Indian languages. More people can then use services in the language they speak. Like any pattern-finding tool, it works better for some voices than others, so people keep testing it.
- Aadhaar can check a fingerprint, an iris or a face against stored patterns. Matching can fail, for example when hard work has worn a person's fingerprints. So there must always be another way, such as a one-time code, and a person to ask.
- In 2016, ICRISAT and Microsoft sent 175 farmers in Kurnool, Andhra Pradesh, Telugu text messages on when to sow groundnut. The advice came from programs that looked for patterns in 30 years of rain records. It was a small pilot, and farmers' own knowledge still mattered.

## Spotted around us
- When a phone suggests the next word as you type, it is using a learned network to guess.
- Watch someone choose fruit at a market. Count how many clues they use at once.
- With a grown-up, try voice typing in your own language. Which words does it get wrong? Say nothing private.

## Open questions
- **Exactly how does the brain learn from so few examples?** Scientists can see synapses change, but not yet how millions of changes add up to a new idea.
- **Can artificial networks be made that are never fooled by adversarial images?** Each new defence has so far been followed by new ways to fool the networks.
- **Will brain implants ever read inner speech safely and privately?** In 2025 a Stanford team decoded a little silent inner speech in four people, with many mistakes. They also tested a password to keep private thoughts private. Experts are still working out the risks and rules.
- **Does a machine need to understand to be creative?** There is no agreed test for understanding or for creativity.
- **Could any computer have experience?** There is no test everyone accepts. Views differ, from 'only living bodies can' to 'consciousness is everywhere'.

## Questions to ask kids
- What do you know about something that no two numbers could ever capture?
- When did you last learn something new from just one example?
- People with paralysis sometimes choose to join implant trials. What would you want to ask before deciding?

## Jokes
- What do you call a mango card with softness 3 and smell 3? *A perfect score.*
- What is the crunchiest part of a computer? *The microchips.*
- Why is an octopus a good example of working in parallel? *About two thirds of her neurons are in her arms, so each arm does part of the work.*
- Why did Kavya go through the cards three times? *Because the third round had no mistakes.*
- How many crows does it take to make a hook? *One crow and one twig.*
- Why is a brain like a kitchen at festival time? *Billions of cooks, all working at the same moment.*
- What do beans and neurons have in common? *Both are small, and many together can do big jobs.*
- Which saucer ended up heavier in the Mango Machine? *Smell, with two beans to softness's one.*

## Connected maths
- The bean machine made 3 mistakes in round 1, 2 in round 2 and 0 in round 3. What is the average number of mistakes per round? **Between 1 and 2 mistakes, about 1.7 per round**. 3 plus 2 plus 0 is 5. 5 divided by 3 rounds is about 1.7. (queues `math.data.averages.L5`)
- The panda network was 57.7 percent sure before the change and 99.3 percent sure of the wrong answer after. How many percentage points more sure was it? **41.6 percentage points**. 99.3 minus 57.7 is 41.6. (queues `math.fractions.percentages.L5`)
- Use the rule 'total equals softness times 1 plus smell times 2'. Find the totals for softness 3 smell 0, softness 0 smell 3, and softness 2 smell 2. **3, 6 and 6**. 3 times 1 plus 0 is 3. 0 plus 3 times 2 is 6. 2 times 1 plus 2 times 2 is 6. (queues `math.algebra.input-output.L5`)
- Natural speech is roughly 160 words a minute. Pat Bennett's implant managed 62. Write the ratio of natural speech to implant speech, and round it. **160 to 62, which is about 5 to 2**. 160 divided by 62 is about 2.6, close to 2.5, which is 5 to 2. (queues `math.fractions.ratio-and-proportion.L5`)

## Song
Rebuilt Every Time (sci.mind.L5): Topic-level song

## Links
- [Google DeepMind: AlphaGo](https://deepmind.google/research/alphago) · reference: The makers' own account of the matches, Move 37 and Move 78, for parents who want the story.
- [Bodleian Libraries: Ada Lovelace and the Analytical Engine](https://blogs.bodleian.ox.ac.uk/adalovelace/2018/07/26/ada-lovelace-and-the-analytical-engine) · reference: A short history of Lovelace's notes and her famous objection.

## Things to buy
- [A packet of dried rajma or chickpeas, about ₹60, or use beans from the kitchen.](https://www.amazon.in/s?k=rajma+500g) (household): For the weights in the Mango Machine. Used in e1. 
- [A pack of plain index cards, about ₹80.](https://www.amazon.in/s?k=index+cards+plain) (stationery): For the 12 mango cards, the zib shapes and the 16 game cards. Used in a1, e1, e2, g1, p1. 
- [Two small steel bowls or katoris, about ₹100, or use any from the kitchen.](https://www.amazon.in/s?k=steel+katori+small) (household): To hold the beans for each input. Used in e1. 
- [A sheet of small round stickers, about ₹40.](https://www.amazon.in/s?k=round+dot+stickers) (craft): For the cards in Fool the Rule and the labels in The Training Set. Used in a1, p1. 
- [A ruled notebook and a ruler, about ₹70.](https://www.amazon.in/s?k=ruled+notebook+a4) (stationery): For the sums in Many Hands and the Blink Board grid. Used in a2, c1, p1. 
- [A small beginner's Go set with a 9 by 9 board, about ₹500, optional.](https://www.amazon.in/s?k=go+board+game+9x9) (game): To try the old board game Go that the AlphaGo team worked with. Used in g1. 

## Warm-up
- What does a neuron do? → It passes signals to other neurons.
- How do you know a mango is ripe? → Many ways: smell, softness, colour and weight.
- What does a computer need to follow? → A program, which is a list of steps.
- Is a computer faster than you at sums? → Yes, far faster.
- Name an animal who solves problems without a brain like yours. → Crows, octopuses and bees all do.
- What is a robot arm? → A machine arm that can move and grip, controlled by a computer.

## Plan
- Start options: e1, e2, g1, story, big_questions, cards
- Default order: intro → e1 → explanations → roots → quiz → story → summary → terms → how_we_found_out → e2 → ws-core → g1 → a2 → agreed → challenging → videos → a1 → ws-stretch → c1 → p1 → big_questions → ws-challenge → open_questions
- Core: e1, e2, g1, ws-core

## Sources
- The Class 5 lesson on the brain and nerves, which covers neurons, synapses, spikes, the first artificial neurons of 1943 and 1958, cochlear implants and moving a cursor by thought, so this lesson goes deeper into how learning machines work.
- The Turing game and the Chinese room are covered in sci.what-is-real.other-minds.L4, and this lesson gives only one short card on whether a computer could have experience.
- Rosenblatt, F. (1958). The perceptron: a probabilistic model for information storage and organization in the brain. Psychological Review 65: 386-408.
- Fukushima, K. (1980). Neocognitron: a self-organizing neural network model for a mechanism of pattern recognition unaffected by shift in position. Biological Cybernetics 36: 193-202.
- Feldman, J. A. and Ballard, D. H. (1982). Connectionist models and their properties. Cognitive Science 6: 205-254.
- LeCun, Y. and others (1989). Backpropagation applied to handwritten zip code recognition. Neural Computation 1: 541-551.
- Hochberg, L. R. and others (2012). Reach and grasp by people with tetraplegia using a neurally controlled robotic arm. Nature 485: 372-375.
- Goodfellow, I. J., Shlens, J. and Szegedy, C. (2014). Explaining and harnessing adversarial examples. arXiv 1412.6572.
- Lake, B. M., Salakhutdinov, R. and Tenenbaum, J. B. (2015). Human-level concept learning through probabilistic program induction. Science 350: 1332-1338.
- Silver, D. and others (2016). Mastering the game of Go with deep neural networks and tree search. Nature 529: 484-489.
- Beniaguev, D., Segev, I. and London, M. (2021). Single cortical neurons as deep artificial neural networks. Neuron 109: 2727-2739.
- Willett, F. R. and others (2023). A high-performance speech neuroprosthesis. Nature 620: 1031-1036.
- Lovelace, A. A. (1843). Notes on the Sketch of the Analytical Engine by L. F. Menabrea, Note G. Scientific Memoirs 3.
- Hunt, G. R. (1996). Manufacture and use of hook-tools by New Caledonian crows. Nature 379: 249-251.
- Weir, A. A. S., Chappell, J. and Kacelnik, A. (2002). Shaping of hooks in New Caledonian crows. Science 297: 981.
- Buolamwini, J. and Gebru, T. (2018). Gender Shades: intersectional accuracy disparities in commercial gender classification. PMLR 81: 77-91.
- Deng, J., Dong, W., Socher, R., Li, L.-J., Li, K. and Fei-Fei, L. (2009). ImageNet: a large-scale hierarchical image database. CVPR 2009.
- Kunz, E. M. and others (2025). Inner speech in motor cortex and implications for speech neuroprostheses. Cell 188.
- Avargues-Weber, A. and Giurfa, M. (2013). Conceptual learning by miniature brains. Proceedings of the Royal Society B 280: 20131907.
- Hochner, B. (2012). An embodied view of octopus neurobiology. Current Biology 22: R887-R892.
