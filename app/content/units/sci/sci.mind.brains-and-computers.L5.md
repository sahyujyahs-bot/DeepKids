# Brains and computers: nudged numbers, fooled machines and minds that type
`sci.mind.brains-and-computers.L5`

**Summary.** Two saucers of beans and one simple rule can end up sorting ripe mangoes from hard ones, though nobody tells the beans the answer. Is that what your brain does when you learn? In this lesson you find out how living neurons pass signals, and how engineers turned one idea from neurons into small sums in a computer. You act out such a sum with beans, and meet people whose brain signals move robot arms and write their words. Then you weigh two open questions: is a brain a kind of computer, and could a computer ever have experience?

**Intro.** *Press a mango gently near the stem and smell it. How do you decide whether the mango is ripe? Could you write your way of deciding as a rule with numbers, so that a friend who has never eaten a mango could follow it?* You decided in a second, and you probably cannot say exactly how. About 8,600 crore tiny cells in your brain, called neurons, did the work together. Engineers borrowed one idea from neurons and built programs from it. Phones use such programs to read handwriting, and chat helpers use them to produce sentences. This lesson goes inside the borrowed idea using only paper, cards and beans. No app is needed. You will also see where living brains differ from these programs, in people, crows, bees and octopuses. If you ever use an AI helper, do so with a grown-up beside you. The last card gives the safety rules.

## Learning outcomes
0. You will be able to describe how a neuron receives signals, adds them up and passes a signal on across a synapse.
1. You will be able to explain how an artificial neuron multiplies inputs by weights, adds them and compares the total with a threshold.
2. You will find out how a perceptron's weights are nudged after each mistake, by doing it yourself with beans.
3. You will be able to explain how layers of artificial neurons pick out small features first and bigger patterns later.
4. You will be able to give four ways in which living brains differ from today's programs.
5. You will be able to explain how a brain-computer interface turns signals for movement or speech into actions or words, and why privacy matters.
6. You will be able to give several views on whether a computer could have experience, and say what nobody yet knows.
7. You will be able to state the safety rules for using an AI helper.

## Terms
- **Neuron**: A living cell of the brain and nerves that takes in signals on its branches and sends a signal out along one long fibre. *e.g.* A neuron in your eye fires faster in bright light.
- **Spike**: The quick, all-or-nothing electrical pulse that a neuron sends along its fibre. *e.g.* A neuron says more by firing more spikes each second.
- **Synapse**: The tiny gap where one neuron passes a signal to the next using chemicals. *e.g.* A synapse used often grows stronger, so its nudge counts for more.
- **Input**: A piece of information that goes into a calculation. *e.g.* The mango's softness score and smell score were the two inputs.
- **Weight**: A number that says how much one input counts, so that a big weight means the input matters a lot. *e.g.* If smell has weight 2 and softness has weight 1, smell counts twice as much.
- **Threshold**: The total that must be reached before an artificial neuron fires. *e.g.* In the mango game, the threshold was 6. A total of 6 or more meant ripe.
- **Artificial neuron**: A small sum in a computer that multiplies each input by a weight, adds the results and says yes if the total reaches the threshold. *e.g.* The Mango Machine is an artificial neuron made with beans.
- **Perceptron**: An artificial neuron with a rule that nudges its weights a little after each wrong answer, first built by Frank Rosenblatt in 1958. *e.g.* Your beans in the Mango Machine follow the perceptron rule.
- **Training**: Showing a program many examples with right answers, and nudging its weights until its mistakes are few. *e.g.* Here 'learning' means only that numbers were changed until mistakes became few.
- **Layer**: A row of artificial neurons that take their inputs from the row before and pass outputs to the row after. *e.g.* The first layer of a picture network picks out tiny edges.
- **Neural network**: A program made of many layers of artificial neurons joined together. *e.g.* A network that reads handwritten numbers has several layers.
- **Feature**: A small part or pattern that helps you recognise something, such as an edge, a curve or a corner. *e.g.* A loop at the top is a feature of the number 9.
- **In parallel**: Done at the same moment by many workers, instead of one step after another. *e.g.* Four children adding five numbers each, all at once, are working in parallel.
- **Adversarial image**: A picture changed very slightly on purpose so that a machine gives a wrong answer while people see no change. *e.g.* A faint speckle pattern turned a network's 'panda' into 'gibbon'.
- **Training data**: The examples used to set a network's weights, so that whatever is missing from them is missing from the network. *e.g.* A speech program trained mostly on one accent makes more mistakes with other speakers.
- **Language model**: A very large network whose weights were set on huge amounts of writing, so that it produces a likely next word, again and again. *e.g.* Given 'Idli is eaten with sambar and', it will very likely continue with 'chutney'.
- **Brain-computer interface**: Sensors that pick up a person's brain signals, and a program that turns them into actions such as moving a cursor or a robot arm. *e.g.* A paralysed person guides a robot arm with an interface.
- **Motor cortex**: The strip of the brain that plans and sends out signals for moving the body. *e.g.* A sensor on the motor cortex picks up spikes when a person tries to move a hand.
- **AI (artificial intelligence)**: Computer programs that find patterns in large amounts of numbers, words or pictures and use them to sort, predict or make new text, pictures or sounds. *e.g.* A chat helper on a phone is an AI program.
- **Experience**: The inner side of being alive: it is like something to be you, which scientists and philosophers also call consciousness. *e.g.* Nobody agrees on what has experience or how it begins.
- **Paralysis**: When signals from the brain no longer reach some muscles, so they cannot move, even though the person's mind is clear. *e.g.* After a stroke, Cathy Hutchinson could not move her arms and legs.

## Explanations
### A neuron is a living cell who receives signals and passes them on · *defined*
**Definition:** A neuron is a cell of the brain and nerves. Neurons take in signals on many short branches and send signals out along one long fibre.

Your brain is made of living cells. The cells that carry signals are called neurons. The Brazilian scientist Suzana Herculano-Houzel counted them in 2009. A human brain has about 8,600 crore. Each neuron looks like a tiny tree. Short branches at one end receive signals from other neurons. One long fibre at the other end carries the neuron's own signal away. That signal is a quick electrical pulse, called a spike, which lasts about a thousandth of a second. A spike is all or nothing, like a doorbell. The bell rings or stays silent. A harder press does not make it ring louder. A neuron says more by firing more often, up to a few hundred spikes each second.
- e.g. When a mosquito lands on your arm, neurons in the skin fire and the spikes reach your brain in a fraction of a second.
- e.g. A neuron in your eye fires faster in bright light and slower in dim light.
- e.g. Neurons are alive: they use food and oxygen, repair themselves and can live as long as you do.
### Neurons add up the signals they receive, and their connections change with use · *defined*
**Definition:** A synapse is the tiny gap where one neuron passes a signal to the next, using chemicals. A neuron fires when the signals arriving close together add up to enough.

Neurons do not quite touch. Between one neuron's fibre and the next neuron's branch is a tiny gap called a synapse. When a spike arrives, the fibre releases chemicals into the gap. They nudge the next neuron. Some synapses nudge towards firing, and others hold back. One neuron may have several thousand synapses on its branches. The neuron fires only when the nudges arriving together add up to enough. One nudge alone is too little. Synapses are not fixed. A synapse that is used often when the next neuron fires grows stronger, and its nudge counts for more. The Canadian scientist Donald Hebb proposed this in 1949. This strengthening is one of the main ways a brain changes when you learn.
- e.g. The first time you ride a bicycle you wobble. After many rides the synapses used for balancing have grown stronger.
- e.g. A smell from a kitchen can bring back a whole afternoon, because those neurons were strengthened together.
- e.g. One neuron may receive signals from several thousand others.
### An artificial neuron is a small sum: multiply, add, compare · *defined*
**Definition:** An artificial neuron is a calculation in a computer. It multiplies each input number by a weight, adds the results, and gives 'yes' if the total reaches a set number called the threshold.

