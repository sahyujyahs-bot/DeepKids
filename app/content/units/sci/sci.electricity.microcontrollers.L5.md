# The tiny computer inside things: how a microcontroller senses, follows a list and acts
`sci.electricity.microcontrollers.L5`

**Summary.** A washing machine fills with the right amount of water, spins, drains and beeps, and nobody stands beside it giving orders. What does the deciding? Inside is a microcontroller, a whole small computer on one chip. You learn how sensors tell it about the world, how a list of instructions steers it, and how it differs from a phone's computer. You act out a chip with paper, and ask who should decide what such a machine may do.

**Intro.** *Next time a lift stops at the floor you pressed, ask yourself how it knew where to stop, and how it remembered you pressed.* Somewhere in the lift there is a tiny computer with no screen and no keyboard. It reads buttons, counts floors and switches a motor, all day, every day. The same kind of tiny computer sits in a washing machine, a traffic light, a cycle speedometer and a talking toy. Today you will not build one. You will become one, using paper, a pencil and a family member. You will find out why such a simple thing can do so many jobs. This lesson uses no wires and no mains electricity at all.

## Learning outcomes
0. I can say what a microcontroller is: a whole small computer on one chip, built to do one job again and again.
1. I can say three ways a microcontroller differs from the computer in a laptop or phone, and say why the line between them is not sharp.
2. I can name the inputs, the sensors and the outputs of a machine such as a washing machine or a lift.
3. I can write a program as a list of instructions with a loop and an 'if', and follow one exactly as written.
4. I can explain how five machines each sense, decide and act: a washing machine, a traffic light, a cycle speedometer, a lift and a toy.
5. I can tell the story of how the microcontroller came about, and name people from India and elsewhere who are credited in it.
6. I can give two different views on who should decide what a machine may do, and on repair and electronic waste.

## Terms
- **Microcontroller**: A whole small computer on one chip, with a processor, memory and pins, made to do one job. *e.g.* The chip in a washing machine reads its buttons and switches its motor and valves.
- **Chip**: A small flat piece of silicon, with a huge number of tiny switches made on it, sealed in a plastic or ceramic case. *e.g.* A chip in a toy can be smaller than your fingernail.
- **Processor**: The part of a computer that follows instructions one at a time and does the small sums and choices. *e.g.* When the lift chip checks 'is the beam blocked?', the processor does the checking.
- **Memory**: The part of a computer that holds the program and the numbers it is working with. *e.g.* A cycle speedometer remembers how many turns the wheel has made.
- **Program**: A list of instructions that tells a computer exactly what to do, in order. *e.g.* 'Wait until the door is shut, then fill with water' is the start of a washing machine's program.
- **Instruction**: One small step in a program, such as 'turn the lamp on' or 'wait one second'. *e.g.* 'Turn the buzzer on' is one instruction.
- **Input**: Something that goes into a machine: a signal from a button or a sensor that tells the chip about the world. *e.g.* The press of a lift button is an input.
- **Output**: Something that comes out of a machine: a signal that makes a light, a sound or a motor do something. *e.g.* The beep at the end of a wash is an output.
- **Pin**: A metal leg of a chip where a signal goes in or out. *e.g.* One pin of a toy's chip is joined to its buzzer, and another to its button.
- **Sensor**: A part that changes its electrical signal when something in the world changes, such as light, heat, touch or a magnet. *e.g.* A tiny light sensor in a street lamp tells the lamp when it is getting dark.
- **Signal**: A change in electricity that carries a message, such as 'pressed' or 'not pressed' or a number. *e.g.* When you press a button, a signal tells the chip that the button is down.
- **Loop**: A part of a program that goes back to the start and runs again, again and again. *e.g.* A traffic light's program goes round green, yellow and red for ever.
- **Condition**: A question in a program with a yes-or-no answer, usually written as 'if'. *e.g.* 'If the door is open, stop the drum' is a condition.
- **Bug**: A mistake in a program, so that the machine does something the writer did not mean. *e.g.* A list that says 'wait 5 seconds' with no 'if' will miss a button pressed in those 5 seconds.
- **Clock**: The steady ticking inside a chip that sets the speed at which it takes its steps. *e.g.* A chip with a clock of 16 million ticks a second can do up to about 16 million small steps a second.
- **Flowchart**: A drawing of a program with boxes for actions, diamonds for questions and arrows for the order. *e.g.* A flowchart of a washing machine shows 'Is the door shut?' as a diamond.
- **Embedded**: Built into a thing so that you hardly notice it is there. *e.g.* The chip in a rice cooker is embedded, so you use the cooker and never see a computer.
- **Microprocessor**: A chip that holds only a processor, so memory and other parts must sit on separate chips beside it. *e.g.* A laptop has a microprocessor, and next to it separate memory chips.
- **Actuator**: A part that does something in the world when it gets a signal, such as a motor, a valve or a buzzer. *e.g.* A valve that lets water into a washing machine is an actuator.
- **Sleep mode**: A resting state in which a chip uses very little power and wakes when a sensor changes. *e.g.* A TV remote's chip rests until a key is pressed, so the cells last a long time.
- **Firmware**: The program that is stored inside a device and starts working whenever it gets power. *e.g.* A rice cooker's firmware runs the moment you plug it in.
- **Reading**: One measurement from a sensor, taken at one moment. *e.g.* A heat sensor gives a reading of 31 degrees Celsius.
- **Threshold**: The number at which a program changes what it does. *e.g.* A lamp switches on when the light reading falls below its threshold.
- **Pressure sensor**: A sensor that gives a signal that depends on how hard something pushes on it. *e.g.* A washing machine can find the water level from the push of air trapped in a thin tube.
- **Load cell**: A sensor that gives a signal that depends on how much weight is pressing on it. *e.g.* A lift can have one under its floor to find out if it is overloaded.
- **Infra-red**: Light that our eyes cannot see, but that many sensors can. *e.g.* A lift door uses an invisible beam across the doorway.
- **E-waste**: Old or broken electronic things that are thrown away, such as phones, chargers and toys with circuit boards. *e.g.* A dead talking toy with a chip inside is e-waste.
- **Right to repair**: The idea that people who own a thing should be able to fix it or have it fixed, with parts and information available. *e.g.* A repairer who can buy a new sensor for a washing machine is using this right.
- **Open-source hardware**: Designs for a device that are published openly so that anyone may study, copy and improve them. *e.g.* The Arduino boards' designs have been published so others can build their own versions.
- **Byte**: A small amount of stored information, enough for one letter or one number up to 255. *e.g.* A phone photo often takes up several million bytes.
- **RISC-V**: An open set of instructions for processors, published so that anyone may build a chip that follows it. *e.g.* Chips designed at IIT Madras use this open set of instructions.

## Explanations
### A microcontroller is a whole small computer on one chip, built to do one job · *defined*
**Definition:** A microcontroller is a chip that holds a processor, memory and pins for inputs and outputs, all together.

Look at the panel of a washing machine. When you press a button, something notices, decides and starts a motor. That something is usually a microcontroller. It is a small computer, with every part it needs squeezed onto one chip about as big as a postage stamp or smaller. It does one job for the whole of its working life, such as running a washing machine, a lift or a toy.
- e.g. A washing machine, a rice cooker and a TV remote each have one or more microcontrollers.
- e.g. Many cycle speedometers, talking toys and greeting cards that play a tune use a chip of this kind.
### A microcontroller has three working parts: a processor, memory and pins · *defined*
**Definition:** The processor follows instructions, the memory holds the instructions and numbers, and the pins connect the chip to the outside world.

The processor reads one instruction at a time from memory and does what it says. The pins are its only link with the world. Some pins listen, such as one joined to a button. Others speak, such as one joined to a buzzer. The chip in an Arduino Uno board is a popular teaching one. It has about 32,000 bytes of memory for the program and about 2,000 bytes for numbers it is working with. A phone photo often takes up several million bytes, so one photo is more than a thousand times too big for that working memory.
- e.g. A button joined to one pin tells the chip 'pressed' or 'not pressed'. A buzzer joined to another pin lets the chip make a sound.
- e.g. A chip may have anything from a handful of pins to a few hundred.
### A laptop or phone does many jobs, and a microcontroller does one job from the moment it gets power · *debated*
**Definition:** A microcontroller usually runs one program, started when power arrives, with no operating system to choose between programs.

A phone can run a game, a map and a camera, and you choose which. Its computer loads each program from a large store when you ask. A microcontroller has no such choice. Its one program is already in its memory, and starts the moment power arrives. It can run on very little power. A chip that rests most of the time can work for months on small cells. Many chips cost less than a cup of tea, though prices differ a great deal. The line between the two kinds is not sharp. A phone contains many microcontrollers beside its main computer, and some new chips are strong enough to run web pages.
- e.g. A phone's charging circuit, camera focus and touch screen each have their own small chips doing one job.
- e.g. A rice cooker's chip does one job for years and never needs an update.
- **Engineers who sort chips by what is on them:** A microcontroller holds a processor, memory and pins on one chip. A microprocessor holds only the processor, so memory and other parts must sit on chips beside it. By this rule the question has a plain answer for every chip.
- **The Raspberry Pi Foundation, which sells both kinds:** It sells a small board with a full computer on it, called the Raspberry Pi, and a board with a microcontroller on it, called the Pico. For these makers the difference is in what you do with it. One is a full computer that runs many programs. The other runs one program for one job. A few chips do both, so the border is a choice and not a law.
### A program is a list of instructions that the chip follows one step after another · *defined*
**Definition:** A program is a list of instructions, in order, that a computer follows exactly.

Think of a recipe card that says 'Boil water. Add rice. Wait twenty minutes. Turn off the heat.' A program is like that, with one big difference. A cook can use sense when the recipe is silly. A chip does exactly what each line says, and nothing else. Its steps are also very small. 'Turn the lamp on' is one step. 'Wait one second' is another. A chip with a clock of 16 million ticks a second can do up to about 16 million such steps in one second. A person doing one step each second would need about 185 days to do the same work.
- e.g. A greeting card's chip may have a list as short as 'when the card opens, play the tune, then stop'.
- e.g. A traffic light's list says to show red, wait, show green, wait, and then it repeats.
### A loop and an 'if' turn a list into a controller · *defined*
**Definition:** A loop sends the program back to the start, and an 'if' lets it choose between two paths by asking a yes-or-no question.

A list that runs once and stops is not much use in a washing machine. So the program goes round and round. Each time round it does three things. It reads the sensors, it decides using 'if' questions, and it acts. Here is a tiny example. If the door is open, stop the drum. If the door is shut and the water is low, open the water valve. The program asks both questions again and again, many times every second. So the machine reacts almost at once.
- e.g. A lift's loop asks again and again: has a button been pressed, is the door clear, is the lift on a floor?
- e.g. A street lamp's loop asks again and again: is the light reading below the threshold?
### A chip reaches the world through sensors, and a sensor gives it only a signal · *defined*
**Definition:** A sensor is a part that changes its electrical signal when something in the world changes. The chip reads the signal as a number or as yes and no.