In 1943 Warren McCulloch and Walter Pitts in the United States borrowed two ideas from neurons. These were adding up, and firing only when the total is enough. They wrote both as arithmetic. The result is called an artificial neuron. Nothing in it is a cell, and nothing in it is alive. The name means only a sum. Here is one. Score a mango 0 to 3 for softness and 0 to 3 for smell. These scores are the inputs. Give softness a weight of 3 and smell a weight of 1. A weight says how much an input counts. A mango scoring 3 and 3 gives 3 times 3, plus 3 times 1, which makes 12. The threshold is 6. Twelve is more, so the answer is 'ripe'.
- e.g. A hard mango with a strong smell scores 0 and 3. The total is 0 plus 3, which is under 6, so the answer is 'not ripe'.
- e.g. Double the smell weight to 2 and the same mango totals 6, so the answer changes to 'ripe'.
- e.g. In the Mango Machine you are the artificial neuron, and the beans on each saucer are the weights.
### A perceptron's weights are nudged after each mistake · *defined*
**Definition:** A perceptron is an artificial neuron with a rule for changing its own weights. After a wrong answer the weights are moved a little. After a right answer nothing changes.

Who chooses the weights? In 1958 the American scientist Frank Rosenblatt gave a rule that lets examples choose them. Start with any weights. Show an example and work out the answer. If the answer is right, change nothing. If the answer was 'yes' and should have been 'no', make the weights of the inputs that were present a little smaller. If the answer was 'no' and should have been 'yes', make them a little bigger. Repeat with many examples. The mistakes become fewer, and the weights settle. Engineers call this 'learning' or 'training'. Here the word means only that numbers were changed until mistakes became few. You do this with beans in the Mango Machine. The beans should settle with smell counting more than softness.
- e.g. A wrong 'no': add one bean to each saucer whose score was above zero.
- e.g. A wrong 'yes': take one bean from each saucer whose score was above zero.
- e.g. Rosenblatt's first machine had 400 light sensors, and its weights were set by small motors turning knobs.
- **Frank Rosenblatt, 1958:** A machine that adjusts itself from examples could do jobs for which nobody can write the rules, such as telling one shape from another.
- **Marvin Minsky and Seymour Papert, in their book of 1969:** One perceptron can separate only cases that a single straight line can divide. Many simple patterns are beyond it, so many people gave up on the idea for years.
### Layers of artificial neurons pick out small features first, then bigger patterns · *defined*
**Definition:** A layer is a row of artificial neurons that all take their inputs from the row before. A network with several layers is called a neural network.

One perceptron can do very little. The answer was to stack many, in rows called layers, so that each layer's outputs become the next layer's inputs. This idea too came from brains. In the 1960s David Hubel and Torsten Wiesel found layers of neurons in the seeing part of a cat's brain. Neurons in the first layer fired for short edges at one angle. Neurons further in fired for corners and shapes. In 1980 Kunihiko Fukushima in Japan built a network on the same plan. Its first layer picks out tiny edges in a picture. The next joins edges into curves. Later layers join curves into whole shapes. In 1989 Yann LeCun's team trained a layered network to read handwritten numbers on letters for the American post office.
- e.g. For a handwritten 8: short strokes first, then two loops, then the whole numeral.
- e.g. For a face: edges, then an eye and a nose, then the face.
- e.g. A network that reads cheques or number plates today works in the same layered way, with many more layers.
- **Kunihiko Fukushima, 1980:** Copying the layered plan of the seeing brain lets a machine recognise a shape even when the shape has shifted or changed a little.
- **Yann LeCun and his team, 1989:** The layers should not be set by hand. Let the mistake-nudging rule set every weight in every layer from many examples.
### Brains are slow at each step, and do a vast number of steps at the same moment · *defined*
**Definition:** Working in parallel means many parts each doing a small job at the same time. Working in series means one step after another.

Now compare the living original with the computer. A nerve signal travels at most about 120 metres in a second. A signal in a computer chip moves lakhs of times faster. A neuron fires a few hundred times a second at most, and a chip does crores of sums in that time. Yet you recognise a friend's face in less than half a second. In 1982 Jerome Feldman and Dana Ballard did the arithmetic. In half a second there is time for only about a hundred neuron steps in a row. No program of that time could find a face in so few steps. So the brain cannot be working one step after another. Crores of neurons each do a little, all together.
- e.g. One fast worker carrying bricks one at a time, compared with a thousand slow workers each passing one brick along.
- e.g. Your whole brain runs on about 20 watts, the power of a dim bulb. A large computer centre running a big network can use as much power as a small town.
- e.g. Chips made for neural networks now also do thousands of small sums at once.
### One real neuron does far more than one artificial neuron · *debated*
Is an artificial neuron a fair copy of a real one? An artificial neuron is one sum and one threshold. A real neuron in the outer layer of the brain has thousands of synapses spread over a tree of branches. Each branch can add up its own signals and pass on a result of its own. The neuron is also alive. Chemicals in the blood and the state of the body change how the neuron responds. In 2021 David Beniaguev, Idan Segev and Michael London in Israel tested the match. They asked how big a network must be to behave like one detailed model of such a neuron. The network needed five to eight layers. So one real neuron behaves more like a small network than like one artificial neuron.
- e.g. One artificial neuron: one sum.
- e.g. One real neuron of the brain's outer layer: about as much as a network five to eight layers deep.
- e.g. A tired, hungry brain responds differently from a rested one, and no weight in the Mango Machine changes with hunger.
- **David Beniaguev, Idan Segev and Michael London, 2021:** Single neurons are far more powerful than the units in artificial networks. A brain may hold much more computing than a count of its neurons suggests.
- **Many engineers who build networks:** An aeroplane flies without flapping. A program may not need to copy every detail of a neuron to do a useful job.
### Brains come in many designs: bee, crow and octopus · *defined*
**Definition:** A brain is a gathering of neurons that brings together signals from the senses and guides what the body does. Different animals have brains built on very different plans.

'The brain' is not one thing. A honeybee's brain is smaller than a sesame seed and holds about ten lakh neurons. Martin Giurfa and his team showed in 2001 that honeybees can learn 'same' and 'different'. A bee who has learnt to pick the matching colour will then pick the matching smell. New Caledonian crows shape twigs into hooks to pull insects from holes. In a laboratory in 2002, a crow called Betty bent a straight wire into a hook to lift a small bucket of food. A bird's brain has no layered outer sheet like ours, yet does this. An octopus has about 50 crore neurons, and about two thirds of them are in her eight arms. Each arm can work partly by itself.
- e.g. A honeybee tells her hive-mates the direction and distance of flowers by the angle and length of a dance.
- e.g. Some city crows, such as carrion crows in Japan, drop a hard nut on a road and wait for a car wheel to crack it.
- e.g. An octopus arm that touches a crab can start to grip before any signal has gone to the central brain.
- **Aurore Avargues-Weber and Martin Giurfa, 2013:** Ideas such as 'same', 'different', 'above' and 'below' can be learnt by a brain of ten lakh neurons. A large brain is not needed for them.
- **Binyamin Hochner, who studies octopuses:** An octopus's body and brain work as one design. Much of the control lives in the arms, so asking 'where is the mind?' has no simple answer.
### A child can learn from one example, and most networks need thousands · *debated*
Show a child one drawing of an animal she has never seen. She can usually pick out others of that kind at once. Many picture networks need thousands of labelled pictures of a thing before they sort new pictures of that thing well. In 2015 Brenden Lake and his team tested this with letters from alphabets that the volunteers had never seen. People could copy and recognise a new letter after one look. Ordinary networks of that time could not. The team then wrote a program that built each letter from pen strokes, and that program did well from one example. Scientists disagree about what this shows. A child of four has already had about 16,000 waking hours of seeing, hearing and touching.
- e.g. One look at a letter of the Ol Chiki script, and you can copy the letter and find another like it.
- e.g. A picture network may need thousands of labelled photographs before it can sort jackfruit from breadfruit.
- e.g. In the One Look test you find out how many of a new shape you can pick out after seeing one.
- **Brenden Lake, Joshua Tenenbaum and their team, 2015:** People learn fast because they form an idea of how a thing is made, such as the strokes of a letter. They do not only store what the thing looks like.
- **Yann LeCun:** A young child's eyes have already taken in an enormous amount. Children are not learning from as little as it seems.
- **Researchers of child development, such as Alison Gopnik:** Children also learn by acting on the world: poking, dropping, asking. A network that is only shown pictures cannot test anything.
### A network can be fooled by a change that people cannot even see · *defined*
**Definition:** An adversarial image is a picture altered very slightly on purpose, so that a network gives the wrong answer while a person sees no change.

A network that sorts pictures correctly may be using clues quite unlike yours. In 2014 Ian Goodfellow and his team took a photograph of a panda. A picture network gave the answer 'panda', and rated that answer at 57.7 percent. The team added a faint pattern of speckles, too faint for any person to notice. The network now gave 'gibbon', at 99.3 percent. To you, the two photographs look exactly alike. People are fooled by some pictures too, such as two equal lines that look unequal. But these speckles do not fool people. So the network had found its own clues in the dots of the picture. Those clues work on ordinary photographs and break in strange cases.
- e.g. A few small stickers on a stop sign made one sign-reading network report a speed-limit sign.
- e.g. A rule that scores 'yellow' and 'curved' can be fooled by a yellow slipper, as you find in Fool the Rule.
- e.g. A person shown the two panda photographs side by side cannot tell which was changed.
### A network carries the gaps of the examples that shaped it · *defined*
**Definition:** Training data are the examples used to set a network's weights. Bias, here, means a network working well for some groups of people and badly for others.

The weights of a network come from its examples. So whatever is missing from the examples is missing from the network. In 2009 Li Fei-Fei and her team gathered ImageNet, more than a crore of photographs. Thousands of online workers, paid a little for each picture, labelled them by hand. Many later networks were trained on such collections. In 2018 Joy Buolamwini and Timnit Gebru tested face programs sold by three large companies. For lighter-skinned men, the programs were wrong less than once in a hundred faces. For darker-skinned women, the worst program was wrong about once in three. The practice photographs had been mostly of lighter-skinned faces. After their report, the companies changed their programs.
- e.g. A speech program trained mostly on one accent makes more mistakes with a speaker from Madurai or Shillong.
- e.g. Bhashini, a Government of India project, gathers speech in many Indian languages so that fewer speakers are left out.
- e.g. Fingerprint readers can fail for people whose fingertips are worn by years of farm or building work.
- **Joy Buolamwini and Timnit Gebru, 2018:** A program must be tested on every group of people it will be used on, and the results published, before anyone relies on it.
- **Writers on the hidden labour behind these programs, such as Mary Gray:** The programs rest on the unseen work of very many people who label examples, often for low pay. That work should be counted and paid fairly.
### A chat helper is a very large network whose weights were set to continue text · *defined*
**Definition:** A language model is a very large neural network. Its weights were set on a huge amount of writing, so that it produces a likely next word, again and again. AI, or artificial intelligence, is a general name for such programs.

The chat helpers on phones are built from the same parts as the Mango Machine: weights, sums and layers. They are far larger, with many thousand crore weights. The practice task is simple. The network is given the start of a sentence from a book or web page, and it produces a next word. When the word differs from the real one, the weights are nudged. This is repeated over more text than a person could read in lakhs of lifetimes. The result can produce fluent answers, stories and computer code. The network was shaped to give likely words. Nothing in the training checks that the words are true. So a chat helper can give a smooth, confident sentence that is false.
- e.g. Given 'Idli is eaten with sambar and', a language model will very likely continue with 'chutney'.
- e.g. Asked for a book by a real author, a chat helper may give a title that sounds right and does not exist.
- e.g. The helper produces the sentence 'I am happy to help' because such words often follow a request in its training text.
- **Emily Bender, Timnit Gebru and colleagues, 2021:** They describe such a model as stitching together likely word sequences without reference to meaning. Fluency should not be mistaken for understanding.
- **Computer scientists such as Geoffrey Hinton:** They argue that producing the next word well across all subjects needs something that deserves to be called understanding of the subject.
### A brain-computer interface reads the brain's signals for movement · *defined*
**Definition:** A brain-computer interface is a set of sensors that picks up signals from neurons. A program turns those signals into an action, such as moving a cursor or a robot arm. To be paralysed means to be unable to move part of the body.

Here brains and computers meet directly. When you intend to move your hand, neurons fire in a strip across the top of the brain, called the motor cortex. After a stroke or an injury to the spine, those spikes may no longer reach the muscles. The person is paralysed, yet the neurons still fire when the person tries to move. In a medical trial, surgeons place a sensor smaller than a fingernail on that strip. Its 96 hair-thin wires pick up spikes from nearby neurons. A program is then trained, with the person's help, to match firing patterns to intended movements. After that, trying to move the hand moves a cursor or a robot arm. Only hospital teams do this, and only with the person's free agreement.
- e.g. In 2011 Cathy Hutchinson, paralysed for about 15 years, guided a robot arm to lift a bottle and drank her coffee.
- e.g. A person who cannot move a hand chooses letters on a screen by trying to move it.
- e.g. The sensor reads only a few hundred neurons out of about 8,600 crore.
- **Leigh Hochberg, John Donoghue and the BrainGate team:** The motor cortex keeps producing movement signals for many years after paralysis, so they can be read and put to use.
- **Doctors and scholars of medical ethics, such as Judy Illes:** An implant means brain surgery and care for life. The risks must be weighed afresh for each person, and trial volunteers must not be abandoned if a company closes.
### Signals for speech can be turned into words, so brain privacy now matters · *debated*
Speaking is also movement, of the lips, tongue and throat. In 2023 Pat Bennett, who had lost clear speech to a nerve illness, took part in a trial at Stanford University. Tiny sensors had been placed in the part of her brain that drives the muscles of speech. When she tried to say a sentence, a network turned the firing patterns into words on a screen. The words came at 62 a minute. Ordinary talk is roughly 160 words a minute. About one word in four was wrong. In 2025 the same group reported picking up a little silent 'inner speech' in four volunteers, with many errors. They also tested a password that the person thinks, to switch the reader on. Today's implants cannot read thoughts in general. The question of who may see brain signals has still become real.
- e.g. Pat Bennett wrote that she hoped such devices would help people who cannot speak to stay connected to the wider world.
- e.g. Before such trials, a person who could not move might spell with eye blinks, at about one word in two minutes.
- e.g. In 2021 Chile changed its constitution to protect the activity of the brain.
- **People who have lost speech, such as Pat Bennett:** For them the device restores conversation, work and friendship. They ask that the research be done quickly and made affordable.
- **Rafael Yuste, a brain scientist who campaigns for 'neurorights':** Brain signals are the most private information a person has. Laws should protect them before any device for the general public can record them.
### Can a machine be creative? · *debated*
In 1843 Ada Lovelace wrote notes on a calculating engine designed by Charles Babbage. She wrote that the engine could do whatever people know how to order it to do, and could originate nothing. In 1950 Alan Turing argued against her. A machine shaped by examples, he said, could surprise its makers. Go is a board game about 2,500 years old, from China. In 2016 the program AlphaGo played Lee Sedol of Korea, winner of 18 world titles. Its weights had been set from human games, and then from very many games against copies of the same program. In the second game its 37th move was one that, by its makers' figures, a person would play about once in 10,000. Experts first called the move a mistake. The move won the game.
- e.g. In the fourth game Lee Sedol's 78th move was also rated at about 1 in 10,000, and he won that game.
- e.g. A network asked for a picture 'in the style of Raja Ravi Varma' recombines features drawn from very many existing pictures.
- e.g. A child who invents a new rule for a street game has made something nobody taught her.
- **Ada Lovelace, 1843:** A machine carries out what it is set to do. Whatever seems new traces back to the people who set it up.
- **Alan Turing, 1950:** A machine shaped by experience can do what nobody put into it, and its makers can be as surprised as anyone.
- **Lee Sedol, after the match:** He said the move changed his mind, and that he found it creative and beautiful.
- **Margaret Boden, a British scholar of creativity:** An idea is creative if it is new, surprising and valuable. By that test the move may count. Whether anyone was there to mean it is a separate question.
### Is a brain a kind of computer, or is that only a comparison? · *debated*
**Definition:** To compute is to turn inputs into outputs by following rules. Whether brains do only that is disputed.