A chip has no eyes or skin. It can only read electricity. So every thing it knows comes through a sensor that turns light, heat, push, sound or a magnet's nearness into a signal. A light sensor lets more current through in bright light. A heat sensor changes the same way with heat. A cycle speedometer has a magnet on a spoke and a small switch on the fork that closes each time the magnet passes. The chip only sees 'closed, open, closed, open'. From that it works out how fast you ride. Living cells do the same thing. A bacterium has sensors for sugar, and a fingertip has sensors for touch.
- e.g. A washing machine finds the water level from the push of air trapped in a thin tube. The chip never sees water.
- e.g. A hand-dryer or automatic tap sends out invisible infra-red light and senses it bouncing back from your hand.
- **Electronics engineers:** A sensor is a part whose electrical behaviour depends on something in the world. A chip reads that behaviour as a number. Sensors for light, heat, push, sound, speed and magnets are made in huge numbers and cost very little.
- **Biologists who study how living beings sense:** Cells in living beings do something similar. A bacterium has sensors on her surface for sugar and decides to swim towards it. The human body has many kinds of sensors, for touch, heat, balance, pain and hunger, among others. Sight, hearing, smell, taste and touch are only five of the best known.
### A chip acts through pins that switch bigger parts on and off · *defined*
**Definition:** An output pin gives out a small signal, and a bigger switch worked by that signal does the heavy work.

A pin on a chip can give out only a very small current. That is enough to switch an LED on, but not a motor or a valve. So the chip drives a small switch, such as a transistor or a relay, and that switch carries the bigger current. You can think of the pin as a finger on a switch. The finger does not need to be strong. The parts that do the work are called actuators. They include motors, valves, buzzers and lamps. In a washing machine, the chip never touches the wall power. It only tells a switch to close.
- e.g. A lift's chip tells a switch to run the motor. The chip itself uses far less power than the motor.
- e.g. A toy's chip drives a buzzer and a small motor, each through its own small switch.
### A chip believes its sensors, so a dirty or faulty sensor makes it act on a wrong picture · *defined*
**Definition:** A program can only act on the readings it gets. If a reading is wrong, the machine acts wrongly, and with no doubt at all.

Imagine the thin tube that tells a washing machine its water level gets blocked with lint. The chip reads 'water level: empty' while the drum is full. It keeps filling. Nothing is wrong with the chip. Everything is wrong with what it was told. Careful program writers plan for this. A chip can read a sensor many times and take the middle value. It can also check one sensor against another. It can stop with an error message if a reading makes no sense, such as a drum that stays full and never drains. Writers can only plan for failures they can imagine.
- e.g. A cycle speedometer on a bike with a loose magnet shows a speed of zero while you pedal hard.
- e.g. A street lamp with a dusty light sensor may think it is night at noon and stay on.
- **Engineers who design for safety:** Never trust one sensor for something that matters. Use two sensors that work in different ways, and let the chip stop the machine if they disagree. This makes a lift or a medical machine much safer.
- **Engineers who design for low cost:** A second sensor adds cost, and a cheap washing machine must be cheap. Make the one sensor good, make the program check for readings that make no sense, and show a clear error message. Which choice is right depends on how much harm a failure would do.
### A chip follows its list exactly, so a list with a gap has a bug · *defined*
**Definition:** A bug is a mistake in a program, where the list does not say what the writer meant.

A person who gets a confusing instruction asks what it means. A chip never asks. Suppose a crossing light's list says 'Show red. Wait 5 seconds. Check the button.' A walker who presses during those 5 seconds is ignored until the next check. Nobody meant that, but the list did not say otherwise. In 1996 the first Ariane 5 rocket broke up about 37 seconds after its start sequence began, around 30 seconds after lift-off. Reports found a fault in its software. A number was too big for the space set aside for it, in a program reused from the older rocket. Writers cannot picture every case, so careful teams test their lists in many strange situations before anyone depends on them.
- e.g. A washing machine cannot look inside the drum, so its lid switch is a rule that someone wrote, to stop the drum when the lid opens.
- e.g. An old calculator may give wrong answers when a button is pressed before the last sum has finished.
### The decision is made when the list is written, and the chip carries it out later · *debated*
**Definition:** A microcontroller makes no choices that its writer did not give it. Its 'decisions' are rules that someone chose in advance.

Think about the lift that refuses to move when it is overloaded. The lift has not weighed anything up. Someone wrote 'if the weight is more than the limit, do not move', and the lift follows it. All the care and judgement were put in on the day the list was written. The chip applies it fast, without tiring, and in the same way every time. This is both its strength and its weakness. The rule can be fair or unfair, wise or silly, and the chip will never question it. Whether following a list can be called thinking is something people argue about, so read the views below.
- e.g. A traffic light's timings were chosen by a traffic engineer who counted cars on that road.
- e.g. A talking toy's replies were chosen by whoever wrote them, and the toy cannot say anything else.
- **John Searle, philosopher (1980):** Searle imagined a person who follows rules for handling Chinese symbols and has no idea what they mean. He said this person does not understand Chinese, so following a list is not understanding. He called it the Chinese room. Many thinkers disagree, but the argument is still discussed.
- **Norbert Wiener, mathematician (1948):** In his book Cybernetics, Wiener studied how machines and living beings steer themselves by feedback. The helmsman who steers a ship is one example, and the word cybernetics comes from the Greek word for steersman. He saw the same pattern of sensing and correcting in a machine and in an animal. He thought it was one idea worth studying.
- **DeepKids method:** Thinking is a basic process of sensors, signals and switches, and brains are one kind of hardware for it. A chip's sense-decide-act loop is a very small case of that same process. A bacterium's loop was shaped by her ancestors and she can change it as she lives. A chip's loop is fixed by its writer. Whether there is any inner experience in a chip is unknown, because science has no final definition of thinking or of consciousness.
### The idea of a program is much older than chips, and many people who made it are left out of the story · *defined*
**Definition:** A program, a list of exact steps that a machine follows, was invented long before electronic computers.

A loom built by Joseph Marie Jacquard in 1804 wove patterns from a chain of punched cards, so the pattern was a list. In 1843 Ada Lovelace published notes on a planned machine called the Analytical Engine. They include a step-by-step method for it to work out a series of numbers. In 1206 CE, Ismail al-Jazari wrote about machines that played music with pegs on a turning drum. Moving the pegs changed the tune. In 1945 and 1946 six women worked out how to program the ENIAC computer. They were Kay McNulty, Betty Jennings, Betty Snyder, Marlyn Wescoff, Fran Bilas and Ruth Lichterman. Their work was long left out of the story. Margaret Hamilton led the team that wrote the software for the Apollo flights to the Moon.
- e.g. In a music box, the pins on a drum are a program. Move a pin and the tune changes.
- e.g. A kolam drawn in a fixed order of dots and curves is also a list of steps, though no machine reads it.
- **Historians who credit Ada Lovelace:** Her notes of 1843 describe a method for a machine to follow. They suggest that such a machine might one day work with more than numbers, such as music. For these historians, she saw what a program could be.
- **Historians who say her part has been overstated:** They point out that Charles Babbage had written other programs for the Analytical Engine before her notes, and that her notes were built on his design. They still agree that her notes were remarkable. Historians do not agree on how much of the thinking in them was hers.
### The first microcontrollers came in the 1970s, and the Arduino made them easy for everyone in the 2000s · *defined*
**Definition:** The microcontroller grew out of the microprocessor of 1971. Texas Instruments sold one of the first complete ones, the TMS1000, in about 1974.

In 1971 the company Intel released the 4004, a processor on one chip. A team that included Federico Faggin, Ted Hoff, Stan Mazor and Masatoshi Shima designed it. It still needed other chips beside it. Soon after, engineers at Texas Instruments, including Gary Boone and Michael Cochran, designed a whole calculator on a single chip in 1971. That design was the foundation for the TMS1000, announced in 1974, which went into calculators and toys. Later came the 8051, designed by Intel in 1980, which is still made in many versions. In about 2003, Hernando Barragan from Colombia built a board and software called Wiring, as part of his studies in Italy. Massimo Banzi and his colleagues used this work to build the Arduino in 2005. It was a cheap board that students and artists could use without an engineering degree.
- e.g. Many students in India learn their first program on an Arduino board or on a similar chip.
- e.g. The 8051 is still taught in many Indian college courses, though newer chips have mostly replaced it in new designs.
- **Texas Instruments engineers Gary Boone and Michael Cochran:** In the early 1970s they designed a single-chip calculator that led to the TMS1000. A United States patent for a programmed calculator of this kind was granted in 1978 to Boone and Cochran. Other firms were working along similar lines at the same time.
- **Hernando Barragan and the Wiring project:** Barragan's Wiring gave artists and students a simple board and simple writing tools for it. Many people say the Arduino was built on that foundation, and credit for it has been argued over. Some writers say his part is missed in the usual tale.
### India designs its own chips, and its older science helped begin the age of the semiconductor · *defined*
**Definition:** Indian scientists and engineers have taken part in chips for over a century, from early semiconductor crystals to open processor designs of today.

In the 1890s Jagadish Chandra Bose used a grey crystal called galena to detect radio waves. In 1904 he was granted a United States patent for a device of this kind. The crystal was a semiconductor. This is a material that conducts only a little, and changes with conditions. Today, a team at the Indian Institute of Technology Madras, led by Professor V. Kamakoti, designs processors called Shakti. It publishes its designs openly, on the open instruction set RISC-V. Many Indian engineers in Bengaluru, Hyderabad and other cities work on chips for companies around the world.
- e.g. A Shakti design is available for anyone to study, so students can read how a processor is built.
- e.g. Bose's work with crystals was one of the earliest uses of a semiconductor in a radio detector.

## Mostly agreed
- A speedometer can work out speed from the time between two pulses, and a bigger wheel gives a bigger speed for the same number of turns. *How we know:* A cycle wheel 1.6 metres round moves 1.6 metres on each turn. Suppose the chip measures 0.4 seconds between two passes of the magnet. Then the cycle moved 1.6 metres in 0.4 seconds. That is 4 metres every second, or 14.4 kilometres an hour. The chip has to be told the wheel size, which is why a cycle computer asks for it when you set it up.
- Many devices spend nearly all their time asleep and wake only when something changes. *How we know:* A TV remote's chip does nothing until you press a key, so its cells can last a long time. A smoke alarm's chip checks its sensor only now and then, and rests between checks. Designers choose the gap between checks. A short gap catches a change sooner but uses more power.
- A chip that is busy waiting can miss an event, so programs check often or use a special wake-up signal. *How we know:* A program that says 'wait 5 seconds' and then checks a button will miss a press that lasts less than 5 seconds. One fix is to wait 1 second and check, five times over. Real chips also have a way for a pin to interrupt whatever the chip is doing, which is why a button press is not lost.

## How we found out
**Federico Faggin, Ted Hoff, Stan Mazor, Masatoshi Shima, Gary Boone, Michael Cochran, Hernando Barragan, Massimo Banzi, 1971 to 2005.** In the 1960s a computer was a room-sized machine that could cost more than a house. Most people thought it would be a waste to put one inside a toaster or a calculator. Then a processor on one chip arrived in 1971, and a complete computer on one chip, the TMS1000, in 1974. The sums changed. Prices fell fast, and chips went into washing machines, cars and toys. The tools stayed hard for a long time, since using a chip meant learning a professional toolset. Then Hernando Barragan's Wiring, and the Arduino built from it, gave artists, children and students an easy way in.  
*What people believed before:* People held that a computer must be a big, costly machine used by experts, so a computer in a toaster looked silly. This was believable because every computer they had seen was big and cost a great deal. Then a chip cost less than the parts it replaced. One computer on a chip could do the job of many switches and dials.