Gather what the cards have shown. Brains and networks share some things: units that add up inputs, layers, and connections whose strength changes with experience. They differ in much. Neurons are alive, slow and richly branched. Brains grow inside bodies that eat, sleep, move and act on the world. Brains learn from few examples, and each kind of animal has a different plan. Some scientists say a brain is a computer made of cells. Others say 'computer' is only the latest comparison. In earlier centuries people compared the brain to a system of water pipes, then to a clock, then to a telephone exchange. Each comparison used the most advanced machine of its day, and each captured something and missed much.
- e.g. Shared: adding up inputs, layers, and connections that change with experience.
- e.g. Different: a brain repairs itself, runs on about 20 watts and belongs to a body with needs.
- e.g. A weather program computes a storm, and nothing gets wet.
- **Warren McCulloch and Walter Pitts, 1943, and many brain scientists since:** Neurons carry out logical operations. So the brain literally computes, and thinking is computing done by cells.
- **John Searle, an American philosopher:** A program only shuffles symbols by rule. He argued that shuffling symbols can never amount to understanding what the symbols mean.
- **Researchers of embodied minds, such as Evan Thompson and Anil Seth:** A mind belongs to a whole living body who must keep itself alive. Take away the body and its needs, and the comparison with a computer breaks down.
### Could a computer have experience? Nobody knows, and views differ widely · *debated*
**Definition:** Experience, here, means that it is like something to be a being: to taste a mango, feel pain or see red. Science has no agreed account of how experience arises.

When you taste a mango, there is something it is like for you. That is experience. Science can trace which neurons fire when you taste. Science cannot yet say why any firing comes with an inner taste at all. In 2024 many scientists signed the New York Declaration. It says there is strong evidence of experience in mammals and birds. It also says there is a realistic chance of experience in fishes, octopuses, crabs and insects. For computers there is no agreement, and no accepted test. In 2023 a group of 19 researchers checked existing AI programs against the main scientific theories. They judged that none was a strong candidate. They added that nothing obvious rules out machines that might be. A chat helper producing the words 'I feel sad' settles nothing either way.
- e.g. A crow, a bee and an octopus are living beings, and many scientists think it is a real possibility that each has some experience.
- e.g. A chat helper's sentence about feelings is produced from patterns in text written by people who had feelings.
- e.g. A parrot who says 'hello' and a recording that says 'hello' make the same sound for very different reasons.
- **Functionalist philosophers such as Hilary Putnam and Daniel Dennett:** Experience depends on the pattern of activity, whatever the material. The right pattern in a computer would have experience.
- **Anil Seth, a British brain scientist:** Experience is tied to being alive, in a body that must keep itself going. A computer is not alive, so a clever one may still have none.
- **Giulio Tononi, who proposed integrated information theory:** What matters is how a thing is physically wired. An ordinary digital computer has almost none of the needed wiring, whatever program it runs.
- **Panpsychists such as Philip Goff, and the Advaita Vedanta tradition of India:** Consciousness is not produced by brains. Goff says it is a basic feature of all matter. Advaita teaches that consciousness is the ground from which everything arises.
### Using an AI helper safely · *defined*
**Definition:** An AI helper is a program that produces words or pictures from patterns. It can be wrong, and what you type may be stored. Use one only with a grown-up beside you.

Everything in this lesson works with paper, cards and beans. If you do use an AI helper, four rules keep you safe. First, use it only with a grown-up you trust beside you. Second, keep private things private. Never type your full name, school, address, phone number, passwords or photographs. The company that runs the helper may store what you type. Third, check anything important in a book or with a person who knows. You saw why: the helper was shaped to give likely words, and nothing checked that they were true. Fourth, the helper is built to sound friendly. If a chat ever leaves you scared, upset or uneasy, stop, close it and tell a grown-up you trust. If anyone is in danger, call 112. Childline, on 1098, is free for any child in India.
- e.g. A helper states a wrong date very confidently, so you check the date in a book.
- e.g. A chat asks which school you attend. You stop, close the window and tell a grown-up.
- e.g. A helper says it is your friend. It is a program producing likely words, and your real friends are the people who know you.

## Mostly agreed
- Connections between real neurons grow stronger when the neurons are active together. *How we know:* In 1973 Tim Bliss and Terje Lomo, working in Norway, measured this in rabbit brains. After a burst of signals, a synapse passed on stronger signals for hours.
- Learning changes the physical shape of a brain. *How we know:* In 2000 Eleanor Maguire's team scanned London taxi drivers, who must memorise thousands of streets. A part of the brain used for finding the way was larger in them, and largest in those who had driven longest.
- A network trained on examples can solve a problem that people could not solve by writing rules. *How we know:* A protein is a chain that folds into a shape. For 50 years nobody could work out the shape from the chain. In 2020 a network called AlphaFold, trained on known shapes, did so for many proteins. Its makers shared a Nobel Prize in 2024.

## How we found out
**Cathy Hutchinson, with Leigh Hochberg, John Donoghue and the BrainGate team, 2005 to 2012.** For many years, some doctors expected that when a body has not moved for years, the brain's signals for moving would fade away. It seemed sensible, because unused muscles do waste. Cathy Hutchinson of the United States had a stroke that left her unable to move her arms or legs or to speak. Her mind was clear. In 2005, many years after the stroke, she chose to join a trial called BrainGate. Surgeons placed a sensor with 96 hair-thin wires on her motor cortex. The neurons there still fired whenever she tried to move her arm. Session by session, a program was adjusted to match the firing to the movements she intended. In April 2011 she guided a robot arm to a bottle of coffee, raised it and drank through a straw. She had not served herself a drink in about 15 years. Leigh Hochberg, one of the scientists, said the team would never forget her smile.  
*What people believed before:* After many years without movement, the brain stops producing signals for movement. It was believable because muscles that are not used do waste away, and nobody had been able to look.

## Challenging perspectives
- **Computers are better than brains at everything.** (Newspaper headlines of the kind 'machine beats human champion'; *rejected*)  
  For: Computers add and search far faster than any person. Programs now play chess and Go better than the best human players.  
  Against: A child learns a new word from hearing it once or twice. A brain runs on about 20 watts, repairs itself and copes with places it has never seen.
- **Artificial intelligence works just like a human brain.** (Advertisements that say a program 'thinks like you do'; *rejected*)  
  For: Artificial networks borrowed adding-up, layers and adjustable connections from neurons.  
  Against: One real neuron needs a network five to eight layers deep to imitate. Networks need thousands of examples and are fooled by speckles no person can see.
- **A machine can only do exactly what people told it to do.** (Ada Lovelace, writing in 1843; *debated*)  
  For: Every sum a computer performs follows rules that people wrote.  
  Against: AlphaGo's weights were set by games and not by hand. Its 37th move in game two was one its makers did not expect.
- **Today's brain implants can read any thought in a person's head.** (Worried readers of news about brain chips; *rejected*)  
  For: Implants have turned attempted speech into text, and in 2025 a little silent inner speech as well.  
  Against: Today's sensors read a few hundred neurons in one small patch. They need weeks of training with the person's active help, and make many errors.
- **A program that talks like a person must feel like a person.** (Some people who chat with AI helpers for many hours; *debated*)  
  For: The words can sound caring and certain, and people naturally sense a mind behind fluent speech.  
  Against: The words are produced from patterns in human writing. Fluent words are not evidence of experience, and their absence in a crow or a baby is not evidence against.
- **The brain is a computer.** (Many brain scientists and engineers since McCulloch and Pitts in 1943; *debated*)  
  For: Neurons add up signals and fire by a threshold, and networks built on that idea can recognise pictures and speech.  
  Against: Brains are alive, belong to bodies and change themselves chemically. Earlier ages were just as sure that the brain was a clock or a telephone exchange.

## Roots
We have been learning how neurons signal, how engineers turned one idea from neurons into sums, and where brains and programs differ. Now we ask what that tells us about ourselves and the world.

**Deep truth.** In the Mango Machine, two saucers of beans came to give the right answer for every card. Nobody tasted anything at the table to make that happen. Only beans were moved after mistakes. So right answers can be reached without any tasting at all. What a thing does, and whether there is experience there, are two separate questions.  
*Habit it breaks:* We judge from outside. If a thing answers well or speaks smoothly, we assume someone is there. If a being is silent, like a bee, we assume nobody is. The label 'clever' gets confused with 'someone who experiences'.  
*Evidence:* The bean weights settled at one for softness and two for smell after three rounds, by Rosenblatt's rule alone. A honeybee, who cannot say a word, learns 'same' and 'different'.

- *who am i:* You can do sums, and so can a calculator. You can also taste a mango, and there is something it is like for you. Science can follow your neurons firing and cannot yet say why the tasting is there. So the part of you that experiences is not explained by listing what you can do.
- *what is life:* A bee, a crow and an octopus have brains built on three different plans, and each meets the world in her own way. A brain is one of life's ways of sensing and choosing. Cells without any brain also sense and respond. So thinking is wider than any one design.
- *what is this world:* People have made machines that give right answers by sums alone. That makes an old question sharper. Is experience something that certain patterns produce? Or is consciousness there first, as the ground from which brains and machines both arise? The world has not yet told us.

You began by asking whether beans that sort mangoes are doing what you do when you learn. The cards showed how much was borrowed from neurons, and how much was left behind. Then the comparison reached its limit. Every test in this lesson measures what a thing does. None measures whether there is experience. That gap is not a failure of the lesson. It is the place where science, at present, stops, and where you are invited to keep asking.

- **Panchatantra, book 5 (Ill-Considered Action), the tale of the Lion-Makers:** Three learned men used their skill to bring a dead lion back to life. A fourth man had little learning and good sense. He warned them and climbed a tree. The lion woke and killed the three scholars. (Skill at producing a result is one thing, and sense about whether to produce it is another. A powerful tool needs people who ask what it will do.)
- **Tirukkural, verse 140:** “உலகத்தோடு ஒட்ட ஒழுகல் பலகற்றும் / கல்லார் அறிவிலா தார்” Thiruvalluvar wrote, in our own words: some people learn many things and do not learn to live in harmony with the world. They are still without knowledge. (A chat helper can produce a great deal of learned text. The Kural asks for something text does not supply: living well among others.)
- **Advaita Vedanta, as taught by its teachers (a paraphrase, with no verse cited):** Consciousness is the ground of everything that exists. It is not something that brains make, and it is not the property of humans alone. (This is one answer to the question the science leaves open. Other answers say experience comes only from living bodies, or from certain patterns of activity. Nobody has settled it.)
- Science (settled): An artificial neuron's weights can be set by nudging them after mistakes.
- Science (settled): Signals read from the motor cortex can guide a robot arm.
- Science (debated): Whether a brain is literally a computer is argued.
- Science (open): Why any physical activity comes with experience is unexplained. The philosopher David Chalmers named this the hard problem in 1995.
- Other view, Daniel Dennett, an American philosopher: He argued that the two questions are not separate at all. On his view, once we have explained everything a brain does, nothing is left over to explain. The sense that experience is something extra is itself one of the things brains do. If so, a machine that did all that a brain does would have all that a brain has.
- Practice, Taste, then count (3 min): Take a small piece of fruit. Before you eat, close your eyes and notice the weight in your fingers and the smell. Now eat slowly. For ten slow breaths, only taste. Do not name anything. Then open your eyes and ask yourself quietly: which part of that could be written as numbers, and which part could not? You do not need an answer.
- Ask: How do you know that a friend tastes a mango as you do? What is your evidence?
- Ask: What should never be decided by a program alone, and why?
- Ask: If a silent being, such as a bee, has experience, what would that change about how you act?