## Challenging perspectives
- **Putting a chip in everything makes life better.** (Many makers of smart appliances, and many users who like them; *debated*)  
  For: A chip lets a lift stop safely when overloaded. It lets a washing machine use less water, a traffic light follow the traffic and a rice cooker keep the rice from burning. Many of these jobs are done more carefully than most people would do them by hand.  
  Against: A chip also makes things harder to repair, because a spoilt board can mean the whole machine is thrown away. A device can stop working when its maker stops supporting it. Some devices collect information about people that the owner does not know about.
- **The writing of a device's program should be open, so that owners and repairers can read and change it.** (Supporters of open-source hardware, such as the Arduino project, and many repair campaigners; *debated*)  
  For: Open programs can be checked by many people, who may find mistakes and fix them. A repairer can keep a machine going when the maker has stopped. Students learn from reading them.  
  Against: Some makers say that a changed program in a car, a lift or a medical device could be unsafe, and that the maker would be blamed. Others say that open designs can be copied by firms that spent nothing on the research.
- **A machine that follows a rule treats everyone the same, so it is fairer than a person.** (Some engineers who design public systems; *debated*)  
  For: A timer does not play favourites. A rule that applies to all people can be checked and argued over in the open.  
  Against: The people who wrote the rule had their own blind spots. A sensor buried in the road to find waiting cars can fail to notice a cycle. A cyclist may then wait for ever at an empty junction. A rule that treats everyone the same can still treat some people worse.

## Roots
We have seen how a tiny chip senses, follows a list and acts. Now we ask what that tells us about ourselves and the world.

**Deep truth.** In the Literal Machine Test, the Runner did exactly what each line said and did not need to know why. The crossing light still worked, because the writer had pictured the walkers in advance. The care was in the list, and the list was written before the machine ran. So when something seems to decide for itself, we can ask who decided earlier, and when.  
*Habit it breaks:* We say a machine 'decides', as if the choice happened inside it at the moment it acts. That label hides the fact that the choosing was done earlier, by the person who wrote the list, and that the chip only carries it out.  
*Evidence:* In the test, the first list failed when the writer had not pictured a press during a wait. The second list worked only because the writer had thought of that press and written a line for it.

- *who am i:* You also run loops of sensing and acting that were written before you. Pulling your hand from a hot pan happens before you decide to. Yet you can learn, doubt and rewrite many of your own rules. You are partly an old list, and partly its writer.
- *what is life:* A bacterium senses sugar and swims towards the sugar. A chip senses dark and lights a lamp. Both run a loop of sensing and acting. What differs is who shaped the loop, and whether it can change. Whether a chip's loop is a very small case of thinking is still open.
- *what is this world:* Silicon is sand, and sand is rock that was once part of a mountain. People shaped it into a pattern that senses and acts. The same stuff makes a stone and a chip, and the difference is the pattern. A chip's whole world is the numbers from its sensors, just as every creature's world is built from its own senses.

A chip is a place where an old human decision meets a new situation. A lift refuses to move when overloaded because someone imagined an overloaded lift years ago. A washing machine stops with an error code because someone imagined a blocked tube. That is a fact about how machines are made, and it points further. Every being that senses and acts is running a list that someone or something shaped before the moment arrives. For living beings, the shaping was done by ancestors and by their own lives. Some traditions teach that consciousness is the ground that every list and every writer arises from, so the list and its writer are never truly two. Many scientists do not take that last step, and their view is given below.