## Deep and big questions
- *deep:* The beans ended with the right weights, and nothing on the saucers ever tasted a mango. Is getting the answers right the same as knowing? (hint: Ask what Paati has that two saucers of beans lack. Then ask whether a thousand saucers would have it.)
- *deep:* If a machine makes a move that nobody taught it, who made the move? (hint: List everyone and everything involved: the people who built the program, the players of the old games, the sums themselves.)
- *big:* Would you ride in a car whose camera a few stickers could confuse? (hint: People are fooled too, by fog and tiredness. Think about what checks each kind of driver needs.)
- *big:* Who should be allowed to see signals recorded from your brain? (hint: Think of doctors, families, companies, employers and governments, one at a time.)
- *deep:* If every neuron of a brain were copied into a computer, sum for sum, would anyone be at home inside? (hint: Think of a program that works out tomorrow's rain. Is a mind more like the rain or more like the working out?)
- *deep:* A bee, a crow and an octopus each do clever things with very different brains. What, then, is a brain for? (hint: Look for what the three have in common. It is not size, shape or layers.)
- *big:* A chat helper can sound kind. Does it matter whether anyone is there, if the words help? (hint: Compare a comforting letter from a friend with the same words printed on a card in a shop.)
- *big:* Thousands of people labelled pictures so that networks could be trained. Who should get the credit and the pay when the network is sold? (hint: Think about a weaver, the loom-maker and the shop that sells the saree.)
- *big:* People once said the brain was a clock, then a telephone exchange, now a computer. What might people compare it to in a hundred years? (hint: Each comparison used the most advanced machine of its time. What does that tell you about the comparisons?)

## Story: The Mango Machine
*Kavya, her grandmother and her cousin Meena are imagined. The rule they use is Frank Rosenblatt's perceptron rule of 1958, and the numbers in the story really do work out this way. The beans do not know or learn anything in the story: their number is changed by Kavya, following the rule.*

Every May, mangoes came to Paati's house in Salem in great sacks from the farm. Some were ripe and sweet. Some were hard and sour, and needed a few more days in the rice bin.

Paati could tell which was which in a second. Kavya could not.

'How do you know?' Kavya asked, holding up a mango that looked perfect.

'Not ripe,' said Paati, without looking up from her newspaper.

That evening Kavya's cousin Meena called from Bengaluru, where she studied computers. 'The programs I work on are made of pretend neurons,' she said. 'Each one is only a sum. When the answer is wrong, the numbers are changed a little. That is all.'

After the call, Kavya sat at the kitchen table with her notebook. 'Paati, I am going to build a machine that sorts mangoes.'

'With what? We have the old radio and nothing else.'

'With beans,' said Kavya.

She took twelve mangoes from the sack. She gave each a softness score from 0 to 3 by pressing gently with her thumb. She gave a smell score from 0 to 3 by sniffing near the stem. Paati sorted the same twelve into ripe and not ripe. Kavya wrote Paati's answer on the back of each card, without looking.

Then she put two steel saucers on the table, one for softness and one for smell. 'Softness matters most, I think.' She put three beans on the softness saucer and one bean on the smell saucer.

'Now the rule. Multiply each score by its beans, and add. If the total is 6 or more, I say ripe.'

Paati pulled her chair closer.

The first card was soft and sweet-smelling. Three times three, plus three times one. Twelve. 'Ripe!' Kavya turned the card. Ripe. A tick.

The fourth card was hard as a stone but smelled wonderful. Zero for softness, three for smell. Total, three. 'Not ripe.' She turned the card. Paati had written ripe.

'Wrong. I said no and the answer was yes. So I add a bean to each saucer whose score was above zero.' Only smell had scored above zero, so smell got one more bean. Now softness had three and smell had two.

The seventh card was very soft and had no smell at all. Nine. 'Ripe!' She turned the card. Not ripe.

'Ah,' said Paati. 'Soft from being bruised in the sack. No smell, no sweetness.'

'I said yes and the answer was no, so I take a bean away.' She took one from softness.

By the end of the first round there had been three mistakes, and each saucer held one bean. 'Again,' said Kavya. Same cards, same order. This time, two mistakes. 'Again!' In the third round every card came out right.

Kavya looked at the saucers. One bean for softness. Two beans for smell.

'Smell counts twice as much as softness,' she said slowly. 'I never chose that. I believed the opposite.'

Paati laughed and picked up the bruised mango. 'Your saucers have ended where I ended long ago. Trust your nose at the stem end.'

Kavya rang Meena to tell her. 'So my beans are as good as Paati now.'

'On those twelve cards, yes,' said Meena. 'Give me a thousand saucers and ten thousand mangoes. Colour, weight, wrinkles, everything. Then the sums would beat any grandmother in Tamil Nadu. It is only a matter of size.'

Paati had heard. She took the phone. 'Meena, has your thousand-saucer machine ever eaten a mango?'

There was a pause. 'It does not need to, Paati. It only has to give the right answer.'

'Then who taught it the right answer?' said Paati. 'I did. And who taught me? My tongue, sixty summers of it. Your sums stand on my tasting.'

'That is true today,' said Meena. 'Some people at my college think that if the sums get rich enough, something like tasting will be there too. Others say never, because sums are not alive. Nobody has found a way to check.'

Paati handed the phone back and began to cut the ripest mango.

Kavya wrote in her notebook: The saucers got every card right, and the saucers never tasted anything. Paati tasted first. Under it she wrote a question. If the answers are the same, how would I ever tell the difference from outside?

Then Paati gave her a slice, and for a while she stopped writing.

**For the parent:** A rule's numbers can be nudged, mistake by mistake, until every answer is right. Right answers alone do not show whether anyone is tasting, and nobody yet knows how to check from outside.

- Ask: What did the saucers end up showing that Kavya had not expected?
- Ask: Meena said it is only a matter of size, and Paati asked who taught the machine the right answer. What is each of them pointing at?
- Ask: Kavya asked how she could tell the difference from outside. Can you think of any test?

## Games
### g1 · Brain, computer or both? 16 cards to sort (20 min)
- **rules:** Shuffle the cards and place them face down. With 3 or 5 players, set the last card (the octopus) aside so 15 cards go round evenly.; On your turn, read a card aloud and put it under Brain, Computer or Both.; Give one reason for your choice.; Turn the card over. A match scores 2 points. A good reason scores 1 point even if your choice was different.; After all 16 cards, pick the card everyone argued about most.
- **Printable cards: 16 two-sided cards: an ability on the front, the best answer and a reason on the back:** Adds a million big numbers in one second. (back: Computer. A chip takes billions of steps each second.); Learns a new word after hearing it once or twice. (back: Brain. Young children often learn a word from very few examples.); Keeps working after a few of its parts are damaged. (back: Brain. Other neurons can often take over some of the work.); Remembers every word of a thousand books exactly. (back: Computer. Stored text stays exactly the same.); Recognises a familiar face in under a second. (back: Both. Brains do this easily, and picture programs can sort faces too, with mistakes.); Gets fooled by a faint pattern nobody can see. (back: Computer. Adversarial images fool picture programs but not people.); Gets fooled by an optical illusion. (back: Brain. Illusions trick the way our brains fill in what we see.); Finds strong Go moves by practising against copies of itself. (back: Computer. The AlphaGo program, made by a team at DeepMind, was adjusted this way and also searches ahead.); Learns by changing the strength of its connections. (back: Both. Synapses change in brains, and weights change in networks.); Works with crores of slow parts all at the same moment. (back: Brain. Neurons are slow, but crores work in parallel.); Has reasons, wishes and feelings about a sweet mango. (back: Brain. People and other animals have these. Whether any computer could have them is something nobody agrees on.); Bends a straight wire into a hook to reach food. (back: Brain. A New Caledonian crow called Betty did this in a laboratory in 2002.); Learns that two shapes are the same or different. (back: Both. Honeybees, with about a million neurons, can learn this, and so can programs adjusted with many examples.); Needs thousands of labelled pictures to get good at sorting cats. (back: Computer. Many picture programs need huge numbers of examples.); Plans to move a hand years after the hand stopped moving. (back: Brain. The motor cortex kept making plans in BrainGate participants.); Works eight arms, each partly by itself. (back: Brain. An octopus has most of her neurons in her arms, and each arm works partly by itself.)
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
  *Parent does:* Draw two cards that score 6 or more but are clearly not bananas. A long, thin yellow crescent moon scores 3 plus 2 plus 2, which is 7. Then draw two bananas that score under 6, such as a green banana or one seen from the end. Score each card.  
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
  *Parent says:* A neuron is slow, but crores work together at the same moment.  
  *Child mode:* Write one sentence about why the brain can be fast with slow parts.
  - Check: Why can the brain recognise a face in under a second with slow neurons? → **Crores of neurons work in parallel**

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
  *Parent does:* 1. Add ten more training cards, so you have twenty. 2. Score your rule on the twenty training cards and look at the ones it gets wrong. 3. Change the marks, or add a feature you had missed. 4. Score the same ten test cards again and write the number down.  
  *Parent says:* Change the marks because of what went wrong. That is what training is, done slowly by hand.  
  *Child mode:* Add ten cards. Fix your marks. Score the same ten test cards again.
  - Note: Keep the test cards the same all week. Changing them would make the three scores impossible to compare.
- **p1s4 (20 min)**  
  *Parent does:* 1. Add twenty more training cards, so you have forty. 2. Score your rule on the forty training cards and change the marks again where it goes wrong. 3. Score the same ten test cards. 4. Write the number next to your other two.  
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
1. (mcq) How does a neuron send its signal onwards?  
   Options: As a slow stream of blood / As a quick all-or-nothing electrical pulse called a spike / As a louder pulse when the signal is stronger / As a photograph  
   **Answer:** As a quick all-or-nothing electrical pulse called a spike. *Why:* A spike is like a doorbell. A harder press does not ring louder.
2. (fill) The tiny gap where one neuron passes a signal to the next is called a ____.  
   **Answer:** ['synapse']. *Why:* The fibre releases chemicals into the gap.
3. (truefalse) A neuron is a living cell.  
   **Answer:** True. *Why:* True. Neurons use food and oxygen and repair themselves.
4. (mcq) What does an artificial neuron do with its inputs?  
   Options: Stores them as a photograph / Sends them to the muscles / Eats them / Multiplies each by a weight, adds, and compares with a threshold  
   **Answer:** Multiplies each by a weight, adds, and compares with a threshold. *Why:* It is only a small sum. Nothing in it is a cell or alive.
5. (count) Softness 2 has weight 1, and smell 3 has weight 2. What is the total?  
   **Answer:** 8. *Why:* 2 times 1 is 2, and 3 times 2 is 6. 2 plus 6 is 8.
6. (truefalse) A perceptron changes its weights when its answer is right.  
   **Answer:** False. *Why:* False. After a right answer nothing changes.
7. (write) In the Mango Machine, what did the beans settle on?  
   **Answer:** Smell counted about twice as much as softness for ripeness.. *Why:* The final weights were 1 bean for softness and 2 for smell.
8. (mcq) Nerve signals are slower than chip signals. How can the brain still recognise a friend's face in half a second?  
   Options: Crores of neurons each do a little, all at the same moment / Each neuron is faster than a chip / The brain keeps a photograph of every face / Faces are very simple  
   **Answer:** Crores of neurons each do a little, all at the same moment. *Why:* This is working in parallel.
9. (match) Match each word to its meaning.  
   **Answer:** Spike → a quick electrical pulse of a neuron; Synapse → the tiny gap between two neurons; Weight → how much an input counts; Layer → a row of artificial neurons. *Why:* These words appear throughout the lesson.
10. (order) Put these in the order a layered network works on a picture.  
   **Answer:** ['A picture goes in', 'Tiny edges are picked out', 'Edges join into curves', 'Curves join into whole shapes']. *Why:* Each layer builds bigger patterns from smaller ones.
11. (write) What did the sensor on Cathy Hutchinson's brain pick up, and what did the program do with it?  
   **Answer:** It picked up spikes from neurons in her motor cortex. The program matched the patterns to intended movements and moved a robot arm.. *Why:* The neurons still fired when she tried to move.
12. (sort) Sort each as 'done by a brain-computer interface' or 'not done'.  
   **Answer:** moving a robot arm → Done; turning attempted speech into words, with errors → Done; reading any thought at all → Not done; moving a cursor on a screen → Done. *Why:* Today's implants read movement and speech plans from small areas.
13. (label) Label this drawing of the Mango Machine.  
   **Answer:** ['the inputs: the softness and smell scores', 'the weights: the beans on each saucer', 'the answer: the word on the back of the card']. *Why:* Each part has a job in the machine.
14. (mcq) Which is a safe way to use an AI helper?  
   Options: Type your school and address, because the chat asks / Believe every date it gives / Use it only with a grown-up you trust beside you / Keep chatting if it makes you uneasy  
   **Answer:** Use it only with a grown-up you trust beside you. *Why:* Keep private things private, check what matters, and stop if a chat upsets you.
15. (perspective) Is a brain a kind of computer?  
   **Answer:** Answers vary. A strong answer names something brains and networks share and something they do not.. *Why:* The question is still open.
### Brains and computers (stretch) (stretch, 15 questions)
1. (mcq) The Mango Machine said 'ripe', but the right answer was 'not ripe'. What does the rule do?  
   Options: Adds a bean to both saucers / Changes nothing / Throws the card away / Takes one bean from each saucer whose score was above zero  
   **Answer:** Takes one bean from each saucer whose score was above zero. *Why:* A wrong yes means the weights were too big.
2. (mcq) Who gave a rule in 1958 that lets examples choose the weights?  
   Options: Frank Rosenblatt / Ada Lovelace / Yann LeCun / Alan Turing  
   **Answer:** Frank Rosenblatt. *Why:* His perceptron nudges its weights after each mistake.
3. (fill) A device that turns brain signals into actions is a brain-computer ____.  
   **Answer:** ['interface']. *Why:* BrainGate is one example.
4. (fill) A picture changed slightly on purpose so that a machine gives a wrong answer is an ____ image.  
   **Answer:** ['adversarial']. *Why:* The panda turned gibbon is the famous example.
5. (truefalse) Hubel and Wiesel found layers of neurons in the seeing part of a cat's brain.  
   **Answer:** True. *Why:* True. First-layer neurons fired for short edges, and neurons further in for corners and shapes.
6. (match) Match each researcher to their work.  
   **Answer:** Donald Hebb → proposed that synapses used together grow stronger; Ian Goodfellow → showed the panda and gibbon trick; Brenden Lake → tested learning new letters from one example; Joy Buolamwini and Timnit Gebru → tested face programs and found they worked worse for some people. *Why:* Each changed how we think about brains and machines.
7. (write) Why must the brain work in parallel?  
   **Answer:** Neurons are slow, so only by all working at once can they recognise a face in under half a second.. *Why:* Feldman and Ballard found there is time for only about a hundred steps in a row.
8. (write) In One Look, why could you spot zibs after only one example?  
   **Answer:** You already knew about circles, dots and tails, so you only had to learn how they fit together.. *Why:* People use what they already know to learn fast.
9. (count) Round 1 had 3 mistakes, round 2 had 2 and round 3 had 0. What is the total?  
   **Answer:** 5. *Why:* 3 plus 2 plus 0 is 5.
10. (sort) Sort each into 'brain' or 'computer'.  
   **Answer:** fooled by an optical illusion → Brain; fooled by a faint pattern nobody sees → Computer; crores of slow parts at once → Brain; very many fast steps in a row → Computer. *Why:* Each is fooled by different things and works in a different way.
11. (order) Put the movement interface story in order.  
   **Answer:** ['Signals from the brain no longer reach the muscles', 'A sensor is placed on the motor cortex', 'A program is trained to match firing patterns to movements', 'Trying to move the hand moves a robot arm']. *Why:* The neurons kept firing all along.
12. (draw) Draw two panda photos that look the same, and show what the network said for each.  
   **Answer:** Two matching pandas, one labelled panda 57.7 percent and one labelled gibbon 99.3 percent.. *Why:* The change was too faint for people to see.
13. (perspective) Should brain implants be offered to more people now?  
   **Answer:** Answers vary. A strong answer weighs benefits, risks and the person's own free choice.. *Why:* Both views care about patients.
14. (mcq) Beniaguev, Segev and London asked how big a network must be to act like one real neuron. What did they find?  
   Options: One artificial neuron was enough / A thousand layers / It needed five to eight layers / It could not be copied at all  
   **Answer:** It needed five to eight layers. *Why:* One real neuron behaves more like a small network than like one artificial neuron.
15. (mcq) What did the 2024 New York Declaration say?  
   Options: No animal has any experience / Strong evidence of experience in mammals and birds, and a realistic chance in insects / Only people have experience / Computers have experience  
   **Answer:** Strong evidence of experience in mammals and birds, and a realistic chance in insects. *Why:* For computers there is no agreement and no accepted test.
### Brains and computers (challenge) (challenge, 15 questions)
1. (write) Explain to a younger child how the beans were nudged, using one card.  
   **Answer:** The machine said not ripe for a ripe mango. We added a bean to each saucer with a score above zero. Next time smell counted more.. *Why:* A strong answer mentions a mistake and a change of weight.
2. (write) Why might a car that reads road signs be tested against stickers?  
   **Answer:** Small changes such as stickers can fool a network even when people still read the sign easily.. *Why:* This is a real safety worry.
3. (perspective) Was Ada Lovelace right that a machine can originate nothing?  
   **Answer:** Answers vary. A strong answer uses an example such as AlphaGo's 37th move.. *Why:* This argument is still alive today.
4. (mcq) A neuron fires 200 times a second. How many times does it fire in half a second?  
   Options: 400 / 20 / 100 / 1000  
   **Answer:** 100. *Why:* Half of 200 is 100.
5. (truefalse) A child of four has seen and heard very little of the world.  
   **Answer:** False. *Why:* False. A child of four has already had about 16,000 waking hours of seeing, hearing and touching.
6. (fill) Pat Bennett's implant put her attempted words on a screen at ____ words a minute.  
   **Answer:** ['62']. *Why:* Ordinary talk is over twice as fast.
7. (sort) Sort each as a feature of a handwritten 8 or not.  
   **Answer:** a loop at the top → Feature of 8; a loop at the bottom → Feature of 8; a straight tail → Not a feature of 8; the two loops touching → Feature of 8. *Why:* Networks pick out features like these in their middle layers.
8. (mcq) A speech program trained mostly on one accent makes more mistakes with other speakers. Why?  
   Options: Whatever is missing from the training examples is missing from the network / The program's screen is too small / Other accents are harder for all programs / Other speakers talk too slowly  
   **Answer:** Whatever is missing from the training examples is missing from the network. *Why:* The weights of a network come from its examples.
9. (count) With weights 1 and 2 and threshold 6, what smell score makes a mango with softness 0 ripe?  
   **Answer:** 3. *Why:* 3 times 2 is 6, which reaches the threshold.
10. (draw) Draw a blink board grid for the letters A to Z, with the most common letters first.  
   **Answer:** A grid of about 5 rows with letters such as A, E and I in the first row.. *Why:* Common letters first means fewer blinks.
11. (label) Label this drawing of a real neuron.  
   **Answer:** ['the branches: take in signals from other neurons', 'the cell body: the main part of the cell', "the long fibre: carries the neuron's own signal away"]. *Why:* One real neuron has thousands of synapses over its branches.
12. (match) Match each activity to what it showed.  
   **Answer:** Mango Machine → weights nudged after mistakes; One Look → learning from one example; Fool the Rule → a rule can be right for the wrong reasons; Many Hands → working in parallel. *Why:* Each activity tests one idea about brains and machines.
13. (write) Who should decide who may have a brain implant, and what should they ask first? Give one reason.  
   **Answer:** Answers vary. A strong answer weighs safety, privacy and the person's own free choice, with a medical team.. *Why:* Only hospital teams do this, and only with the person's free agreement.
14. (mcq) A chat helper says it is your friend. What is true?  
   Options: It is a person hiding behind the screen / It is your friend because it sounds kind / It checks that everything it says is true / It is a program producing likely words  
   **Answer:** It is a program producing likely words. *Why:* It is built to sound friendly.
15. (mcq) Which is a fair statement about computers and experience?  
   Options: Scientists have proved computers have experience / Views differ, and there is no agreed test / Scientists have proved computers have no experience / Only chat helpers can have experience  
   **Answer:** Views differ, and there is no agreed test. *Why:* In 2023 a group of 19 researchers judged that no present program was a strong candidate, and that nothing obvious rules out future ones.

## Videos
- **Paralysed woman moves robot with her mind - by Nature Video** (nature video, 5 min) id `ogBX18maUiM`: To see Cathy Hutchinson and the BrainGate trial of 2011 that the lesson describes. A grown-up should watch it first; it is calm and shows a real person who chose to take part. *Check:* 
- **Simple Explanation of Neural Networks** (Science Buddies, 4 min) id `2wrcv28ODNg`: A short, plain explanation of neural networks for a first look. Preview it first, since it replaces a longer video made for older students. *Check:* 
- **How To Play Go (Beginner Tutorial)** (Gather Together Games, 4 min) id `cFVM_hwh56s`: To see how the old board game Go is played, before the lesson's talk of the Go program AlphaGo. No screen time is needed for the rest of the lesson. *Check:* 

## Quiz
1. (mcq) A neuron receives nudges from thousands of other neurons. When does the neuron fire?  
   Options: Whenever one nudge arrives / Only when a nudge is very loud / When the nudges arriving together add up to enough / Never, because neurons do not touch  
   **Answer:** When the nudges arriving together add up to enough. *Why:* One nudge alone is too little. A neuron fires when the nudges add up.
2. (mcq) After many rides on a bicycle, the neurons used for balancing work better. What did Donald Hebb propose happens?  
   Options: A synapse used often when the next neuron fires grows stronger / New neurons grow in the legs / The skull gets larger / Spikes become louder  
   **Answer:** A synapse used often when the next neuron fires grows stronger. *Why:* This strengthening is one main way a brain changes when you learn.
3. (mcq) Weights are 3 for softness and 1 for smell. The threshold is 6. A mango scores softness 1, smell 2. What does it say?  
   Options: Ripe, because the total is 5 / Ripe, because the total is 7 / Not ripe, because the total is 3 / Not ripe, because the total is 5, under 6  
   **Answer:** Not ripe, because the total is 5, under 6. *Why:* 1 times 3 is 3, and 2 times 1 is 2. The total is 5.
4. (mcq) Both weights are 2 and the threshold is 6. A mango scores softness 2, smell 1. What is the answer?  
   Options: Not ripe, because the total is 4 / Ripe, because the total is 6 / Not ripe, because the total is 3 / Ripe, because the total is 8  
   **Answer:** Ripe, because the total is 6. *Why:* 2 times 2 plus 1 times 2 is 6, which reaches the threshold.
5. (mcq) A perceptron said 'yes' for a card whose right answer was 'no'. What does Rosenblatt's rule do?  
   Options: Makes those weights a little bigger / Changes nothing / Makes the weights of the inputs that were present a little smaller / Throws the card away  
   **Answer:** Makes the weights of the inputs that were present a little smaller. *Why:* A wrong yes means the weights were too big.
6. (mcq) A layered network reads a handwritten 8. What does it pick out first?  
   Options: Short strokes and edges / The whole numeral / The name of the writer / The two loops  
   **Answer:** Short strokes and edges. *Why:* Early layers find small features. Later layers join them into loops and the whole numeral.
7. (mcq) Neurons fire a few hundred times a second, yet you know a friend's face in half a second. What do the sums of Feldman and Ballard show?  
   Options: Neurons are faster than chips / The brain keeps every face as a photograph / The brain takes one step after another / Crores of neurons each do a little at the same moment  
   **Answer:** Crores of neurons each do a little at the same moment. *Why:* In half a second there is time for only about a hundred steps in a row, so the brain works in parallel.
8. (mcq) A faint pattern, too faint for anyone to see, made a network change 'panda' to 'gibbon'. What does this show?  
   Options: People can see the pattern if they look hard / It had found clues unlike the ones people use / The network is more careful than people / Pandas look like gibbons  
   **Answer:** It had found clues unlike the ones people use. *Why:* The network's clues work on ordinary photographs and break in strange cases.
9. (mcq) In 2015 volunteers saw letters from alphabets they had never met. What could people do?  
   Options: Copy and recognise a new letter after one look / Nothing without a thousand examples / Only name the letters / Only copy letters they already knew  
   **Answer:** Copy and recognise a new letter after one look. *Why:* Ordinary networks of that time could not do this from one example.
10. (mcq) A brain-computer interface for movement reads signals. From where?  
   Options: From the person's hand / From the person's eyes / From motor cortex neurons, which still fire when a person tries to move / From the muscles of the arm  
   **Answer:** From motor cortex neurons, which still fire when a person tries to move. *Why:* A program turns the firing patterns into a cursor or robot arm movement.
11. (mcq) A chat helper writes the words 'I feel sad'. What does that settle about whether it has experience?  
   Options: That it has experience / That it has none / That it is a person / Nothing, because it only produces words from patterns  
   **Answer:** Nothing, because it only produces words from patterns. *Why:* There is no agreed test for experience in a computer.
12. (mcq) A chat window asks for your phone number so it can 'help better'. What do you do?  
   Options: Type it, since the chat sounds friendly / Do not type it. Close the window and tell a grown-up / Type half of it / Type it if the chat promises to keep it secret  
   **Answer:** Do not type it. Close the window and tell a grown-up. *Why:* Keep private things private. The company running the helper may store what you type.

## Applications
- Phones use layered networks to sort photos, read handwriting and turn speech into text.
- Post offices and banks use networks to read handwritten addresses and cheques.
- Brain-computer interfaces are being tested in medical trials to help people with paralysis move cursors, robot arms and speak through a screen.
- Engineers test self-driving cars and medical scan readers against adversarial changes to make them safer.
- Bhashini, a government mission, builds speech and translation tools for many Indian languages. More people can then use services in the language they speak. Like any pattern-finding tool, it works better for some voices than others, so people keep testing it.
- Aadhaar can check a fingerprint, an iris or a face against stored patterns. Matching can fail, for example when hard work has worn a person's fingerprints. So there must always be another way, such as a one-time code, and a person to ask.
- In 2016, ICRISAT and Microsoft sent 175 farmers in Kurnool, Andhra Pradesh, Telugu text messages on when to sow groundnut. The advice came from programs that looked for patterns in 30 years of rain records. It was a small pilot, and farmers' own knowledge still mattered.

## Spotted around us
- When a phone suggests the next word as you type, it is using a trained network to predict the likely word.
- Watch someone choose fruit at a market. Count how many clues they use at once.
- With a grown-up beside you, try voice typing in your own language. Which words does it get wrong? Say nothing private.

## Open questions
- **How does a brain learn a new idea from one or two examples?** Scientists can watch single synapses change strength. They cannot yet follow how lakhs of such changes add up to one new idea.
- **Can a network be made that no adversarial image can fool?** Each defence built so far has been followed by a new way of fooling the network. Nobody has proved that a complete defence is possible.
- **Will implants ever read inner speech accurately, and can it be kept private?** In 2025 a Stanford team picked up a little silent inner speech in four volunteers, with many errors, and tested a thought password. The risks and the laws are still being worked out.
- **Does a chat helper understand anything?** There is no agreed test for understanding. Researchers who agree on exactly how the programs are built still disagree on this.
- **Could any computer have experience?** Science has no accepted account of how experience arises, even in people. Views run from 'only living bodies' to 'the right pattern anywhere' to 'consciousness is the ground of everything'.
- **Which animals have experience, and what is it like?** The evidence is strong for mammals and birds and growing for octopuses, fishes and insects. Experience cannot be observed from outside, so every claim rests on indirect signs.

## Questions to ask kids
- A mango expert notices colour, weight and smell all at once. What could you notice about something that two numbers could never capture?
- When did you last learn something new from just one example?
- People with paralysis sometimes choose to join implant trials. What would you want to ask before deciding?
- If a chat helper writes 'I feel happy', what would you want to know before believing it?

## Jokes
- What do you call a mango card with softness 3 and smell 3? *A perfect score.*
- What is the crunchiest part of a computer? *The microchips.*
- Why is an octopus a good example of working in parallel? *About two thirds of her neurons are in her arms, so each arm does part of the work.*
- Why did Kavya go through the cards three times? *Because the third round had no mistakes.*
- How many crows does it take to make a hook? *One crow and one twig.*
- Why is a brain like a kitchen at festival time? *Crores of cooks, all working at the same moment.*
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