- **Chandogya Upanishad, chapter 6:** A teacher tells his son that by knowing one lump of clay, we know everything made of clay. The pots and plates have different names and shapes, but the clay is one. (A washing machine chip, a toy chip and a lift chip do different jobs, yet each is silicon shaped into a pattern. The text is about how a world of many things can come from one stuff, not about chips. The chip is a plain example of the same shape.)
- **Bhagavad Gita, chapter 3:** No being, not even for a moment, is without action, because the forces of nature set every being acting. (Every being senses and acts all the time. A chip does this by a list that a person wrote, and a living being does it by a body shaped over a very long time. The teaching asks us to see action as part of what it is to exist.)
- **Zhuangzi, chapter 3, the story of Cook Ding:** A cook cuts up an ox so smoothly that his knife never grows dull. He follows the natural gaps in the meat, and where he meets a hard place, he slows down and looks carefully. (Cook Ding's skill is like a list that has become part of him, but he can stop and look when something is new. A chip cannot do this. It shows the difference between following a list and being able to doubt it.)
- Science (settled): Sensing, comparing and correcting, called feedback, runs machines such as thermostats and living bodies such as ours in the same way. Norbert Wiener studied it as one idea in 1948.
- Science (open): Whether following a list can ever amount to understanding, or whether a chip could have any inner experience, is unsettled.
- Other view, The Charvaka thinkers of ancient India, and physicalists today: A chip and a bacterium are both matter obeying cause and effect, and so is a brain. Comparing their loops is useful, but it proves nothing about a shared ground beneath matter. Awareness is what some arrangements of matter do. Whether a chip is arranged that way is a question for brain science.
- Practice, Be the list for one minute (3 min): Stand up together. Walk to the door as if you are a chip. Before each step, say it aloud. For example, say: lift the left foot, move it forward, put it down. After the walk, ask: how many things did your body do that nobody wrote on the list?
- Ask: The Runner did every line without knowing why. Do you ever do things without knowing why, and who wrote that list for you?
- Ask: A chip's world is only the numbers its sensors give it. What is your world made of, and who or what chose your senses?
- Ask: Cook Ding slowed down where something was new. What is it in you that lets you stop and look again?

## Deep and big questions
- *deep:* When a washing machine adds more water, who made that decision: the machine, or the person who wrote its list? (hint: Ask when the decision was made and when it was carried out, and whether they are the same moment.)
- *big:* A bacterium swims towards sugar. A chip switches on a lamp when it gets dark. Are these two the same kind of thing, or is there a difference that matters? (hint: Compare who shaped each one's rule, and whether the rule can change while it is working.)
- *deep:* A chip knows only what its sensors tell it. Does a number from a light sensor count as seeing? (hint: Think about a bee that sees ultraviolet and a person who does not. What would each say that a light sensor sees?)
- *big:* If you buy a machine, who should decide what it is allowed to do: the maker, you, or the government? (hint: Think of a lift that refuses to move when it is overloaded, and of a toy that stops when its maker's server is switched off.)
- *deep:* Can a list of instructions ever cover every case that could happen? (hint: Remember the button that was pressed during the five-second wait. What would you have to know in advance to cover everything?)
- *big:* A chip can cost less than a cup of tea, yet it is made from metals dug out of the Earth. Who pays the real cost of a thing that is thrown away after a year? (hint: Follow a broken toy from your home to the place where it ends up, and name every person on the way.)
- *deep:* A program stays in a chip when the power is off. Is the program in the metal and silicon, or in the pattern? Where does it go if the chip is melted? (hint: Think of a song written on paper. Is it in the paper, in the ink, or in the pattern of the notes?)
- *big:* If every cycle, lift, toy and kettle had a tiny computer, and none of them could be mended, would that be a good world? (hint: Name one job that a chip does better than a person, and one thing that gets lost when it replaces a person.)

## Story: The Machine That Believed the Tube
*A made-up story set in Chennai. The people and the building are imagined. What is real: how many washing machines sense their water level from air pressure in a thin tube, that a chip acts on whatever its sensors report, and that Ritchie Street in Chennai is a large electronics market where many shops also repair devices.*

On the third floor of a building in Chennai, Saroja aunty's washing machine had stopped halfway through a wash. The drum was full of grey soapy water. The little screen showed a code, E3, and the machine would not move.

Pavithra, who was in Class 5 and lived next door, pressed every button. Nothing happened. Her friend Imran leaned over her shoulder. 'It has gone mad,' he said. 'It has a computer in it, and the computer has gone mad.'

'Machines do not go mad,' said a voice from the stairs. It was Rukmini akka, who ran a repair stall on Ritchie Street and was visiting her sister in the building. She carried a small canvas bag. She looked at the code. 'Tell me what you think E3 means.'

Imran said it meant the machine had broken. Pavithra said she thought the machine was telling them something, since someone had chosen to put a code there. 'Good,' said Rukmini. 'Somebody did. Years ago, someone sat down and wrote a list. One line in that list says, if the drum has been draining for ten minutes and the water level has not gone down, show E3 and stop. The machine is not confused. It is following that line exactly.'

'So the drum is not draining?' asked Imran.

'The drum is not draining, or the machine believes it is not. Those are different things, and it is our job to find out which.' Rukmini switched off the machine at the wall, took the plug out and waited. 'Never do this yourself,' she told the children. Only then did she lift a small panel at the side. Inside was a thin clear tube, running from the bottom of the drum up to a little round box on the green board.

'This is how it knows how much water there is,' she said. 'As the drum fills, water climbs the tube and squeezes the air trapped at the top. The little box feels how hard the air is squeezed, and tells the chip a number. The chip never sees the water. It sees only that number.' She held the tube to the light. Near the bottom was a grey knot of lint, as thick as a pencil.

'Lint,' said Pavithra. 'The air has no way to feel the water.'

'So the sensor tells the chip the water is high when it is really draining, or low when it is really full, depending on where the lint sits. In this case it says the level is not falling. The chip believes it, because it has nothing else to believe. It has no window to look through.' Rukmini took a thin wire from her bag and cleared the lint. She turned the machine on. The pump hummed, and the grey water drained out, gurgling.

Saroja aunty came out, drying her hands. She had already asked the shop. 'They said the board is spoilt,' she told Rukmini. 'A new board would cost almost half the price of the machine, and they said I should buy a new machine. They said the new ones use less water.'

'Some do,' said Rukmini. 'A newer machine may save water, and that matters when the tanks run low in summer. But an old one that works is also worth something. Making a new machine takes metal, water and electricity too, and the old board would be thrown away for a lint ball. Which is better for the city depends on how many years each will run. I am not sure there is one answer.'

'My cousin says the machine thinks,' said Imran. 'Does it?'

Rukmini smiled and sat on the step. 'I do not know, and I am not sure anyone does. People who study such things disagree. Here is what I do know. The chip's whole world is a handful of numbers from its sensors. It has the door, the water, the speed of the drum. If those numbers are right, it can look very wise. If one is wrong, it acts with perfect confidence on a wrong picture. And it cannot ask anyone.'

'That is like us,' said Pavithra slowly. 'Our eyes and ears are sensors too. Everything we know comes through them.'

'Not quite like us,' said Rukmini. 'You can doubt. You can feel that something is off, and go and look. The person who wrote that E3 line did the doubting for the chip, years ago, in advance. They could not guess every fault, but they guessed this one, and so the machine told us where to look. That is where all its care lives. It lives in the list, and the list was written by somebody who loved a washing machine enough to imagine it going wrong.'

Pavithra looked at the clean tube in the rattling machine. She thought of the bees she had once read about, who see colours that people do not. Each creature's sensors, she thought, build the only world that creature has. 'So which picture is the real one?' she asked. 'The chip's, or ours, or the bee's?'

Rukmini picked up her bag and laughed. 'Now that,' she said, 'is a question without a code for it.'

**For the parent:** A chip knows the world only through the numbers its sensors give it, and it follows a list that someone wrote before it ever met the situation. Whatever care it shows was put into the list in advance by the person who wrote it, and a blocked tube can still make it wrong.

- Ask: Rukmini said the chip's whole world is a handful of numbers from its sensors. What is your own world made from, and who or what decided which parts you can sense?
- Ask: A new machine saves water, and an old machine saves metal and effort. How would you weigh the two?

## Games
### g1 · Pair Hunt: a card game of jobs and sensors (25 min)
- **rules:** Shuffle the 24 cards. Deal 5 cards to each player, and put the rest in a pile face down. With 2 players, 14 cards are left in the pile. With 3 players, 9 are left. With 4 players, 4 are left.; On your turn, pick a card in your hand and ask one player for its match. Ask whether they have a sensor for this job, or a job for this sensor. Show the front of your card so all can read it. If you already hold a job card and a sensor card that you think fit, you may lay them down without asking.; The player you ask looks through their cards and hands over the one card they think fits, or says 'Go and look'. If they say 'Go and look', you draw one card from the pile and your turn ends. If the pile is empty, you draw nothing and your turn ends.; When you hold a job card and a sensor card that you think fit, say in one sentence why. Then turn both over. If the backs show the same pair letter, lay the pair down, score 1 point and take another turn. Score 1 more point if your reason agrees with the job's back. If the letters differ, hand the card back to the player who gave it, and your turn ends. That player may not hand over the same card again for the same ask.; If another player thinks a different sensor could also do the job, they may argue for it. If the table agrees it is fair, that player scores 1 point. The pair still stands, since the backs show the writer's pairing. For some jobs more than one sensor could really work, such as a door switch or a magnet and a switch. Arguing is how you find that out.; If your hand is empty at your turn, draw 2 cards from the pile. If the pile is empty and you have no cards, you pass.; The game ends when all 12 pairs are on the table. The player with the most points wins. If two players tie, they share the win.
- **Printable cards: 24 job and sensor cards (front and back):** JOB: Know when a washing machine drum has filled to the right level. (back: Pair A. Rising water squeezes the air in the tube, and the sensor feels the squeeze.); JOB: Know that a washing machine door is shut. (back: Pair B. The door presses the switch as it closes, so the circuit joins.); JOB: Count how many times a cycle wheel has turned. (back: Pair C. Each pass of the magnet gives one pulse, and each pulse is one turn.); JOB: Know that a car is waiting at a red light. (back: Pair D. A car is a large piece of metal, and it changes how the loop behaves.); JOB: Know that someone wants to cross the road. (back: Pair E. A press joins a switch, and the chip sees the signal.); JOB: Stop a lift door from closing on a hand. (back: Pair F. A hand in the doorway breaks the beam, and the chip sees the break.); JOB: Know that a lift is carrying too much weight. (back: Pair G. A load cell changes its signal in proportion to the weight on it.); JOB: Switch a street lamp on when it gets dark. (back: Pair H. Its electrical behaviour changes with the amount of light.); JOB: Know that a fridge has become warmer than it should be. (back: Pair I. Its signal changes with heat, so the chip can compare it with a limit.); JOB: Start a toy when someone claps. (back: Pair J. Sound makes a signal, and a loud clap makes a big one.); JOB: Know that a toy has been tipped over. (back: Pair K. Its signal changes when its angle changes.); JOB: Open a tap when a hand is held near it. (back: Pair L. A hand reflects invisible light back to the sensor, and nothing does when the hand is gone.); SENSOR: Air pressure sensor on a thin tube from the drum (back: Pair A, the sensor half.); SENSOR: A small push switch that the door presses (back: Pair B, the sensor half.); SENSOR: A magnet on a spoke that passes a switch on the fork (back: Pair C, the sensor half.); SENSOR: A loop of wire buried in the road that notices metal above it (back: Pair D, the sensor half.); SENSOR: A push button on a post (back: Pair E, the sensor half.); SENSOR: An invisible light beam across the doorway (back: Pair F, the sensor half.); SENSOR: A load cell under the floor (back: Pair G, the sensor half.); SENSOR: A light-sensitive part on top of the lamp (back: Pair H, the sensor half.); SENSOR: A heat sensor inside the fridge (back: Pair I, the sensor half.); SENSOR: A tiny microphone (back: Pair J, the sensor half.); SENSOR: A tilt sensor (back: Pair K, the sensor half.); SENSOR: An infra-red sensor that looks for light bounced back from the hand (back: Pair L, the sensor half.)
- **Printable score sheet: Score sheet, to copy by hand: one row for each player, with a column for pairs and a column for reasons:** Player name; Pairs laid down (1 point each); Good reasons (1 point each); Fair arguments (1 point each); Total
- **g1s1 (5 min)**  
  *Parent does:* Cut out the 24 cards from the printed sheet. Check that each has a front and a back. Read the rules together. Shuffle and deal five cards each.  
  *Parent says:* Each card is either a job or a sensor. A job needs a sensor that can do it. Your goal is to collect pairs.  
  *Child mode:* Cut out the cards. Shuffle them. Deal five cards to each player.
  - Note: If you cannot print, write each card by hand on an index card. Cutting is for the grown-up if the child is under 8. Keep small cut pieces away from children under 5.
- **g1s2 (15 min)**  
  *Parent does:* Play the game. Take turns asking for cards. When someone lays down a pair, they say why it fits. Anyone may argue that a different sensor could also work.  
  *Parent says:* Why does this sensor fit this job? Could another sensor do the same job, and how well?  
  *Child mode:* Take turns asking for cards. Say why each pair fits. Argue if another sensor could work too.
  - Ask: Why does this sensor fit the job? (good: The sensor changes its signal when the thing in the job changes.; It senses exactly the thing the job needs to know.)
  - Note: Do not hurry the reasons. A child who says 'the lamp's chip can only see the amount of light' has the main idea. Two cards may have a second sensor that could work, so welcome the arguing.
- **g1s3 (5 min)**  
  *Parent does:* When all 12 pairs are down, add up the points. Then look at the pairs where someone argued for another sensor. Talk about which job was hardest to give a sensor for.  
  *Parent says:* Which job was hardest to find a sensor for? Is there a job in your day that has no sensor yet?  
  *Child mode:* Add up the points. Talk about the hardest job. Think of a job with no sensor.
  - Note: Good talk: what sensor would a farmer need to know that a field is dry? That leads to ideas for a challenge in a later lesson.

## Experiments
### e1 · The Literal Machine Test: can a list of instructions run a crossing light for someone who only follows it? (40 min)
- **question:** Can a short list of instructions run a crossing light safely when the person following it does exactly what each line says and nothing more?
- **predict:** Before the first run, guess where your list will fail, and say why you think so. Then, before each test, guess whether the list will work.
- **fair test:** The same writer, the same Runner and the same button card are used every time. Only one thing changes between tests, which is the moment at which the button is pressed. Try each of the three cases twice, because one try can be a fluke.
- **record:** Fill in the table for every test. Then write one line that says what bug your list had and how you fixed it. Draw your second list as boxes with arrows. This test can show where a list fails with a Runner who does nothing but obey. It cannot tell you whether a chip does anything more than obey. What would you test next?
- **results table:** Test | When the button is pressed | My guess: works or fails | What the Runner did | Did it match what I meant?
- **s1 (5 min)**  
  *Parent does:* Lay the coloured squares in a row. Write four allowed instructions on a card where both of you can see it. The first is SHOW a colour. The second is WAIT a number of slow claps. The third is IF the button card is up THEN GO TO a line number. The fourth is GO TO a line number. Decide who is the writer and who is the Runner.  
  *Parent says:* Our Runner is a chip. It reads one line, does it, and reads the next. It does not guess what you meant. Only these four instructions are allowed.  
  *Child mode:* Put the colours in a row. Write the four allowed instructions on a card. One of you is the writer. One of you is the Runner.
  - Ask: Why must the Runner follow only the written lines? (good: Because a chip does exactly what the list says and nothing else.; So that we can see what the list really tells a chip to do.)
  - Note: The Runner is the grown-up if the child is writing. If a child is alone, cover the list with a hand, read one line at a time and do only that line.
- **s2 (10 min)**  
  *Parent does:* The writer writes the first list for a crossing light. Cars see green until a walker presses the button. Then the light goes to yellow, then red for a few slow claps, then back to green. The writer numbers each line. The writer says aloud where it might fail, and writes down that guess.  
  *Parent says:* Write the list for a light that starts green and goes red when someone presses the button. Where do you think it might go wrong, and why?  
  *Child mode:* Write numbered lines for a crossing light. It starts green. When the button is pressed, it goes yellow, then red, then green again. Say where it might fail.
  - Ask: Where do you think your list might fail? (good: When the button is pressed at a moment the list is not looking.; When two things happen close together.)
  - Note: Do not help the writer. A first list with a gap is the point of the test. A typical first list is: 1 SHOW green. 2 WAIT 5. 3 IF button up THEN GO TO 5. 4 GO TO 1. 5 SHOW yellow. 6 WAIT 2. 7 SHOW red. 8 WAIT 5. 9 GO TO 1.
- **s3 (12 min)**  
  *Parent does:* Run the list three ways, twice each. Case A, the button is never pressed. Case B, the button is pressed once while the light is green. Hold it up until the Runner has read the IF line. In case C, press the button in the middle of a WAIT. Hold it up for only about two claps, and put it down before the WAIT ends. Stop case A after two rounds of the list. The Runner follows the list line by line, doing nothing else. For each test, the writer first guesses, then fills in the table.  
  *Parent says:* Do exactly what each line says and no more. If a line says WAIT 5, count five slow claps and do nothing else, even if the button goes up. Do not look at the button unless a line tells you to.  
  *Child mode:* The Runner reads one line at a time. The writer holds the button card. Put it up in case B and case C. Fill in the table after each test.
  - Ask: What did the Runner do when the button went up in the middle of a wait? (good: Nothing, because no line told the Runner to look.; The press was missed.)
  - Note: Expected pattern, not a promise: cases A and B often work, since in B the button is still up when the Runner looks. Case C often fails, because a press in the middle of a WAIT is not seen. Some lists loop for ever or get stuck. If that happens, write what the Runner did and carry on. If case C worked, the writer made a short wait or checked often, which is a good answer.
- **s4 (8 min)**  
  *Parent does:* Look at the line where the list failed. Write a second list that fixes it. One fix is to replace WAIT 5 by five lines of WAIT 1, each followed by IF the button card is up. Run case C again, twice. Add a row to the table for each run.  
  *Parent says:* A chip cannot look at the button while it is waiting. So how can we make the list look more often?  
  *Child mode:* Find the line that failed. Write a new list that checks the button more often. Run case C again, twice.
  - Ask: What did your new list do differently? (good: It checked the button more often.; It split one long wait into short waits with a check after each.)
  - Note: Real chips have another fix, called an interrupt, in which a signal on a pin makes the chip stop what it is doing and look. The list in this test cannot do that, so the splitting fix is the one to use. It works because a press of two claps is longer than one WAIT 1. On the Arduino pages of the Streams, a real board runs a crossing light like this one, so you can try it there later.
- **s5 (5 min)**  
  *Parent does:* Swap places, so that the Runner becomes the writer. The new writer says one thing that the first list did not think of. For example, what if the button is pressed twice, or if it is pressed while the light is red?  
  *Parent says:* Which cases did the first list not think of? Who is responsible for thinking of them, the Runner or the writer?  
  *Child mode:* Swap places. Name one case the first list did not think of. Write one line that would cover it.
  - Ask: Who was responsible for thinking of the missing case? (good: The writer, because the Runner only follows the list.; The person who wrote the list, long before it was run.)
  - Note: This step gives the idea behind the whole lesson. The care of a machine is put in when its list is written.
  - Think: Could any list cover every case that could ever happen?

## Activities
### a1 · Flowchart of a washing machine: draw what it senses, decides and does (25 min)
- **record:** Keep your flowchart. Mark each sensor in one colour and each output in another. Write the three 'what if' cases and what your chart does for each.
- **a1s1 (5 min)**  
  *Parent does:* Stand in front of a washing machine, or any appliance with a door or a panel. Do not open any panel and do not unplug anything. On paper, write two lists. List one has what it could sense, such as the door, the water level and how fast the drum turns. List two has what it can do. It can let water in, turn the drum, pump water out, lock the door and beep.  
  *Parent says:* What does the machine need to know before it can start? What can it do once it knows?  
  *Child mode:* Look at the machine from outside. Do not open it. Write what it could sense. Write what it can do.
  - Ask: How might it know that the door is shut? (good: A small switch that the door presses.; A magnet in the door and a switch in the frame.)
  - Note: Look only. If there is no machine, use a rice cooker or imagine a washing machine. The aim is to find the inputs and outputs, so any guess about a sensor is welcome.
- **a1s2 (12 min)**  
  *Parent does:* Draw the flowchart on a sheet. Start with an oval marked START. Draw a diamond for 'Is the door shut?'. If no, draw a box 'Show: close the door' that arrows back to the diamond. If yes, draw boxes in order. Fill until the level sensor says enough. Turn the drum one way for a short time, then the other way. Repeat these turns for the wash time. Pump the water out until the level sensor says empty. Repeat fill, turn and drain once or twice to rinse. Spin fast. Unlock the door. Beep. END.  
  *Parent says:* Each diamond is a question that the chip asks again and again. Each box is something the chip does. Where does your chart have a loop?  
  *Child mode:* Draw an oval for START. Draw an oval for START. Draw a diamond that asks if the door is shut. Add boxes for fill, wash, drain, rinse, spin, unlock and beep. Join them with arrows.
  - Ask: Where in your chart does the program go round a loop? (good: In the wash, where the drum turns one way then the other.; Anywhere a diamond sends it back to an earlier box.)
  - Note: Let the child draw it their own way. A real machine differs in its steps, and that is fine. A diamond needs two arrows out, one for yes and one for no.
- **a1s3 (8 min)**  
  *Parent does:* In a different colour, add three 'what if' branches. First, the door is opened during the fast spin. Second, the water level does not rise in five minutes after the water valve has opened. Third, the clothes pile to one side and the drum shakes. For each one, draw a diamond with a question and a box for what the machine should do.  
  *Parent says:* What should the machine do if the door opens in a fast spin? What would you want it to do if no water comes?  
  *Child mode:* Add three 'what if' cases in a new colour. Door opened in the spin. No water comes. Clothes pile on one side. For each, draw a diamond and what the machine should do.
  - Ask: What should the machine do if no water arrives? (good: Stop and show a code, so that a person can check the tap.; Close the valve and wait, then stop with a message.)
  - Note: There is no single right answer. Real machines stop the spin, show an error or try to spread the load. Ask: who might not have thought of this case? That leads to the lesson's big question.
  - Think: Which of your three cases would a program writer find hardest to think of in advance?
### a2 · Be the cycle computer: speed from wheel size and counts, on paper (25 min)
- **record:** Write the distance of one turn in centimetres, the number of turns counted, the time in seconds, and the speed you worked out. Do it again with a bigger wheel and compare.
- **a2s1 (7 min)**  
  *Parent does:* Take a straight-sided tin or jar about 10 centimetres across. Stick a small piece of masking tape on its flat end, at the edge, as the dot. Wrap string once around the tin, round the part that touches the floor. Mark the string where it meets itself. Then straighten the string against a ruler. This is the distance the wheel moves in one turn. Write it down. It should be about 31 centimetres.  
  *Parent says:* A wheel moves forward by one rim-length each time it turns once. How can we measure that length with string?  
  *Child mode:* Take a tin or jar. Stick a tape dot at its edge. Wrap string once round it. Measure the string. Write the length.
  - Ask: How far does your wheel move in one turn? (good: About 31 centimetres for a wheel about 10 centimetres across.; The same as the string that fits once round the rim.)
  - Note: The distance round a circle is a little more than three times the distance across. A tin 10 centimetres across is about 31 centimetres round, and a bigger tin gives a bigger number. Any answer close to that is fine.
- **a2s2 (10 min)**  
  *Parent does:* Tape a line 2 metres long on the floor. Roll the tin on its side along it at a slow walking pace. Start with the dot touching the floor at one end. One person is the sensor. They tally one mark each time the dot touches the floor again. The start does not count. If the dot is half way round at the end, count a half. Another person times the roll with a clock. Work out the speed. Multiply the number of turns by the distance of one turn, then divide by the seconds.  
  *Parent says:* Count how many times the dot touches the floor. Multiply that by the length of one turn. Then divide by the time. What speed in centimetres per second do you get?  
  *Child mode:* Roll the tin along the line. Tally each time the dot touches the floor again. Time the roll. Work out turns times length, then divide by seconds.
  - Ask: Do the turns times the length of one turn come close to the length of the tape line? (good: Yes, the turns times the length of one turn should come close to 200 centimetres.; It is close, with a small gap from the start and end of the roll.)
  - Note: Expected pattern: about 6 turns for 200 centimetres with a 31 centimetre wheel. The speed depends on how fast you roll, so there is no right number. If the tally and the line disagree a lot, the tin may have wobbled off the line, so roll more slowly.
- **a2s3 (8 min)**  
  *Parent does:* Use the bigger tin, about 15 centimetres across, and measure its distance round with string. Then roll it along the same line. First guess the number of turns, and say why. Then count. Next, ask the sensor person to time just one turn. Work out speed again, as the distance of one turn divided by the time of that one turn. A real chip works out the speed this way, from the time between two pulses.  
  *Parent says:* Will the bigger wheel make more turns or fewer over the same line? Why do you think so? Then check.  
  *Child mode:* Measure the bigger tin with string. Guess how many turns it needs for the line. Count them. Then time one turn and work out the speed.
  - Ask: Why does a cycle computer need to be told the size of the wheel? (good: Because the chip only counts turns, and the wheel size says how far each turn goes.; A bigger wheel goes further in one turn, so the same count means a higher speed.)
  - Note: Expected pattern: the bigger tin makes fewer turns over the same line. A 15 centimetre tin is about 47 centimetres round, so expect about 4 turns. The speed from one turn is rough, since one timing can be off by a fraction of a second. Time three single turns and use the middle one. Taking the middle of several readings is a common way to ignore one wild reading.
  - Think: If the cycle's tyre got worn and its wheel got a little smaller, what would the speed on the speedometer do?
### a3 · Four chairs: who decides what a machine may do? (20 min)
- **record:** Write one rule you would make for each scene. Then write one thing the four people could not agree on.
- **a3s1 (5 min)**  
  *Parent does:* Write four role cards. The Maker is a firm that made a machine with a chip. The Owner is a family who bought the machine. The Repairer is a person with a stall who mends such machines. The Neighbour is a person who lives beside the place where old electronics are broken up. Put one card on each chair.  
  *Parent says:* A machine has a chip and a list that someone wrote. Four people care what it may do. Who are they, and what does each one want?  
  *Child mode:* Write four role cards: Maker, Owner, Repairer and Neighbour. Put one card on each chair.
  - Note: The Neighbour gives a voice to those who are often not heard in these choices. In India, many people earn a living by taking apart old electronics, often with little protection, and they live with the smoke and the waste. Let the child decide how the Neighbour feels.
- **a3s2 (12 min)**  
  *Parent does:* Play two scenes of 6 minutes each. In each scene, sit on each chair for about a minute and say what that person wants. Scene one is a talking toy that stops working when its maker switches off the computer it needs. Scene two is a washing machine whose board has failed. The maker says a new machine is the only choice. A repairer says she could mend it.  
  *Parent says:* Sit on a chair and read its card. Say what this person wants and why. Then move to the next chair.  
  *Child mode:* Sit on a chair. Read its card. Say what that person wants and why. Then move to the next chair. Do two scenes.
  - Ask: Which person's view was the hardest to speak for? (good: The one I disagreed with, since I had to find a reason for it.; The Neighbour, since they are not usually asked.)
  - Note: Leave the choice to the child. If the child names a view with no reason, ask: what is the best reason a person could give for it? Each view has a strong version.
- **a3s3 (3 min)**  
  *Parent does:* Write one rule that you would make for each scene. Then write one thing the four people could not agree on.  
  *Parent says:* Which rule would you write? What could the four not agree on?  
  *Child mode:* Write one rule for each scene. Write one thing the four could not agree on.
  - Ask: What could the four people not agree on? (good: How long a maker must keep a machine mendable.; Who should pay for the harm of throwing the machine away.)
  - Note: Some questions have no single right answer. That is one of the lesson's open questions.
  - Think: Whose voice is missing from all four chairs?

## Projects
### p1 · The tiny computer hunt: find, sort and follow machines with a chip (65 min, 3 days)
- **record:** Make a table with the name of each thing, the clues, what it senses, one rule it follows and what it does. Write which ones you could not work out.
- **schedule:** day 1: Find and draw 8 things that may have a chip inside, and note the clues. (20 min); day 2: Choose 3 and fill in what each senses, decides and does. (20 min); day 3: Ask about the oldest one, and draw its life story. (25 min)
- **p1s1 (20 min)**  
  *Parent does:* Walk round your home with a notebook. Find 8 things that may have a tiny computer inside. Clues are buttons, a display, a beep, a timer, memory of a setting, or a remote. Draw each one and write its clues. Do not open anything. Never open a case or poke at a socket.  
  *Parent says:* Which things in the house remember something, count time, or beep? Those may hold a chip.  
  *Child mode:* Find 8 things that may have a chip. Draw each one. Write its clues. Do not open anything.
  - Ask: Which thing surprised you most when you found it? (good: A thing that has no screen but still remembers a setting.; An old toy that talks.)
  - Note: You cannot be sure from outside whether a thing has a chip, so write 'probably'. A plain torch or a steel spoon does not. If the child finds few, include a phone, a TV remote, a lift button or the one at a crossing.
- **p1s2 (20 min)**  
  *Parent does:* Choose 3 of your 8. For each one, write what it senses, one rule it follows, and what it does. For example, a rice cooker senses the heat of the pot. Its rule is 'if the heat is high enough, switch to keep warm'. Then it switches the heater down.  
  *Parent says:* What does this thing sense? What is one rule it follows? What does it do about it?  
  *Child mode:* Pick 3 things. Fill in what each senses, one rule it follows, and what it does.
  - Ask: What is one rule your thing follows? (good: If something is above a number, then do something.; If a button is pressed, then do something.)
  - Note: A rule need not be exact. 'If someone presses a key, send a signal' is a good rule. The child can guess where unsure, and mark it 'guess'.
- **p1s3 (25 min)**  
  *Parent does:* Pick the oldest machine in the list. Ask a grown-up or a neighbour, if you have one, how it was bought and whether it was ever mended. Ask what they think will happen to it when it stops. Draw its life story as a strip. Mark the place for each person who has a part in it.  
  *Parent says:* Where was this machine made? Who sold it? Who mended it? Where will it go when it dies?  
  *Child mode:* Pick the oldest machine. Ask someone about its life. Draw its story as a strip.
  - Ask: Who has a part in the life of this machine, from the shop to the end? (good: A maker, a seller, the family, maybe a repairer and a person who collects scrap.; More people than I first thought.)
  - Note: If the family has a story of a mended machine, tell it. It may bring up the open question of repair. Ask if a repair stall such as one on Ritchie Street in Chennai, or a scrap collector, comes into it.
  - Think: Who gets to decide when a machine is too old to mend?

## Challenges
### ch1 · Write the list for a lift in a four-floor building (40 min)
- **problem:** Write a list of rules for a lift in a four-floor building, with floors 0, 1, 2 and 3. It must remember every button pressed, never leave anyone waiting for ever, and travel as little as it can. There is more than one good answer.
- **your turn:** Write your own list of rules for the lift. What did you add to make it fair and safe? What would a tall building with twenty floors and many lifts need that your list does not have?
- **constraints:** The lift must remember every button pressed, even while it is moving.; It must not move if the door beam is blocked or the lift is overloaded.; It must work with this test: the lift starts on floor 1 and is asked to stop at 2, then 0, then 3.; Count the floors travelled for each way of choosing the next stop, and compare.
- **general:** First come, first served: go to stops in the order they were pressed. It is fair, but it can move the lift up and down for no good reason.; Nearest first: go to the closest stop. It saves floors, but a far call may be left waiting.; Sweep: keep going one way, stopping at every call on the way, then turn. It saves floors and nobody waits for ever.
- **creative:** A lift that waits on the floor where most calls begin at that time of day, learned from the pattern of calls.; A lift that holds its door longer if its beam sees a wheelchair or a person carrying many bags, and says the floor aloud.; A fire mode that goes to the ground floor, opens and stays there, ignoring all calls.
- **ch1s1 (8 min)**  
  *Parent does:* Mark floors 0 to 3 on a paper strip. Put the coin on floor 1. Write the rules the lift must always follow, using 'if'. For example, if the beam is blocked, hold the door. If the weight is too high, do not move. Write at least three such rules.  
  *Parent says:* Before the lift moves, what must it check? What should it remember?  
  *Child mode:* Make the strip. Put the coin on floor 1. Write three 'if' rules that the lift must always follow.
  - Note: Safety rules come first, and the lift chip would run them on every pass round its loop.
- **ch1s2 (12 min)**  
  *Parent does:* Try the usual ways. Way one is first come, first served: go to each stop in the order it was pressed. Way two is nearest first: go to the closest stop, and if two are as close, go up. Way three is sweep: keep going the way you are going, and stop at every call on the way, then turn round. Move the coin for each way and count the floors. The calls are 2, then 0, then 3, with the lift starting on floor 1.  
  *Parent says:* Move the coin for each way. Count each floor it passes. Which way travels the fewest floors?  
  *Child mode:* Try three ways with the calls 2, 0, 3. Count the floors the coin moves each time. Write the three totals.
  - Ask: Which way travelled the fewest floors? (good: Nearest first and sweep both travelled 5 floors. First come, first served travelled 6.; The two ways that did not go back and forth between floors.)
  - Note: First come, first served gives 1 + 2 + 3 = 6. Nearest first, going up on a tie, goes 1, 2, 3, then 0, so 1 + 1 + 3 = 5. Sweep goes up first, 1, 2, 3, then down to 0, so 1 + 1 + 3 = 5.
- **ch1s3 (10 min)**  
  *Parent does:* Now think of new ideas. Ask what the lift should do when nobody has called for a while. Ask how it could help someone using a wheelchair, or a person who cannot see the display. Ask what it should do in a fire. Write one new rule for each, and test it on the strip.  
  *Parent says:* What should an empty lift do? How can it help a person who cannot see its display?  
  *Child mode:* Think of new rules. What should an empty lift do? How can the lift help a person who cannot see? Write one new rule for each. Test it on the strip.
  - Ask: What should an empty lift do? (good: Wait on the floor where most calls come from.; Go to the ground floor, or sleep to save power.)
  - Note: Many lifts have a fire mode in which they go to the ground floor and ignore calls. Many have sounds or raised numbers for people who cannot see the display. There is no single best way.
- **ch1s4 (10 min)**  
  *Parent does:* Make your own lift rules, using ideas you have found. Pick a set of calls, such as 3, 0 and 1 with the lift on floor 2. Run your list on the strip and count floors. Then ask: could a person on some floor wait for ever with your rules?  
  *Parent says:* Run your own list. Count the floors. Does anyone wait for ever?  
  *Child mode:* Write your own list. Run it on the strip with calls 3, 0 and 1 from floor 2. Count the floors. Say who waits longest.
  - Ask: Could anyone wait for ever with your rules? (good: Yes, if the lift keeps going to nearer stops and never reaches theirs.; No, because my lift always finishes the stops it already has.)
  - Note: For calls 3, 0 and 1 from floor 2, first come, first served travels 1 + 3 + 1 = 5 floors. Nearest first and sweep travel 4. Nearest first can leave a far floor waiting if new nearer calls keep coming. A fair list needs a rule that lets no call wait for ever.

## Worksheets
### Inputs, outputs and lists (core) (core, 15 questions)
1. (mcq) A toy's chip has a button joined to one pin and a buzzer to another. Which pin is an input?  
   Options: The one joined to the buzzer / The one joined to the button / Both of them / Neither of them  
   **Answer:** The one joined to the button. *Why:* The button tells the chip something, so its pin is an input. The buzzer is something the chip drives, so its pin is an output.
2. (fill) The list of instructions that a chip follows is called a ____.  
   **Answer:** ['program']. *Why:* A program is a list of instructions in order. The chip follows it one step at a time.
3. (match) Match each part to what it does.  
   **Answer:** a push button → an input that says pressed; a buzzer → an output that makes a sound; a light sensor → an input that reads brightness; a motor → an output that moves something. *Why:* An input tells the chip something, and an output makes something happen. A light sensor is an input, and a motor is an output.
4. (mcq) Which job suits a microcontroller better than a phone's main computer?  
   Options: Editing a long video / Browsing many web pages / Running a rice cooker for ten years / Playing a new game  
   **Answer:** Running a rice cooker for ten years. *Why:* A microcontroller does one job reliably and cheaply for a long time. The other jobs need many programs and a lot of memory.
5. (truefalse) A microcontroller always has a screen and a keyboard.  
   **Answer:** False. *Why:* False. Most have neither. A chip in a lift or a toy has only pins that join it to sensors and parts.
6. (sort) Sort each thing as an input or an output.  
   **Answer:** a push button → Input; a lamp → Output; a heat sensor → Input; a water valve → Output; a microphone → Input; a motor → Output. *Why:* Inputs tell the chip about the world, and outputs are what the chip does about it.
7. (order) Put the four steps of a loop in order.  
   **Answer:** ['Read the sensors', "Ask the 'if' questions", 'Switch the outputs', 'Go back to the start']. *Why:* A loop senses, decides and acts, and then it goes round again.
8. (mcq) In a program, what is an 'if' for?  
   Options: To make the chip run faster / To store a number / To switch the power off / To choose between two paths by asking a yes-or-no question  
   **Answer:** To choose between two paths by asking a yes-or-no question. *Why:* An 'if' asks a question with a yes or no answer, and the program takes a different path for each. A chip that never asks a question could not react to the world.
9. (write) Write three lines of instructions for a lamp that is lit only while a button is held down.  
   **Answer:** A good answer has a loop and an 'if'. For example: 1. If the button is pressed, switch the lamp on. 2. If the button is not pressed, switch the lamp off. 3. Go back to line 1.. *Why:* The chip must keep checking the button, so the list needs a loop. It must also switch the lamp off again when the button is let go.
10. (draw) Draw a chip, a button and a buzzer. Show with arrows which way each signal travels.  
   **Answer:** An arrow from the button to the chip, and an arrow from the chip to the buzzer.. *Why:* The button is an input, so its signal goes into the chip. The buzzer is an output, so the chip sends a signal to it.
11. (mcq) A street lamp has a light sensor. What does its chip compare the reading with?  
   Options: A threshold number / The name of the street / The time on your watch / The colour of the lamp  
   **Answer:** A threshold number. *Why:* A threshold is the number at which the program changes what it does. Below the threshold the lamp comes on.
12. (truefalse) A traffic signal that runs on a fixed timer needs no sensors at all.  
   **Answer:** True. *Why:* True. A fixed timer only counts time. Sensors are added when the signal must react to cars or walkers.
13. (fill) In 2005 a cheap board called the ____ made chips easy for students and artists to use.  
   **Answer:** ['Arduino']. *Why:* The Arduino was made by Massimo Banzi and his team, building on earlier work such as Hernando Barragan's Wiring.
14. (perspective) A washing machine's board has failed. Should the family mend it or buy a new machine?  
   **Answer:** No single right answer. *Why:* A repairer would say mending keeps good metal and a working drum out of the bin. A shopkeeper would say the new machine may use less water. Both reasons are fair. A good choice weighs how long each would last.
15. (write) What would you want to find out before you throw away an old toy with a chip in it?  
   **Answer:** A good answer lists questions such as: can it be mended, can someone use it, where do old toys go, who handles them.. *Why:* This question has no single answer. It asks you to think of the repairer, the recycler and the next user.
### Readings, counts and what a chip can miss (stretch) (stretch, 15 questions)
1. (mcq) A magnet passes a switch on the fork 5 times in 2 seconds. How many turns a second is that?  
   Options: 10 / 2.5 / 5 / 0.4  
   **Answer:** 2.5. *Why:* 5 turns in 2 seconds is 5 divided by 2, which is 2.5 turns a second. If you chose 10, you multiplied instead of dividing.
2. (count) A wheel is 2 metres round. It turns 3 times every second. What is its speed in metres per second?  
   **Answer:** 6. *Why:* Each turn moves it 2 metres, and it turns 3 times in a second, so 3 x 2 = 6 metres each second.
3. (mcq) Which rule would help a chip find a drum that never drains?  
   Options: Turn the drum faster / Open the door / Fill the drum again / If draining stalls for 10 minutes, stop and show an error  
   **Answer:** If draining stalls for 10 minutes, stop and show an error. *Why:* A rule that checks for a reading that makes no sense lets the chip stop and tell a person. Turning faster or filling again would make it worse.
4. (truefalse) If a sensor says the water is low, there really is little water.  
   **Answer:** False. *Why:* False. A sensor can be dirty, blocked or broken, and the chip believes it anyway. That is why careful designers add checks.
5. (odd) Which one is the odd one out, and why? A push button, a tilt sensor, a lamp, a microphone.  
   **Answer:** The lamp, because it is an output. The other three are inputs.. *Why:* A lamp is lit by the chip. The others tell the chip about the world.
6. (mcq) A chip checks a button every 5 seconds. A press lasts half a second. About how many presses are caught?  
   Options: Every one / None at all / About 1 in 10 / About half  
   **Answer:** About 1 in 10. *Why:* A press is seen only if the check falls inside its half second, which is a chance of 0.5 out of 5, or 1 in 10. Checking more often catches more presses.
7. (write) Why does splitting 'wait 5 seconds' into five waits of 1 second, each followed by a check, help?  
   **Answer:** It looks at the button five times instead of once, so a short press is far less likely to be missed.. *Why:* A good answer says the chip checks more often. A chip cannot look while it waits.
8. (sort) Sort each thing as 'probably has a microcontroller' or 'probably has none'.  
   **Answer:** a rice cooker → Probably has one; a steel spoon → Probably has none; a talking toy → Probably has one; a wooden bat → Probably has none; a lift → Probably has one; a plain torch with a single switch → Probably has none. *Why:* Things that remember settings, count time or react to sensors usually have a chip. A steel spoon or a wooden bat has no way to hold a program.
9. (mcq) A phone also holds small chips for charging and touch. What is true of each such chip?  
   Options: It does one job with its own small program / It runs the same games as the main processor / It has no memory / It needs a keyboard  
   **Answer:** It does one job with its own small program. *Why:* A phone is a computer that holds many microcontrollers beside its main processor. Each does one job.
10. (perspective) Who deserves credit when a new tool is built on someone else's earlier work?  
   **Answer:** No single right answer. *Why:* The builders made something people could use. The earlier maker laid the foundation. Many people say that both should be named. This question appears in the story of the Arduino and many other tools.
11. (draw) Draw a flowchart with one question diamond for a lamp that switches on when it is dark.  
   **Answer:** A START oval and a diamond: 'Is the light reading low?' A YES arrow goes to 'Switch lamp on'. A NO arrow goes to 'Switch lamp off'. Both arrows then return to the diamond.. *Why:* A diamond has a yes-or-no question and two arrows out. A loop sends the chip back to ask again.
12. (mcq) Why is it useful that Shakti processor designs from IIT Madras are published openly?  
   Options: They run faster than any other chip / Nobody can copy them / They need no power / Students and makers can read how a processor is built  
   **Answer:** Students and makers can read how a processor is built. *Why:* A published design can be studied, copied and improved. It does not make a chip faster or free of power.
13. (count) A traffic signal's whole cycle takes 90 seconds. How many full cycles happen in one hour?  
   **Answer:** 40. *Why:* One hour is 3600 seconds, and 3600 divided by 90 is 40.
14. (write) A toy always gives the same reply. Give one reason a maker might do this, and one drawback.  
   **Answer:** A reason: it is cheap and safe, since the maker has checked every reply. A drawback: it cannot answer a new question, and it gets dull.. *Why:* A fixed list is simple to test, and its limit is that it cannot go beyond what its writer imagined.
15. (truefalse) E-waste is a problem only in rich countries.  
   **Answer:** False. *Why:* False. India creates a great deal of e-waste, and many informal recyclers earn a living from it, often with little protection.
### Trusting sensors, fair rules and open questions (challenge) (challenge, 15 questions)
1. (write) A sensor says the water is not falling. Give two reasons it may be wrong, and one way to check.  
   **Answer:** Reasons: the tube or sensor may be blocked, or the sensor may be faulty. A check: compare it with another sensor, or see if the drum is really heavier.. *Why:* The chip believes its sensor, so a reading that makes no sense must be checked against something else.
2. (mcq) A lift has two weight sensors that disagree. What should a safe design do?  
   Options: Trust the lower reading / Trust the higher reading / Stop and show an error / Ignore both readings  
   **Answer:** Stop and show an error. *Why:* When two sensors disagree, the chip cannot know which is right. For something that matters, the safe choice is to stop and ask a person to check.
3. (perspective) A toy needs its maker's server to work, and the maker ends the service. Who should have to keep it working?  
   **Answer:** No single right answer. *Why:* The maker sold the toy as a working thing, and the family paid. The maker would also bear costs for years. A fair rule might require the maker to give the information so the toy can run without a server.
4. (mcq) Chip A checks a sensor 10 times a second, and chip B 1000 times. Which uses more power, and why?  
   Options: A, because it waits more / B, because it does more steps each second / Both the same / Neither uses power  
   **Answer:** B, because it does more steps each second. *Why:* Each check is work, and work uses power. Checking more often catches changes sooner, but costs more power. Designers choose.
5. (count) A wheel is 2 metres round. The time between two pulses is 0.5 seconds. What is the speed in metres per second?  
   **Answer:** 4. *Why:* The wheel moves 2 metres in 0.5 seconds, so in a whole second it moves 2 divided by 0.5 = 4 metres.
6. (truefalse) Ada Lovelace's notes of 1843 were written for a machine that was never built in full.  
   **Answer:** True. *Why:* True. Charles Babbage's Analytical Engine was never completed in his lifetime. Her notes describe how it could be programmed.
7. (draw) Draw a flowchart in which a rice cooker switches its heater to low when the pot reaches boiling heat.  
   **Answer:** A START oval and a diamond: 'Is the heat at the limit?' YES goes to 'Switch heater to low'. NO goes to 'Keep heater on'. Both loop back to the diamond.. *Why:* A cooker's chip keeps reading its heat sensor and compares it with a limit.
8. (write) An automatic tap starts for a hand but not for a clear glass. Give one possible reason.  
   **Answer:** An infra-red sensor looks for light bounced back. A clear glass lets most light pass, so little returns.. *Why:* A sensor sees only the one thing it is built to sense, so some objects do not trigger it.
9. (mcq) A repairer cleaned a blocked tube and saved a board. Which reason supports buying a new machine anyway?  
   Options: A newer machine may use less water over its life / Old machines never work again / Chips cannot be mended / Repairers are not allowed  
   **Answer:** A newer machine may use less water over its life. *Why:* A saving in water or power is a real reason to replace. Whether it outweighs the cost of making a new machine depends on how long each would last.
10. (order) Put the steps of an error check in order.  
   **Answer:** ['The drum begins to drain', 'The chip starts a ten-minute count', 'The level stays the same all that time', 'The chip stops and shows an error code']. *Why:* A rule written in advance watches for a reading that makes no sense, and stops the machine when it sees it.
11. (mcq) Which statement about microcontrollers and phones is most accurate?  
   Options: They have nothing to do with each other / A phone has no microcontrollers / The line is blurred, since some chips do both jobs / A microcontroller is always bigger  
   **Answer:** The line is blurred, since some chips do both jobs. *Why:* A phone contains many microcontrollers, and some new chips are strong enough to run many programs. So engineers disagree on exactly where to draw the line.
12. (truefalse) A chip that does millions of steps a second can still miss a very short press if its program is busy elsewhere.  
   **Answer:** True. *Why:* True. Speed does not help if the program is not looking. That is why programs check often or use a wake-up signal.
13. (write) Name one person or group left out of the story of computers, and say what they did.  
   **Answer:** One answer is the six women who programmed the ENIAC. Another is Hernando Barragan, whose Wiring work the Arduino team used. A third is Margaret Hamilton, who led the Apollo software team.. *Why:* Many people helped to make computers and chips, and some were left out of the usual story.
14. (perspective) Should a lift's list of rules be open, so anyone can read and change it?  
   **Answer:** No single right answer. *Why:* Open lists can be checked by many eyes and mended by repairers. A changed list in a lift could also be unsafe. Many people suggest that the list be open to read, and changes be checked by trained people.
15. (odd) Which is the odd one out, and why? A loop, an 'if', a bug, a pin.  
   **Answer:** A pin, because it is a part of a chip. The others belong to a program.. *Why:* A loop and an 'if' are instructions, and a bug is a mistake in them. A pin is a metal leg of the chip.

## Videos
- **A short clear explainer on what a microcontroller is and how it differs from a computer (to be found)** (, 5 min) id `to find`: To see a microcontroller on a real board, with its pins, and hear how it differs from a phone's computer. *Check:* Nobody has watched any. Choose one that is 2 to 8 minutes, accurate, and with no scary or clickbait style.
- **A short explainer on how a washing machine, a lift or a traffic light is controlled (to be found)** (, 5 min) id `to find`: To see sensors and outputs at work inside an everyday machine. *Check:* Nobody has watched any. It must show no mains-electricity experiments a child could copy.
- **PROGRAMMING for kids: Basic concepts, Part 1** (Smile and Learn - English, 4 min) id `_j4Lj-BT00g`: To hear, in very simple words, that a program is a list of step-by-step instructions that a machine follows. *Check:* Made for primary-school children; about 4 minutes. Not watched; it does not mention microcontrollers.

## Quiz
1. (mcq) Which best describes a microcontroller?  
   Options: A sensor that measures heat or light / A bigger copy of a phone's main processor / A small computer on one chip that does one job / A list of instructions written on paper  
   **Answer:** A small computer on one chip that does one job. *Why:* A microcontroller holds a processor, memory and pins on one chip, and does one job for its life. If you chose the sensor, you may be thinking of the part that feeds it. The program is the list that it runs.
2. (mcq) A rice cooker's chip runs one fixed program from the moment power arrives. What does a phone's main computer do differently?  
   Options: Loads and runs whichever program you choose / Runs one fixed program for its whole life / Has no memory at all / Needs no power  
   **Answer:** Loads and runs whichever program you choose. *Why:* A phone loads programs from a large store when you ask. A microcontroller has its one program ready in memory. The line is not sharp, since a phone also holds many microcontrollers.
3. (mcq) A chip starts with a hand in the doorway beam. The hand leaves. A minute later another hand breaks the beam. The chip's whole list is: 'Check the beam. If it is broken, beep.' What happens?  
   Options: It beeps both times / It beeps for ever / It never beeps / It beeps for the first hand only, because nothing sends it back to check again  
   **Answer:** It beeps for the first hand only, because nothing sends it back to check again. *Why:* The list has no loop. The chip checks the beam once, beeps for the first hand, and then stops. A loop that sends it back to the start is what lets it notice the second hand.
4. (mcq) A toy's motor needs far more current than one pin of the chip can give. What does the toy do?  
   Options: It joins the motor straight to the pin / The pin tells a small switch, and the switch carries the big current to the motor / The motor sends its own signal to the chip instead / It swaps the chip for one with no pins  
   **Answer:** The pin tells a small switch, and the switch carries the big current to the motor. *Why:* A pin can give only a very small current. So the chip tells a small switch, such as a transistor, and that switch carries the big current to the motor. The chip is like a finger on the switch.
5. (truefalse) If a chip is given a list with a mistake, it quietly fixes the mistake.  
   **Answer:** False. *Why:* False. A chip does exactly what the list says, so a mistake in the list is carried out too. People find such mistakes by testing.
6. (mcq) A cycle computer's chip counts 4 pulses in 2 seconds. The wheel is 1.5 metres round. What speed does it work out?  
   Options: 2 metres per second / 6 metres per second / 3 metres per second / 1.5 metres per second  
   **Answer:** 3 metres per second. *Why:* 4 turns of 1.5 metres is 6 metres, in 2 seconds. 6 divided by 2 is 3 metres per second. If you chose 2, you divided the count by the time and forgot the wheel size.
7. (mcq) A street lamp's light sensor is covered in dust and reads 'dark' at noon. What will the lamp do?  
   Options: Switch on, since the chip believes the reading / Stay off, since it is day / Break down at once / Wait until evening  
   **Answer:** Switch on, since the chip believes the reading. *Why:* A chip knows the world only through its sensors, so it acts on the reading it gets. Careful designers add checks, but a chip cannot look up at the sky.
8. (mcq) A farmer wants a chip to start a water pump when the soil is dry and stop it when the soil is wet. Which parts must be joined to the chip's pins?  
   Options: A screen and a keyboard / A soil-wetness sensor to read, and a switch to run the pump / The pump to read, and a soil-wetness sensor to run / Two buzzers  
   **Answer:** A soil-wetness sensor to read, and a switch to run the pump. *Why:* The soil sensor tells the chip about the world, so it is an input. The pump is switched by the chip, so its switch is an output. If you chose the pump as the input, you swapped the two.
9. (mcq) Why did many people at first think a computer inside a toaster was silly?  
   Options: Computers were large and very costly then / Toasters get too hot for a chip / Nobody had electricity / Bread cannot be sensed  
   **Answer:** Computers were large and very costly then. *Why:* In the 1960s a computer filled a room and cost a great deal. When one chip could hold a whole computer cheaply, the idea stopped being silly.
10. (mcq) A repairer says: 'Give me the parts and the information, and I will mend it.' What is she asking for?  
   Options: Open-source hardware / E-waste / Right to repair / Sleep mode  
   **Answer:** Right to repair. *Why:* The right to repair is the idea that owners and repairers should be able to fix a thing. Open-source hardware is about sharing designs, which can help repairers, but it is not the same thing.
11. (mcq) A TV remote's cells last a long time. Which design choice helps most?  
   Options: The chip rests in sleep mode until a key is pressed / The chip runs faster / The chip has more pins / The chip is painted black  
   **Answer:** The chip rests in sleep mode until a key is pressed. *Why:* A chip that uses very little power while it waits can last months on small cells. Running faster would use more power.
12. (mcq) A rice cooker is unplugged for a month, and then plugged in again. What happens to its program?  
   Options: It is lost, and must be written again / It waits for someone to load it from a disk / It is still in the chip, and starts when power arrives / It keeps running while the cooker is unplugged  
   **Answer:** It is still in the chip, and starts when power arrives. *Why:* A program stays in a chip's memory when the power is off. When power arrives, the chip starts the program from the beginning. This kind of stored program is called firmware.

## Applications
- A washing machine uses a pressure sensor and a lid switch, so it fills to the right level and never spins with the door open. This saves water and keeps hands safe.
- A traffic signal in a busy city may change its timings through the day. Some junctions use sensors in the road to find waiting vehicles. The aim is to move more people with fewer stops.
- A cycle computer counts wheel turns with a magnet, and a chip works out your speed and the distance you have ridden. Racers and commuters use it to pace themselves.
- A lift's chip remembers every call and picks the order of stops. It also holds the door while a beam is blocked and refuses to move if the floor reads overload.
- A rice cooker's chip watches a heat sensor. It switches the heater to a lower setting when the rice is done, so the rice does not burn.
- A village water-pump controller can start a motor when the tank sensor reads low and stop it when it reads full. This saves the walk to the tank and saves wasted water.

## Spotted around us
- Next time you ride in a lift, watch the floor numbers and listen. Notice that the lift remembers the buttons already pressed, and stops at them in an order that is not always the order you pressed. Count how many floors it skips.
- At a traffic signal, count the seconds of green and of red, using the second hand of a watch or by counting aloud. Notice whether the numbers stay the same each time round, or change when there are many cars.
- Look at a washing machine panel. Find the door, the buttons and the display, and look for where water goes in and goes out. Notice that the door cannot be opened mid-wash, and think of what sensor might know that.
- Look at the front wheel of a cycle that has a small computer on its handlebar. Find the small round magnet on a spoke and the small box on the fork that it passes. Notice that the magnet and the box nearly touch, and think about why.
- Press the button on a talking toy or musical card and listen. Notice that it says the same thing every time. Ask what you would have to do to make it say something new.
- At a hand-washing tap that opens by itself, move your hand slowly in and out. Notice the exact place where the water starts and stops, and see if a dark cloth held in the same spot works as well.

## Open questions
- **Can a machine that follows a list ever understand what it is doing, or only appear to?** Science has no final definition of understanding or of thinking, and no agreed test for inner experience. Philosophers such as John Searle argued that following rules is not understanding. Others disagree. Nobody has found a way to settle it.
- **Who is responsible when a rule written into a machine harms someone?** Courts and makers disagree. The fault might lie with the person who wrote the list, or the firm that sold the machine. It might lie with the person who set it up, or the person who used it. Laws differ from country to country, and are still changing.
- **For how many years should a maker keep a machine mendable, with parts and information for repairers?** A long promise costs the maker money, and a short one means more machines are thrown away. India's government opened a Right to Repair portal in 2022, and some countries have written rules about repair. People still disagree on how long is fair and who should pay.
- **How can old electronic things be recycled safely and fairly?** A United Nations report says people threw away about 62 million tonnes of electronic waste in 2022. Only a little over a fifth of it (22 percent) was recorded as collected and recycled well. In India, many informal recyclers earn a living by taking old devices apart, often with little protection. Nobody has yet found a way to give them safe work and also recover all the metals.
- **Should India make its own chips, or buy them from others?** Making chips needs very costly factories and a long supply chain. Some people say that owning the skill matters for the country's security and jobs. Others say that it would cost too much and that it is wiser to design chips and buy the making of them. The question is still being argued.

## Questions to ask kids
- Think of a machine in your home that remembers something. What do you think it senses, and what does it do about it?
- If you could add one sensor to your school bag, what would it sense, and what would the bag do?
- Who do you think decided when your oldest machine at home would stop being worth mending?
- A lift follows a list. What would you want its list to say about someone who is in a hurry and someone who needs more time?

## Jokes
- Why did the traffic light turn red? *You would too, if you had to change in the middle of the street.*
- Why did the washing machine never finish its wash? *Its list said 'wash, rinse, repeat', and nobody had written 'stop'.*
- What kind of music does a microcontroller like best? *Anything with a good loop.*
- Why did the lift refuse to move with fifteen people inside? *It said, 'I cannot take the weight, so please wait.'*
- Why did the sensor go to school? *To get a little more sense.*
- Why did the robot toy stand outside the door all night? *Its list said 'knock until someone answers', and nobody had written what to do if no one did.*
- Which computer in the house is the best behaved? *The one in the washing machine. It does what it is told and always comes clean.*
- Why did the cycle computer feel dizzy? *It had counted too many turns.*

## Connected maths
- A cycle wheel is 1.6 metres round. A chip counts 5 pulses in 2 seconds. How fast is the cycle in metres per second, and in kilometres an hour? **4 metres per second, which is 14.4 kilometres an hour.**. 5 turns of 1.6 metres is 8 metres, in 2 seconds, so 4 metres per second. In one hour there are 3600 seconds, so 4 x 3600 = 14,400 metres, which is 14.4 kilometres. (queues `math.time.speed.L5`)
- A chip does about 16 million simple steps a second. A person does one step every second, without stopping. About how many days would the person need to do one second of the chip's work? **Close to 185 days.**. There are 24 x 60 x 60 = 86,400 seconds in a day. 16,000,000 divided by 86,400 comes to a little over 185. (queues `math.division.decimal-answers.L5`)
- A phone photo takes about 3,000,000 bytes. A chip's working memory holds about 2,000 bytes. How many times bigger is the photo? **1,500 times bigger.**. 3,000,000 divided by 2,000 is 1,500. (queues `math.fractions.ratio-and-proportion.L5`)
- A lift starts on floor 1 and must stop at floors 2, 0 and 3, pressed in that order. How many floors does it travel if it goes in that order? How many if it goes up to floor 3 first and then down to 0? **6 floors in the order pressed, and 5 floors in the up-then-down order.**. In order: 1 to 2 is 1 floor, 2 to 0 is 2 floors, 0 to 3 is 3 floors, so 6. Up then down: 1 to 2 is 1, 2 to 3 is 1, 3 to 0 is 3, so 5. (queues `math.logic.algorithms.L5`)

## Song
Sense, Decide, Do (sci.electricity.L5): Topic-level song

## Links

## Things to buy
- [A pack of plain index cards or about 20 sheets of plain paper](https://www.amazon.in/s?k=index+cards+blank) (tool): For the lists, flowcharts and strips in the experiment, activities and challenge. A pack costs about Rs 30 to 60. Used in e1, a1, a3, p1, ch1. Use the back of old notebook pages, or A4 sheets cut into quarters. Any stationery shop sells them.
- [Coloured pencils, or three sheets of red, yellow and green paper](https://www.amazon.in/s?k=colour+pencils+box) (tool): To colour the crossing light squares and the flowcharts. A pencil box costs about Rs 50 to 150. Used in e1, a1, p1. Use any pens or crayons at home. Red, yellow and green can be drawn on plain paper.
- [About 2 metres of string and a ruler or a tape measure](https://www.amazon.in/s?k=measuring+tape+small) (tool): To measure the distance round a tin or jar. A tape measure costs about Rs 30 to 80. Used in a2. Use a piece of thread or a strip of paper, and a ruler from the school bag.
- [Printing of the 24 game cards on about 3 pages](https://www.amazon.in/s?k=printing+paper+a4) (print): So the game has real cards to cut out. A print shop charges about Rs 5 to 10 a page. Used in g1. Write each card by hand on an index card, with the front on one side and the back on the other.
- [A picture book about coding and thinking like a computer, such as Hello Ruby by Linda Liukas](https://www.amazon.in/s?k=hello+ruby+linda+liukas) (book): A parent can read it aloud to bring the ideas of lists and loops into a story. The price differs by edition, often around Rs 500 to 1,000. Used in p1. Borrow it from a library, or skip it. Nothing in this lesson needs a book.

## Warm-up
- What three parts does a microcontroller put on one chip? → A processor, memory and pins.
- What is the name of a part that tells a chip about heat, light or push? → A sensor.
- What are the two instructions that turn a list into a controller? → A loop and an 'if'.
- What do we call a mistake in a program? → A bug.
- A chip counts 4 turns of a 2 metre wheel in 2 seconds. What is the speed? → 4 metres per second.
- Name one machine in a home that probably has a chip inside. → A washing machine, a rice cooker, a TV remote, a lift or a talking toy.

## Plan
- Start options: e1, story, big_questions, cards, g1, ch1
- Default order: intro → e1 → summary → terms → explanations → story → a1 → g1 → how_we_found_out → agreed → challenging → a2 → ch1 → big_questions → open_questions → a3 → roots → quiz → p1 → ws-core → ws-stretch → ws-challenge
- Core: e1, a1, g1

## Sources
- DeepKids principles: thinking as a basic process of sensors, signals and switches, many views, no false simplifying, India first, underdogs credited. The Arduino projects are in the Streams and are only mentioned here.
- Texas Instruments, TMS1000 family of microcontrollers, introduced in about 1974; US patent 4,074,351 (programmed calculator), granted in 1978 to Gary Boone and Michael Cochran.
- Federico Faggin, Ted Hoff, Stan Mazor and Masatoshi Shima, the Intel 4004 microprocessor, 1971.
- Hernando Barragan, Wiring, a thesis project at the Interaction Design Institute Ivrea, about 2003 to 2004.
- Massimo Banzi, David Cuartielles and colleagues, the Arduino, Ivrea, Italy, 2005.
- Norbert Wiener, 'Cybernetics: or Control and Communication in the Animal and the Machine', 1948.
- John Searle, 'Minds, Brains, and Programs', Behavioral and Brain Sciences, 1980.
- L. F. Menabrea, with notes by Ada Lovelace, 'Sketch of the Analytical Engine', 1843.
- Ismail al-Jazari, 'The Book of Knowledge of Ingenious Mechanical Devices', 1206.
- European Space Agency and the Ariane 501 Inquiry Board report, 1996.
- J. C. Bose, US patent 755,840, 'Detector for electrical disturbances', 1904.
- United Nations Global E-waste Monitor 2024, for the 2022 world figures.
- Zhuangzi, chapter 3, the story of Cook Ding.
