# Switches: how to build one, how two switches share one light, and how switches count, sense and decide
`sci.electricity.switches.L4`

**Summary.** A staircase light can be turned on at the bottom and off at the top, so which way is 'on'? In this lesson you build a switch from a paper clip, and then the two-way switch that staircases use. A switch is a gap you open and close on purpose. Yet 'up' can mean on at one moment and off at the next. Then you follow the switch outwards: to relays, to the billions of switches inside a phone, and to the gates in living cells.

**Intro.** *Find a torch. Slide its switch slowly, as slowly as you can. Is there a place where the light is half on?* Most torches jump from dark to bright with nothing in between. Something inside moves a very short way, and the light is there or not there. Today you will build that something yourself, from a paper clip and two pins. Then you will build a harder one: two switches that share one bulb, so that either can turn it on and either can turn it off. Use only cells for everything in this lesson. Wall switches and sockets carry mains electricity, which can kill. Never open or poke them.

## Learning outcomes
0. I can say what a switch is: a gap in a circuit that can be closed and opened on purpose.
1. I can build a working switch from a paper clip, two pins and card, and name its three parts.
2. I can say why a loose or dirty contact makes a light flicker.
3. I can predict what two switches will do in a row, side by side, and as a two-way pair.
4. I can build a two-way switch pair and explain why 'up' does not always mean on.
5. I can explain how a relay and a transistor are switches worked by electricity.
6. I can give two examples of switches in living cells, and say what scientists still argue about.

## Terms
- **Switch**: A part of a circuit that can close or open a gap on purpose. *e.g.* The button on a torch closes the gap inside, and the bulb lights.
- **Circuit**: A complete loop that an electric current can travel round. *e.g.* A cell, two wires and a bulb joined in a ring make a circuit.
- **Current**: The flow of electric charge round a circuit. *e.g.* When the torch is on, a current flows from the cells through the bulb.
- **Open switch**: A switch with a gap in it, so the current cannot get through. *e.g.* A torch with its button in the off position has an open switch.
- **Closed switch**: A switch whose contacts touch, so the current can get through. *e.g.* When the torch is glowing, its switch is closed.
- **Contact**: One of the two pieces of metal in a switch that touch to close it. *e.g.* The two drawing pins in a paper-clip switch are its contacts.
- **Conductor**: A material that lets an electric current pass through easily. *e.g.* Metal paper clips and kitchen foil are conductors.
- **Insulator**: A material that does not let an electric current pass through easily. *e.g.* Card, plastic and air are insulators, so the card under a paper-clip switch keeps current away from your hand.
- **Voltage**: The push that makes a current flow, measured in volts. *e.g.* Two torch cells together give 3 volts of push.
- **Volt**: The unit we use to measure voltage. *e.g.* One torch cell gives 1.5 volts.
- **Spark**: A bright flash where current jumps across a small gap of air. *e.g.* A big switch can make a spark as it opens.
- **Arc**: A spark that keeps going across a gap, glowing very hot. *e.g.* An arc lamp or a welder's flame is an arc that is kept going on purpose.
- **Tarnish**: A thin dull layer that forms on metal when it meets air. *e.g.* An old silver spoon goes dull because of tarnish.
- **Contact resistance**: How strongly the place where two contacts meet holds back the current. *e.g.* A loose, dirty touch has high contact resistance, so the bulb flickers.
- **Spring**: A bent or coiled piece of metal or plastic that pushes back to its first shape. *e.g.* A clothes peg has a spring that snaps its jaws shut.
- **Sensor**: A part that changes when the world around it changes. *e.g.* A float in a tank is a sensor, because it rises with the water.
- **Tilt switch**: A switch that closes when it is tipped over. *e.g.* A foil ball that rolls onto two foil strips makes a tilt switch.
- **Reed switch**: Two thin iron strips sealed in a small glass tube that touch when a magnet comes near. *e.g.* Many door alarms have a reed switch in the frame and a magnet in the door.
- **Float switch**: A switch worked by something that floats and rises with water. *e.g.* Many overhead tanks have a float switch that stops the pump when the tank is full.
- **Thermostat**: A switch that opens or closes when the temperature changes. *e.g.* An electric iron clicks off when a bent metal strip inside gets hot enough.
- **Normally open**: A switch that has a gap when nobody presses it. *e.g.* A doorbell button is normally open.
- **Normally closed**: A switch that is joined when nobody presses it, and opens when pressed. *e.g.* The small button for a fridge light is normally closed, and the door opens it as it shuts.
- **Series**: Joined one after another in a row, so the current passes through each. *e.g.* Two switches in series need both to be closed before the bulb lights.
- **Parallel**: Joined side by side on separate branches, so the current can pass through any one. *e.g.* Two switches in parallel light the bulb if either one is closed.
- **Two-way switch**: A switch that always joins its middle contact to one of two other contacts. *e.g.* Two of them let you switch a staircase light at the bottom and at the top.
- **Traveller wires**: The two wires between a pair of two-way switches. *e.g.* In the staircase test the two foil strips are the travellers.
- **Logic**: The study of how true and false statements combine to give an answer. *e.g.* 'The door is shut and the button is pressed' is a logic rule.
- **And, or, not**: The three basic rules of logic. And needs both, or needs either one, and not turns an answer round. *e.g.* A microwave works if the door is shut and start is pressed.
- **Fuzzy logic**: A kind of logic where a statement can be partly true, such as 0.7 true. *e.g.* A washing machine can judge clothes as a little dirty or very dirty and not just yes or no.
- **Electromagnet**: A coil of wire round iron that becomes a magnet while a current flows. *e.g.* A relay uses one to pull its switch closed.
- **Relay**: A switch worked by an electromagnet instead of a finger. *e.g.* The click from a fridge starting is often a relay closing.
- **Transistor**: A tiny switch with no moving parts, worked by a small voltage. *e.g.* A phone chip holds several billion of them.
- **Semiconductor**: A material that conducts poorly alone and well when given a small electrical push. *e.g.* Silicon is a semiconductor.
- **Silicon**: The main element in sand, used to make chips. *e.g.* The chip in a phone is cut from a slice of silicon.
- **Chip**: A small flat piece of silicon holding very many tiny switches. *e.g.* A phone has a chip that does its sums.
- **Binary**: A way of writing numbers with only two signs, off and on. *e.g.* Three switches can show 8 different patterns of off and on.
- **Bit**: One place in a binary number that is either off or on. *e.g.* A row of 8 bits can hold one letter of a keyboard.
- **Contact bounce**: The quick making and breaking of a contact in the moment after a switch is pressed. *e.g.* A dropped steel spoon rattles on a table in the same way.
- **Debouncing**: Waiting a short moment after a press so that a chip counts it once. *e.g.* A TV remote waits briefly before it believes a press.
- **Oscilloscope**: An instrument that draws how a voltage changes over time. *e.g.* On an oscilloscope a switch press shows up as several quick jumps.
- **Membrane**: The thin skin that wraps a living cell. *e.g.* Ion channels are set in a cell's membrane.
- **Ion**: An atom or small group of atoms that carries an electric charge. *e.g.* Sodium in salt is made of ions when it is dissolved in water.
- **Ion channel**: A protein in a cell's skin that opens to let ions through and closes to stop them. *e.g.* In a nerve, a patch of channels opens and sets off the next patch.
- **Protein**: A very small working part of a living cell, made from a chain of simple units. *e.g.* A channel in a cell's skin is a protein.
- **Gene**: A stretch of DNA that holds the instructions for making one working part of a cell. *e.g.* A mango tree switches on genes for flowers at one time of year.
- **DNA**: The long molecule in a cell that holds the cell's instructions for making the parts of a living body. *e.g.* The DNA in a skin cell and in a nerve cell holds the same genes.
- **Quantum physics**: The science of the smallest things, such as atoms and light, where nature behaves in surprising ways. *e.g.* A detector in quantum physics is called an observer, and it need not be a mind.
- **Gravity**: The pull that makes things fall and keeps the Moon going round Earth. *e.g.* A dropped spoon falls because of gravity.
- **Vacuum**: A space with no air in it. *e.g.* Space between the stars is almost a vacuum.
- **Mains electricity**: The electricity that comes into a home through the wall, strong enough to kill. *e.g.* Wall sockets and wall switches carry mains electricity, so we never open them.

## Explanations
### A switch is a gap in a circuit that you can close and open on purpose · *defined*
**Definition:** A switch is a part of a circuit that joins two conductors to complete the loop, or separates them to break it.

A bulb lights only when there is a complete loop from the cell, through the bulb and back to the cell. A switch is a place in that loop where two pieces of metal can touch or be held apart. When they touch, the loop is complete, and we say the switch is closed. When they are apart, there is a gap, and we say the switch is open. Notice that the words run the other way from a door. A closed door stops people. A closed switch lets the current through. The gap can be anywhere in the loop, and it works just the same.
- e.g. Unscrew a torch's cap a little, and the light goes out. You have made a gap, so the cap is working as a switch.
- e.g. Pull one wire off a cell, and the bulb goes dark. Your hand was the switch.
- e.g. On a circuit drawing, an open switch is drawn as a line with a small piece lifted up, like an open gate.
### A gap of air stops the current, because a cell's push is far too small to cross it · *defined*
**Definition:** Voltage is the push that drives a current, measured in volts. Dry air needs about 3,000 volts to carry a spark across one millimetre.

Why does a gap stop the current? The gap is full of air, and air is an insulator, which means it does not let current through easily. A cell pushes the current with a strength called voltage, measured in volts. One torch cell gives 1.5 volts. To push a spark across one millimetre of dry air takes about 3,000 volts. So a cell cannot cross any gap you can see. That is why a switch needs to move only a tiny distance. In a torch switch the metal moves about a millimetre or two, and that is plenty.
- e.g. Two cells in a torch give 3 volts. That is about a thousandth of the push needed to cross one millimetre of air.
- e.g. Lightning does cross air, because a storm cloud builds up a push of many millions of volts.
- e.g. Mains electricity in an Indian home is 230 volts. That is still too little to jump a gap of a millimetre, but it passes easily through a person who touches a bare wire. Never test this.
- **Electricians who fit wall switches:** In daily work air is treated as a perfect insulator. A gap of a few millimetres is trusted to keep 230 volts apart, and it does.
- **Engineers who build switches for power stations:** At hundreds of thousands of volts, air is no longer a good enough gap. When such a switch opens, the current keeps flowing across the air as a bright spark called an arc. So air stops a current only when the push is small for the size of the gap.
### Every hand-worked switch has three parts: two contacts, a mover, and an insulator to hold · *defined*
**Definition:** The contacts are the two pieces of metal that touch. The mover brings them together or apart. The insulating body keeps the current away from the hand.

Now you can build one. Push two drawing pins into thick card, about 2 centimetres apart. Hook a metal paper clip round one pin, so the clip can swing. The two pins are the contacts. The clip is the mover. The card is the insulator. Join one wire of your circuit under each pin. Swing the clip onto the second pin, and the loop is complete. Swing it away, and the loop is broken. Every switch you can press has these three parts, though they may be hidden inside plastic. The plastic is there so your finger touches an insulator and never the metal.
- e.g. If you have no drawing pins, use two strips of kitchen foil taped to card, and press a third foil strip across them.
- e.g. A clothes peg with foil wrapped round each jaw is a switch that springs closed when you let go.
- e.g. A plastic-coated paper clip will not work until the coating is scraped off where the clip touches the pin.
### A switch is only as good as its touch: loose or dirty contacts make flicker and heat · *defined*
**Definition:** Contact resistance is how much the place where two contacts meet holds the current back. A small, dirty or loose touch has a high contact resistance.

Your paper-clip switch may make the bulb flicker. The reason is in the touch. Two pieces of metal that look flat meet only at a few tiny high points. If the touch is light, or the metal is dull with tarnish, little current gets through. Tarnish is a thin layer that forms when metal meets air, and it is a poor conductor. So a good switch does two things. It presses the contacts together firmly with a spring. And it rubs them a little as they meet, which scrapes the tarnish off. A poor touch also gets hot, because the current is squeezed through a small spot.
- e.g. A torch that lights only when you shake it usually has a loose or tarnished contact, and the cells may be fine.
- e.g. Rub a dull drawing pin with a rough cloth or an eraser until it shines, and the bulb is often brighter.
- e.g. The click of a wall switch is a spring snapping the contacts together fast and hard.
- e.g. A wall switch or plug that feels hot, crackles or smells of burning has a bad contact inside. Tell a grown-up at once, and do not touch it.
### A switch can be closed by a finger, a tilt, a magnet, floating water, heat or light · *defined*
**Definition:** A switch can be worked by anything that is able to move its contacts. The thing that moves them decides what the switch responds to.

So far a finger has moved the clip. But the mover does not care what pushes it. Anything that can bring two contacts together can work a switch. This turns a switch into something that responds to the world. A ball that rolls onto two contacts makes a tilt switch. A float that rises with water makes a switch that closes when a tank is full. A strip of two metals that bends when heated makes a switch that opens when an iron is hot enough. In each case nobody presses anything. The thing being watched closes the gap.
- e.g. Many overhead water tanks in Indian flats have a float switch that stops the pump when the tank is full.
- e.g. A reed switch is two thin iron strips sealed in a small glass tube. A magnet brought near makes them touch. Many door alarms use one.
- e.g. An electric iron clicks off and on by itself. Inside, a strip made of two metals bends as it heats and pulls the contacts apart.
- e.g. Some street lamps switch on at dusk by a sensor that responds to fading daylight, so they come on earlier on a cloudy evening.
- **Electricians and engineers:** These are sensors joined to switches. The float or the strip is a simple machine that moves when something changes. Nothing is decided. A cause produces an effect.
- **Norbert Wiener, an American mathematician, in his book 'Cybernetics' of 1948:** A thermostat senses heat and acts to change it. Wiener said this is, in a very small way, what a living body does when it keeps its temperature steady. Wiener studied machines and living beings with the same ideas. Many biologists find this useful. Others say the likeness hides how different a living being is.
### A switch can rest open or rest closed, and pressing does the opposite · *defined*
**Definition:** A normally open switch has a gap until it is pressed. A normally closed switch is joined until it is pressed.

A doorbell button is open while it rests. Pressing closes it, and letting go opens it again. Now think of the light inside a fridge. It is dark when the door is shut and bright when the door opens. The door presses a small button as it shuts. So this button must work the other way round. It is closed while it rests, and pressing opens it. Both kinds have the same three parts. The only difference is where the spring holds the mover when nobody is touching it. Designers choose the resting state by asking one question: what should happen if nothing is pressed?
- e.g. Open a fridge and press the small button near the door frame with a finger. The light goes out.
- e.g. A car's inside light uses the same idea, with a button in the door frame.
- e.g. A key on a phone or a keyboard is normally open, and it closes only while it is held down.
- e.g. A burglar alarm loop is normally closed. Cutting the wire opens the loop and sets off the alarm, so a thief cannot silence it by cutting.
### Two switches in a row need both closed, and two side by side need only one · *defined*
**Definition:** Switches in a row are in series: the current must pass through each. Switches side by side are in parallel: the current can pass through any of them.

One switch gives two states, open or closed. Put two switches in one circuit, and the way you join them makes a rule. Join them in a row, one after the other, and the bulb lights only when both are closed. Join them side by side, each on a separate branch of wire, and the bulb lights when either is closed. Engineers use the row when two things must both be true before a machine may run. They use side by side when any one of several people should be able to start something.
- e.g. A microwave oven runs only if the door is shut and the start button has been pressed. The door works a switch that sits in a row with the start switch.
- e.g. A mixer-grinder in many kitchens starts only when the jar is locked in place and the knob is turned.
- e.g. A doorbell with a button at the gate and another at the door has the two buttons side by side.
- e.g. A stop button on a bus can be pressed at any seat. All the buttons are side by side.
### The staircase puzzle: neither a row nor side by side lets you switch on downstairs and off upstairs · *defined*
**Definition:** A staircase light must change whenever either switch is flipped, whatever the other switch is doing. Neither a row nor side-by-side wiring can do this.

Here is a real problem. A staircase has one light, a switch at the bottom and a switch at the top. You want to turn the light on at the bottom, climb, and turn it off at the top. Try a row. You close the bottom switch, but the top one is open, so nothing lights. Try side by side. You close the bottom switch and the light comes on. At the top, you find that the top switch is already open. Opening it changes nothing, and the light stays on. So both simple joinings fail. The staircase needs a different kind of switch.
- e.g. With side-by-side switches you would have to walk back down in the dark to turn the light off.
- e.g. The same problem comes up in a long corridor, and in a bedroom with one switch at the door and one by the bed.
- e.g. Before you read on, try to solve it with your paper-clip switches. Many people need more than one try.
### A two-way switch never opens: it chooses one of two paths · *defined*
**Definition:** A two-way switch has one mover and two contacts. The mover always rests on one contact or the other, so it sends the current down one of two wires.

The answer is a switch with three places for wires. Push three pins into card in a triangle. Hook the paper clip on one pin, so the clip can swing to touch either of the other two. Call those two pins A and B. This switch has no off position. It only chooses A or B. Now make a second one the same. Join the two A pins with one strip of foil, and the two B pins with another. Put the cell and bulb between the two clips. The bulb lights only when both clips rest on the same strip. If one is on A and the other on B, the loop is broken.
- e.g. The two foil strips between the switches are called travellers, because the current travels along one or the other.
- e.g. Inside a real staircase switch there are three screws for three wires, where a plain switch has two.
- e.g. Electricians in India call this a two-way switch. In North America the same switch is called a three-way switch, after its three screws.
### With a two-way pair, 'up' sometimes means on and sometimes means off · *defined*
**Definition:** In a two-way pair, the light is on when the two switches choose the same path. Flipping either switch always changes the light.

Work through all four cases with your pair. Both clips on A: lit. First on A, second on B: dark. Both on B: lit. First on B, second on A: dark. So the rule is that the light is on when the two switches match. Now look at one switch alone. With the first clip on A, the bulb was lit in one case and dark in another. So the position of one switch does not tell you if the light is on. It tells you only when you also know the other switch. What each flip always does is change the light, from on to off or from off to on.
- e.g. On a real staircase the bottom switch may be up with the light on in the morning, and up with the light off in the evening. Somebody flipped the top switch in between.
- e.g. That is why staircase switches are almost never marked 'on' and 'off'.
- e.g. With three or more switches on one light, as in a long corridor, electricians add a switch that swaps the two travellers. Each flip still changes the light.
- **Residents of a block of flats who use one staircase light:** The switch is a button that means 'change the light'. Nobody needs to know which way is on. They look at the lamp and flip if they want the other state.
- **An engineer who designs logic circuits:** The pair is answering a question about sameness: are the two switches in the same state? Engineers build the same rule out of transistors and use it inside computers to compare two things.
### Switch rules are the rules of logic: 'and', 'or' and 'not' · *defined*
**Definition:** Logic is the study of how true and false statements combine. A closed switch can stand for 'true' and an open switch for 'false'.

The rules you found have names in logic, the study of how true and false statements combine. Two switches in a row light the bulb when the first and the second are closed. That is the rule 'and'. Two side by side light the bulb when the first or the second is closed. That is 'or'. A normally closed button gives 'not': the light is on when the button is not pressed. So a circuit of switches can work out the answer to a question made of 'and', 'or' and 'not'. Every sum a computer does is built from these three rules, repeated a very large number of times.
- e.g. A lift moves only if the door is shut and a floor button has been pressed and the load is not too heavy.
- e.g. A washing machine fills only if the lid is shut and the water level is not yet high.
- e.g. 'The light is on if the two switches match' can be built from 'and', 'or' and 'not' alone.
- **George Boole, an English mathematician, in 'The Laws of Thought', 1854:** Boole wrote reasoning as a kind of algebra with only two values, true and false. He was thinking about thought, and knew nothing of electric switches.
- **Jain philosophers, in the teaching called syadvada:** A statement is true 'in some respect'. The Jain thinkers list seven ways to speak of a thing. It is. It is not. It both is and is not. It cannot be described. The other three mix 'cannot be described' with the first three. Two values are too few for the real world.
- **Lotfi Zadeh, born in Baku and working in California, in 1965:** Zadeh proposed 'fuzzy logic', where a statement can be partly true, such as 0.7 true. 'The clothes are dirty' is rarely a plain yes or no. Some washing machines and cameras use fuzzy logic. Inside the chip it is still worked out by two-state switches.
### A relay is a switch worked by electricity instead of a finger · *defined*
**Definition:** A relay is a switch whose mover is pulled by an electromagnet. A current in one circuit opens or closes a gap in another circuit.

For switches to work out long questions by themselves, one switch must be able to work another. A relay does this. Inside is an electromagnet, a coil of wire round iron that becomes a magnet while current flows in the coil. Near it is an iron strip that carries a contact. Send a small current through the coil, and the magnet pulls the strip, and the contacts close. Stop the current, and a spring opens them. So the output of one circuit becomes the finger for the next. A relay also lets a small, safe current control a large one.
- e.g. A car's horn button carries a small current. That current works a relay, and the relay switches the large current the horn needs.
- e.g. The click you hear from a fridge or an inverter when it starts is often a relay closing.
- e.g. Old telephone exchanges were rooms full of relays that connected one caller to another.
- e.g. In 1947 the team running the Harvard Mark II computer found a moth caught between the contacts of a relay. The moth's body had kept the switch from closing. The team taped the moth into their logbook, which the computer scientist Grace Hopper often spoke about later.
### A transistor is a switch with no moving parts, and a phone holds billions of them · *defined*
**Definition:** A transistor is a switch made from a semiconductor. A small voltage on one part of it lets current through the rest, or stops it.

A relay has a strip that must swing, so it is slow and it wears out. A transistor does the same job with nothing moving. It is made of silicon, the main element in sand. Silicon is a semiconductor: a material that conducts poorly by itself, and well when it is given a small electrical push in the right place. A transistor has three connections. A small voltage on the middle one decides if current can pass between the other two. Because nothing swings, a transistor can switch billions of times each second. And it can be made so small that the chip in a phone holds several billion of them.
- e.g. The parts of a modern transistor are a few millionths of a millimetre across. Thousands would fit across the width of one hair.
- e.g. The first working transistor, made in 1947, was a few centimetres across.
- e.g. A transistor that is 'off' still lets a tiny current leak through. That leak is one reason a phone left unused slowly loses charge.
- **John Bardeen, Walter Brattain and William Shockley, at Bell Labs in the United States, 1947:** They built the first working transistor from germanium, a semiconductor like silicon, and shared a Nobel Prize in 1956.
- **Mohamed Atalla, born in Egypt, and Dawon Kahng, born in Korea, at Bell Labs in 1959:** They built a different kind of transistor on silicon with a thin layer of oxide. It could be made very small and in vast numbers. Almost every transistor in use today is of their kind, though their names are far less known.
- **Chip designers today:** A transistor is never perfectly on or perfectly off. Designers choose a voltage above which they call it on and another below which they call it off. So 'on' and 'off' are names people give to 'enough' and 'not enough'.
### Two states are enough to write any number, word or picture · *defined*
**Definition:** Binary is a way of writing numbers with only two signs. Each place in a binary number is one of two states, and is called a bit.

Why would anyone want billions of switches? Because a row of things that each have two states can stand for any number. One switch has 2 states. Two switches have 4 patterns: off-off, off-on, on-off and on-on. Three have 8, and each extra switch doubles the count. Eight switches give 256 patterns, enough for every letter and sign on a keyboard. This way of writing with two signs is called binary. A photo on a phone is a very long row of on and off, held in tiny switches. So is a song, and so are the words of this lesson.
- e.g. Ten switches give 1,024 patterns. Twenty give more than ten lakh.
- e.g. With your fingers up or down as two states, you can count to 31 on one hand and to 1,023 on two.
- e.g. The Tamil letter அ, the Hindi letter अ and the English letter A are each stored as a different pattern of on and off.
- **Pingala, in the Chandahshastra, a Sanskrit work on the rhythms of poetry written more than two thousand years ago:** Every syllable in Sanskrit verse is either short (laghu) or long (guru). Pingala gave rules for listing every possible pattern of short and long in a line of a given length, and for counting them. This is counting with two signs. Scholars are not sure exactly when he lived.
- **The I Ching, a Chinese book of wisdom that is more than two thousand years old:** Its 64 figures are each a stack of six lines, and each line is whole or broken. Six two-state lines give exactly 64 patterns. The book uses them to think about change, and not for arithmetic.
- **Gottfried Leibniz, a German mathematician, in a paper of 1703:** Leibniz set out arithmetic using only 0 and 1. In the same paper he pointed to the I Ching's figures as an older example of the same pattern.
### A switch does not close once: its contacts bounce for a few thousandths of a second · *defined*
**Definition:** Contact bounce is the rapid making and breaking of a contact, several times, in the moment after a switch is pressed.

All this assumes that a press is one clean event. Look closely, and it is not. When two metal contacts meet, they hit and spring apart, like a dropped ball. They touch, part, touch and part several times before they settle. This is called contact bounce, and it lasts a few thousandths of a second. Your eye cannot see it in a lamp. But a chip that checks the switch a million times a second sees every bounce as a separate press. So the chip is told to wait a short while, and then to look again. Engineers call this debouncing.
- e.g. A worn computer keyboard that types 'tt' when you press 't' once has a key whose bounce has grown too long.
- e.g. A TV remote waits a few hundredths of a second after a press before it believes the press.
- e.g. Drop a steel spoon flat on a table and listen to it rattle and settle. Switch contacts do the same thing, much faster.
- **Visitors who ring a doorbell:** The press is one event. It happened at one moment, and the bell rang once.
- **An engineer watching the same press on an oscilloscope, an instrument that draws how a voltage changes in time:** There are several closings and openings. Which of them was 'the press' is a choice the engineer makes when she sets how long the chip should wait.
### A light can be dimmed using only on and off, by switching very fast · *defined*
**Definition:** Fast switching dims a lamp by turning it fully on and fully off many times each second. The share of each moment spent on decides how bright the lamp looks.

If a switch has only two states, how does a phone screen glow at half brightness? Often it does not. It is switched fully on and fully off, hundreds of times each second or more. Your eyes cannot keep such fast flashes apart, so they add them up. If the light is on for half of each tiny moment, you see it as half bright. If it is on for a tenth, you see it as dim. So a smooth range of brightness can be made from two states alone. What looks like 'in between' is two states taking turns too fast to notice.
- e.g. Wave a hand quickly in front of a dimmed LED torch or a dimmed phone screen. With many lamps you see several separate hands, because the light is flashing.
- e.g. Point a second phone's camera at a dimmed screen. Dark bands may crawl across the picture, for the same reason.
- e.g. A newer ceiling-fan regulator slows the fan by letting the current through for only part of each moment. Older regulators used a coil of wire that wasted the extra current as heat.
### Living cells have gates that open and close, and nerve signals run on them · *defined*
**Definition:** An ion is an atom or small group of atoms that carries an electric charge. An ion channel is a protein in a cell's skin that opens to let ions through and closes to stop them.

Switches were not first made in factories. Every living cell is wrapped in a thin skin called a membrane. Set in the membrane are proteins called ion channels. Ions are charged particles, such as the sodium in salt. A channel is either open, so ions stream through, or closed. Some channels open at a touch, some when the voltage across the membrane changes, and some when a certain chemical arrives. In a nerve, one patch of channels opens, and that makes the next patch open, and so a signal runs along. So when you decide to press a switch, millions of far smaller gates open and close in your arm first.
- e.g. Touch a touch-me-not plant, called thottalvadi in Tamil. Channels open in the cells at the base of each leaflet, an electrical signal spreads, water leaves those cells, and the leaflets fold.
- e.g. A Venus flytrap shuts when a hair inside the trap is touched twice within about 20 seconds. The first touch starts a short-lived electrical signal, and a second touch inside that time is enough to close the trap.
- e.g. A bacterium has channels that open when the cell swells too much, and let water and salts out so that they do not burst.
- **Erwin Neher and Bert Sakmann, in Germany, 1976:** They pressed a very fine glass tube against a cell and recorded the current through a single channel. The current jumped between two levels, open and closed, with nothing in between. They received a Nobel Prize in 1991.
- **Jagadish Chandra Bose, in Kolkata, in the early 1900s:** Bose built instruments that recorded electrical signals in plants such as the touch-me-not, and argued that plants respond to the world much as animals do. His measurements were real and ahead of their time. His wider idea, that one kind of response runs through metal, plant and animal alike, is not accepted by most scientists.
- **Many biologists today:** Calling a channel a 'switch' is a helpful comparison and no more. A channel flickers open and closed by chance, and what matters to the cell is how thousands of channels behave together.
### Genes are switched on and off, which is how one set of instructions makes many kinds of cell · *defined*
**Definition:** A gene is a stretch of DNA that holds the instructions for making one of the cell's working parts. A gene is 'on' when the cell is reading and using those instructions.

There is a slower kind of switching inside cells. Nearly every cell in your body carries the same full set of genes. A gene is a stretch of DNA, the long molecule that holds a cell's instructions. Yet a skin cell and a nerve cell are very different. The difference is in which genes each cell is using. A gene being used is said to be switched on. Bacteria do this too. The gut bacteria called E. coli make the tools for digesting milk sugar only when milk sugar is around them. When the sugar is gone, they stop making them.
- e.g. A caterpillar and the butterfly they become carry the same genes. Different genes are switched on at each stage of life.
- e.g. In a calico cat, patches of orange and black fur show where one of two colour genes has been switched off in the skin.
- e.g. A mango tree switches on the genes for flowering only at a certain time of year, when the days and the temperature are right.
- **Barbara McClintock, an American scientist who studied maize from the 1940s:** From the speckled colours of maize grains, she worked out that some pieces of DNA move about and turn other genes on and off. Most scientists ignored her work for many years. She received a Nobel Prize in 1983.
- **François Jacob and Jacques Monod, in Paris, 1961:** They showed how E. coli control the milk-sugar genes. A protein sits on the DNA and blocks the gene. Milk sugar makes the protein let go. Their picture of an on-off switch became the model for all gene control.
- **Biologists who measure single cells, since about 2000:** In one cell at a time, a gene is read in bursts, with quiet spells between. How much is made varies from cell to cell by chance. So 'on' and 'off' describe the average well, and one cell at one moment less well.
### Is the world built from on-and-off at the bottom? Nobody knows · *idea*
**Definition:** Some physicists suggest that the deepest description of nature is made of yes-or-no answers. Others think nature is smooth and that two-state switches are something we build on top of it.

You have now met two-state things at every size: a paper clip, a relay, a transistor, a channel in a cell, a gene. Does that mean the world itself is made of yes and no? Science has not settled this. A few physicists think it may be. Others point out what you saw in this lesson. A transistor leaks. A contact bounces. A gene is read in bursts. Each time we looked closely, the clean 'on' and 'off' turned out to be a line that somebody drew through something smoother. What do you think? Which would you test first?
- e.g. A dimmed lamp looks smooth, yet is made of on and off. A switch looks two-state, yet its contact is rough and bouncing. Each view hides the other.
- e.g. In quantum physics some measurements can give only one of two results. The word 'observer' in that physics means anything that measures, such as a detector, and not a mind.
- **John Wheeler, an American physicist, in a talk of 1989 called 'It from Bit':** Every particle and every force, he suggested, gets its meaning in the end from yes-or-no answers to questions put by measuring instruments. This is an idea. No experiment has shown it.
- **Konrad Zuse, a German engineer who built early computers from relays, in a book of 1969:** He proposed that the universe might itself be a kind of computing machine working in small steps. Few physicists accept this, because the known laws of nature work smoothly in space and time.
- **Most physicists:** The best-tested theories describe fields that vary smoothly. Two-state behaviour appears in special cases. Switches are an invention that forces a smooth world to behave in two clear ways, because that is easy to copy without mistakes.

## Mostly agreed
- Opening a switch that carries a large current makes a spark, and big switches need a way to put the spark out. *How we know:* When contacts part, the current heats the last point of touch so strongly that the air there conducts for a moment. Switches at power substations break their contacts inside a vacuum or a special gas for this reason. In a dark room a faint blue flash can sometimes be seen through the gap of a wall switch as it is turned off.
- A mechanical switch wears out, and makers test how many presses it survives. *How we know:* Each press bends a spring and rubs the contacts. Makers press sample switches by machine until they fail. Keyboard keys are commonly rated for millions of presses, and a transistor, with nothing to rub, has no such limit from pressing.
- A memory chip is made of switches that stay the way they were left, even with the power off. *How we know:* In the memory of a phone, each tiny cell holds a small electric charge or holds none, and keeps that state for years. A phone with 64 gigabytes of storage has room for more than five hundred billion such yes-or-no states.

## How we found out
**George Boole, Akira Nakashima, Claude Shannon, 1854 to 1937.** For most of history, logic belonged to philosophers, and wiring switches was a craft learned by trying. Nobody thought the two had anything to do with each other. In 1854 George Boole, a largely self-taught teacher in Ireland, published 'The Laws of Thought'. It turned reasoning into an algebra with two values. For about eighty years it was treated as an oddity of pure mathematics. Meanwhile telephone exchanges grew into huge tangles of relays, and engineers designed them by experience and long trial. In Japan, the engineer Akira Nakashima began publishing papers in about 1935 that showed relay circuits obeying a two-valued algebra. In the United States, a 21-year-old student named Claude Shannon showed the same in his thesis of 1937. Any relay circuit can be written in Boole's algebra. Any statement in that algebra can be built from relays. Shannon's thesis became famous. Nakashima's work was little known outside Japan for decades. After this, a circuit could be designed on paper as a problem in logic, and that is how every computer chip is designed today.  
*What people believed before:* People held that logic is something only minds do. They thought a switch circuit was just plumbing for electricity. This seemed believable because logic was written in words and circuits were built by hand. Different people studied the two, and they never met.

## Challenging perspectives
- **Everything in the universe comes, at bottom, from yes-or-no answers.** (John Wheeler in 1989, and some physicists who study information since then; *minority*)  
  For: Quantum physics has some measurements with exactly two possible results. The greatest amount of information a region of space can hold seems to be a countable number of bits. This hints that information may be more basic than matter.  
  Against: No experiment has shown space or time to come in steps. The best-tested laws describe smooth fields. A count of information may be a way of describing nature and not what nature is made of.
- **A gene is an on-off switch.** (François Jacob and Jacques Monod in 1961, and many textbooks since; *debated*)  
  For: In E. coli a blocking protein either sits on the DNA or does not. Whole groups of cells turn a gene's product up or down sharply when conditions change.  
  Against: Measurements in single cells show genes read in bursts of varying size. Many genes are controlled by dozens of signals at once and can be set to many levels, more like a dimmer than a switch.
- **A nerve cell is a simple on-off unit, and a brain is a network of such units.** (Warren McCulloch and Walter Pitts, in a paper of 1943; *debated*)  
  For: A nerve cell either sends a signal along its fibre or does not. Their two-state model showed that networks of such units can work out any 'and', 'or' and 'not' question. Today's artificial neural networks grew from it.  
  Against: Later work found that one nerve cell does a great deal of working-out within its own branches. A nerve cell also changes with use, and chemicals around it alter how it responds. Many brain scientists now say a single nerve cell is closer to a small computer than to one switch.

## Roots
You have built a switch and a two-way pair, and followed switches from a paper clip to a living cell. Now we ask what a switch tells us about ourselves and the world.

**Deep truth.** In the Staircase Switch Test, the first clip on A lit the bulb. Then you moved the second clip, and the first clip on A meant dark. The first switch had not moved and was still touching metal. So no position of that switch is 'on'. On is what the whole loop is doing, and one part cannot hold it alone.  
*Habit it breaks:* We say 'the switch is on' as if on were a state kept inside the switch, the way its colour is. That habit lets us think any part can be understood by looking at that part alone. The two-way pair shows a part whose state says nothing until the other part is known.  
*Evidence:* The table of four cases from the test. The first clip on A appears twice, once with the bulb lit and once with the bulb dark. The same is true of the first clip on B.

- *who am i:* Before your finger pressed the clip, gates opened and closed in the cells of your arm, and before that in your brain. You did not work each gate. Yet the press was yours. You are what all that switching is doing together, as 'on' is what the whole loop is doing.
- *what is life:* A cell stays alive by opening and closing gates and by turning genes on and off as the world around them changes. A bacterium, a touch-me-not and a child all do this. Living is a great deal of sensing and switching, going on in every cell at once.
- *what is this world:* A switch works because of a gap, a small space with almost nothing in it. Two states, gap and no gap, are enough to hold every number, word and picture people have stored. Very much can be built from very little, as long as the little can be arranged.

The two-way switch never broke the circuit by itself. It only chose a path, and the light depended on how that choice met another choice made somewhere else. That is a fact about wiring, and it points further. Much of what we call the state of a thing turns out to be a state of the whole that the thing is part of. Think of on, off, working and broken. Consciousness is the ground that every part and every whole arises from, and so the part and the whole are never truly two. Many scientists stop before this last step, and their view is given below.

- **Tao Te Ching, chapter 11:** Thirty spokes meet at one hub, and the empty hole in the middle is what makes the wheel useful. Clay is shaped into a pot, and the empty space inside is what makes the pot useful. What is there gives us something to hold. What is not there gives it its use. (Laozi was writing about how to live, and not about electricity. A switch is a plain example of the same shape. Its metal carries the current, but the air gap, where there is no metal, is the part that lets us choose.)
- **Tao Te Ching, chapter 42:** The Way gives rise to one. One gives rise to two. Two gives rise to three, and three gives rise to the ten thousand things. (In this lesson two states, open and closed, were enough to write any number, and rows of them hold every photo and song on a phone. The verse is a teaching about how the many come from the simple. Binary counting does not prove it. It is a small picture of how much two can make.)
- **Rig Veda 10.129, the Nasadiya Sukta:** The hymn imagines a time before the world, and says that there was then neither 'is' nor 'is not'. It asks where everything came from, and ends by saying that perhaps even the highest seer does not know. (A switch needs both of its states to mean anything. 'On' has no meaning unless 'off' is possible. The hymn asks what there could be before any such pair, and it is honest that it has no answer. This lesson's last card ends at the same kind of question.)
- Science (settled): Single ion channels in living cells have been recorded jumping between open and closed. Nerve signals in animals and electrical signals in plants are built from them.
- Science (idea): Some physicists suggest that information, counted in yes-or-no answers, is more basic than matter. No experiment has settled this.
- Other view, Physicalism, the view of most brain scientists, and the Charvaka thinkers of ancient India: A switch is matter obeying cause and effect, and so is a cell. A brain is a very large arrangement of such parts. On this view awareness is something that brains produce. It ends when the body ends. There is no need to speak of a ground beneath matter. The likeness between a staircase and a self is a comparison and proves nothing.
- Practice, Find the gap (3 min): Sit still together. Say: 'Breathe in slowly. At the top of the breath, before it turns to go out, there is a small pause. Notice it. Now breathe out. At the bottom there is another pause. For five breaths, just look for the two pauses.' Afterwards ask: 'Did you make the breath turn, or did it turn by itself?'
- Ask: In the two-way pair, the same clip position meant lit one time and dark the next. Is there anything about you that stays the same whatever the people around you do?
- Ask: Your finger closed the paper-clip switch. What closed the gates in your finger's cells? And what closed whatever came before that?
- Ask: The gap in a switch is almost nothing, and it does the choosing. What are the gaps in your own day, and what do they make possible?

## Deep and big questions
- *deep:* On a staircase, the bottom switch is up and the light is on. An hour later the same switch is still up and the light is off. Did the switch change, or did the meaning of 'up' change? (hint: Ask what else you would need to know before you could say what 'up' means.)
- *deep:* A press on a switch is really several bounces. If you looked closely enough at any 'moment', such as a clap or a blink, would it also turn out to be many smaller events? (hint: Pick one event and imagine filming it slower and slower. Does the slowing ever have to stop?)
- *deep:* A float switch stops the pump when the tank is full. Did the switch decide to stop the pump, or did the person who designed it decide, years earlier? (hint: Compare it with a touch-me-not leaf folding, and with you pulling your hand back from something hot. Where would you put the deciding in each?)
- *deep:* A dimmed lamp is only ever fully on or fully off, yet you see it as half bright. Which is the true brightness: what the lamp does, or what you see? (hint: Think about who or what is doing the adding-up, and whether a fast camera would agree with your eyes.)
- *big:* A phone holds a photo of your friend as a long row of on and off. Is the photo in the switches, or does it need someone who knows how to read them? (hint: Imagine the same row of on and off read by a machine that expects a song instead of a picture.)
- *big:* Many questions in life are asked as yes or no: right or wrong, friend or not, clever or not. Which of them are really two-state, and which have been forced into two states to make them easier to handle? (hint: Think of the transistor, where engineers choose the line between on and off. Who chooses the line in the questions you thought of?)
- *big:* Your own cells are opening and closing millions of gates each second without asking you. Are you the one working those switches, or are you what the switching adds up to? (hint: Try to find one thing you do that happens without any gate in any cell opening or closing.)
- *big:* A gap of air, which is almost nothing, is what gives a switch its power to choose. Where else does an empty space do the useful work? (hint: Look at a cup, a doorway, a flute, and the pauses between words when someone speaks.)

## Story: The Label That Would Not Stay True
*A made-up story set in Kozhikode, Kerala. The people and the house are imagined. What is real: how a two-way staircase switch is wired, why its positions cannot be labelled, and that a touch-me-not folds when channels open in the cells at the base of each leaflet. An electrician would open a switch only with the mains turned off, as Shyamala does here with a spare switch that is not connected to anything.*

The house on Beach Road had two floors and one staircase light. Nilofer, who was nine, lived downstairs. Upstairs lived Joseph uncle, who was new, and who had bumped his knee on the stairs twice in one week.

'It is the switches,' he said. 'I never know which way is on.'

So Nilofer made labels. She cut four small squares of paper and wrote ON and OFF on them in green and red. She stuck ON above the bottom switch and OFF below it. The light was on and the switch was up, so that was plainly right. She ran upstairs and did the same at the top.

That evening Joseph uncle knocked. 'Your label is telling lies,' he said, and he was smiling, but only a little. 'My switch says ON. The stairs are dark.'

Nilofer went to look. The top switch was up, beside her green ON. The light was off. She flipped the switch down, to OFF, and the light came on.

'I wrote it right,' she said. 'It was right this morning.'

'Then somebody changed the switch,' said Joseph uncle.

'Nobody changed anything. It is the same switch.'

They were still arguing when Shyamala chechi came up the stairs with her tool bag. She was the electrician for the whole lane, and she had come to mend the pump. She listened to both of them. Then she sat down on the top step and took a spare switch out of her bag. It was not joined to any wire.

'Never open one on the wall,' she said. 'This one is safe, because it is connected to nothing.' She turned it over. 'How many screws?'

'Three,' said Nilofer. 'A light switch should have two. One wire in and one wire out.'

'A room switch has two. That switch makes a gap or closes it. This one never makes a gap at all.' She pressed the rocker one way and then the other. Inside, a small brass strip tipped like a see-saw, first onto one contact and then onto the other. 'It only chooses. Left road or right road. There are two wires running down inside your wall, from this switch to the one below. Each switch picks one of the two.'

Nilofer looked down the stairs and thought about the two hidden wires. 'So if I pick the left wire up here, and the bottom switch has also picked the left wire...'

'Then there is a whole path, and the light is on.'

'And if I pick left and the bottom one has picked right, the path is broken in the middle. Even though both switches are touching something.'

'Even though,' said Shyamala chechi.

Joseph uncle rubbed his knee. 'So when I came home, my switch was up, and that meant off. Because the child downstairs had...'

'Because my switch was down,' said Nilofer slowly. 'In the morning mine was up. Up and up, same wire, light on. Then I went out and flipped mine down. So your up became off. And you were not even home.' She looked at her green label. 'It was true when I wrote it. Then I made it false from downstairs, without touching it.'

'Then what should the label say?' asked Joseph uncle.

Nilofer thought for a while. 'It cannot say ON. It can only say SAME or DIFFERENT, and for that you need to see both switches at once. Nobody can.' She peeled the label off. 'I think it should say CHANGE. That is the only thing this switch always does.'

Shyamala chechi laughed and stood up. On the landing windowsill there was a pot with a touch-me-not growing in it. She brushed one feathery leaf with the back of her finger, and the leaflets folded shut, pair by pair.

'Who switched that off?' she asked.

'You did,' said Joseph uncle.

'I only touched. In the cells at the foot of each little leaf there are gates, far too small to see. My touch opened some. Those opened others. Water moved out, and the leaf folded. In ten minutes or so the plant will open their leaves again, and I will have nothing to do with it.' She picked up her bag. 'A lot of switching goes on that no finger does.'

After she had gone down to the pump, Nilofer stayed on the step. The light was on. Her switch downstairs was down, and so was this one. She knew that only because she had counted. If someone flipped a switch now, the light would go off, and both switches would still be sitting there, each of them touching a wire, each of them doing its job.

She wrote CHANGE on a new square of paper. Then she sat a little longer, watching the touch-me-not, waiting to see the first leaflet open.

**For the parent:** A staircase switch has no 'on' position of its own. Its position means something only together with the other switch, so a label that was true can become false without anyone touching it.

- Ask: Nilofer's label was true in the morning and false in the evening, and nobody touched it. Can you think of something you could say about yourself that could become false because of what someone else does, far away?
- Ask: Is there any word, like 'on', 'tall', 'left' or 'first', that is true of a thing all by itself, with nothing else to compare it with?
- Ask: Shyamala chechi said a lot of switching goes on that no finger does. In the touch-me-not, who or what would you say did the switching?

## Games
### g1 · Lit or Dark? A card game of switch rules (25 min)
- **rules:** Shuffle the 24 cards and put them in a pile face down. Players take turns being the Reader. With 2 players, each is the Reader for 12 cards. With 3 players, each is the Reader for 8 cards. With 4 players, each is the Reader for 6 cards.; The Reader turns the top card up, reads the front aloud, and keeps the back to themselves. Everyone else writes LIT or DARK on a slip of paper and shows it together.; Each player who guesses correctly scores 1 point. A player who also says one sentence of why that agrees with the back scores a bonus point.; The Reader scores 1 point for each guesser who is wrong. The Reader also reads the back aloud, so that everyone hears the reason.; A card that makes everyone disagree goes into a tricky pile. When the main pile is finished, play the tricky pile once as a bonus round in which all points count double.; The game ends when the main pile and the tricky pile are finished. The player with the most points wins. If two players tie, they share the win.; Keep small parts, such as pencils and slips of paper, away from children under 5.
- **Printable cards: 24 circuit cards (front and back):** Two switches are in a row with a bulb. Both are closed. Lit or dark? (back: LIT. In a row, the current passes through both, and both are closed.); Two switches are in a row with a bulb. One is closed and one is open. Lit or dark? (back: DARK. In a row, one open switch breaks the loop.); Two switches are side by side with a bulb. One is open and one is closed. Lit or dark? (back: LIT. Side by side, the current can go through the closed one.); Two switches are side by side with a bulb. Both are open. Lit or dark? (back: DARK. There is no closed path for the current.); A two-way pair has both clips on A. Lit or dark? (back: LIT. The clips are on the same strip, so the loop is complete.); A two-way pair has the first clip on A and the second on B. Lit or dark? (back: DARK. The clips are on different strips, so the loop is broken.); A two-way pair has both clips on B. Lit or dark? (back: LIT. Both clips are on the same strip, whichever one it is.); A two-way pair has the first clip on B and the second on A. Lit or dark? (back: DARK. The two clips do not match.); A bulb is joined through a normally closed button. Nobody presses it. Lit or dark? (back: LIT. A normally closed button is joined when nobody presses it.); A bulb is joined through a normally closed button. Someone presses it. Lit or dark? (back: DARK. Pressing opens the gap.); A bulb is joined through a normally open button. Someone holds it down. Lit or dark? (back: LIT. Pressing closes the gap.); A bulb is joined through a normally open button. Nobody touches it. Lit or dark? (back: DARK. It rests open.); A staircase pair has the light on. You flip the top switch. Lit or dark? (back: DARK. A flip of either switch changes the light.); A staircase pair has the light off. You flip the bottom switch. Lit or dark? (back: LIT. Every flip changes the light.); A staircase pair has the light on. You flip the bottom switch and then the top switch. Lit or dark? (back: LIT. Two flips change the light twice, so it comes back.); Three switches are in a row with a bulb. Two are closed and one is open. Lit or dark? (back: DARK. In a row, all three must be closed.); Three switches are side by side with a bulb. Only one is closed. Lit or dark? (back: LIT. Side by side, one closed switch is enough.); A reed switch is normally open. A magnet is brought close to it. Lit or dark? (back: LIT. The magnet makes the two iron strips touch.); A float switch closes only when a tank is full. The tank is half empty. Lit or dark? (back: DARK. The float is low and the gap is open.); A closed switch is in a row with a normally closed button that nobody presses. Lit or dark? (back: LIT. Both parts of the row are closed.); A closed switch is in a row with a normally closed button that someone presses. Lit or dark? (back: DARK. Pressing opens the button, which breaks the row.); Two branches are side by side. Branch A has two switches in a row, one open and one closed. Branch B has two switches in a row, both closed. Lit or dark? (back: LIT. Branch B is complete, and that is enough.); Two branches are side by side. Branch A has two switches in a row, one open and one closed. Branch B has two switches in a row, one closed and one open. Lit or dark? (back: DARK. Each branch has an open switch, so neither is complete.); A two-way pair is lit. The second clip moves from A to B and then back to A. Lit or dark at the end? (back: LIT. It ends where it began, and the pair matches again.)
- **Printable score sheet: Score sheet, to copy by hand: a row for each Reader, with a column for each player's points:** Row 1. The first Reader. Points for each guesser.; Row 2. The second Reader. Points for each guesser.; Row 3. The third Reader, if there are three or four players. Points for each guesser.; Row 4. The fourth Reader, if there are four players. Points for each guesser.; Total points for each player at the end of the pile.
- **g1s1 (5 min)**  
  *Parent does:* Cut out the 24 cards from the printed sheet. Read the rules together. Check that each card has a question on the front and an answer on the back. Shuffle them into a pile.  
  *Parent says:* Each card describes a switch circuit. Your job is to say if the bulb is lit or dark, and why.  
  *Child mode:* Cut out the cards. Shuffle them. Choose who is the first Reader.
  - Note: Cutting is for the grown-up if the child is under 8. Keep the cards in an envelope after the game.
- **g1s2 (15 min)**  
  *Parent does:* Play through the pile. The Reader reads the front aloud, the others write their guess, and everyone shows their slips together. The Reader reads the back. Score points as the rules say. Put any card that split the room into the tricky pile.  
  *Parent says:* Why did you say lit or dark? Can you say the rule in one sentence?  
  *Child mode:* Take turns being the Reader. Guess and give a reason.
  - Ask: Which rule did you use for the two-way cards? (good: The bulb is lit when the two clips match.; Lit if both clips are on the same strip.)
  - Note: Do not hurry the reasons. A child who can say 'in a row, all must be closed' has the main idea. If you disagree about a card, look at the back and talk it through.
- **g1s3 (5 min)**  
  *Parent does:* Play the tricky pile as the bonus round, with all points counted double. Add up the scores and say who won. Then talk about which kind of card was hardest.  
  *Parent says:* Which cards were hardest? What rule would help you next time?  
  *Child mode:* Play the tricky pile. Add up the points. Who won?
  - Note: Most families find the two-way and the two-branch cards hardest. That is a good sign, because they ask the most thinking.

## Experiments
### e1 · The Staircase Switch Test: can two switches share one light? (45 min)
- **question:** Can two switches share one light, so that either one can turn it on and either one can turn it off?
- **predict:** Before each try, guess whether the bulb will be lit or dark, and say why you think so. Guess first for two switches in a row, then side by side, then for the two-way pair.
- **fair test:** The same two cells, the same bulb and the same paper clips are used every time. Only the way the switches are joined changes, and in each test you change one switch at a time. Try every position twice, because a loose touch can fool you once.
- **safety:** Use only the cells. Never use a wall socket or a wall switch, because mains electricity can kill. Drawing pins are sharp, so a grown-up pushes them into the card. Always keep the bulb in the loop. A lead that joins the two ends of the cells without the bulb gets hot. Keep spare pins and cells away from children under 5. Use AA cells and never coin cells where a child under 5 lives.
- **record:** Fill in the table with your guess and what happened, for every position. Then write one sentence in your own words about the two-way pair. Draw the pair as two cards with a foil strip between them, and mark which positions lit the bulb. This test is about paper switches only. It cannot tell you what is inside a wall switch, because you must never open one. What else would you test?
- **results table:** Joining | Switch 1 | Switch 2 | My guess: lit or dark | What happened
- **s1 (5 min) · grown-up needed**  
  *Parent does:* A grown-up pushes two drawing pins into a card about 2 centimetres apart, so that the clip can reach. Hook one end of a bare paper clip round pin 1, so that the other end can swing onto pin 2. Tape the card flat on a table. Clip one lead from the cells to the bulb holder. Clip a second lead from the bulb holder to pin 1. Clip a third lead from pin 2 back to the cells. Swing the clip onto pin 2.  
  *Parent says:* This card is our first switch. When the paper clip touches the second pin, what do you think will happen to the bulb? Why?  
  *Child mode:* Ask a grown-up to push the pins in. Hook the clip round pin 1. Join the cells, the bulb and the pins with leads. Swing the clip onto pin 2.
  - Ask: What are the three parts of this switch? (good: Two contacts (the pins), a mover (the paper clip) and an insulator to hold them (the card).; The pins touch, the clip moves, and the card keeps it all apart from your hand.)
  - Note: The pins are sharp, so you push them in. If the bulb stays dark, check each lead and press the clip firmly on pin 2. A plastic-coated clip will not work until you scrape the coating off the part that touches the pin. If you use an LED bulb, it lights only one way round, so turn it round before looking for another fault.
- **s2 (5 min)**  
  *Parent does:* Swing the clip on and off pin 2 five times. Watch the bulb each time. If it flickers, rub both pins and the clip with an eraser until they shine, and press the clip down firmly. Then write 'one switch' in the table, with the clip on and off, for each result.  
  *Parent says:* When the clip touches, is the switch open or closed? And when it swings away?  
  *Child mode:* Swing the clip on and off five times. Does the bulb flicker? If it does, shine the pins and the clip with the eraser.
  - Ask: When the bulb is lit, is the switch open or closed? (good: Closed, because the two contacts touch and the loop is complete.; Closed. It is the other way round from a door.)
  - Note: A flicker means a poor touch. Dull metal and a light press let less current through. If the bulb still flickers, tape a small piece of foil round each pin head. Then press the clip on the foil. A closed switch lets the current through, and this is the opposite of a closed door.
- **s3 (6 min)**  
  *Parent does:* Make a second card with the same plain switch. Join the two switches in a row. The current then passes through one switch and then the other on its way to the bulb. Before each try, write your guess in the table. Try both clips on, only the first on, only the second on, and both off.  
  *Parent says:* Before you try, guess. Will the bulb light if only one of the two switches is closed? What about both?  
  *Child mode:* Join two switches one after the other. Guess each position, then try it. Write what you see.
  - Ask: What rule did the row follow? (good: Both clips must be on, or the loop is broken.; A switch that is open anywhere in the row stops the bulb.)
  - Note: Expected result: the bulb lights only when both switches are closed. If a result surprises you, check that each lead is clipped to a pin. Check also that no clip touches the wrong pin.
- **s4 (6 min)**  
  *Parent does:* Now rewire the same two switches side by side. Clip a lead from the cells to pin 1 of card 1. Clip a second lead from pin 1 of card 1 to pin 1 of card 2. Clip a third lead from pin 2 of card 1 to pin 2 of card 2. Clip a fourth lead from pin 2 of card 2 to the bulb. Clip a fifth lead from the bulb back to the cells. Guess each of the four positions and try them. Write the results in the table.  
  *Parent says:* Now the switches are on two separate branches. Guess again. Which positions will light the bulb?  
  *Child mode:* Join the two switches side by side. Guess each position, then try it. Write what you see.
  - Ask: What rule did side by side follow? (good: One closed switch is enough.; The current can use either branch.)
  - Note: Expected result: the bulb lights if either switch is closed, and also if both are. Two leads may clip to the same pin where the branches meet.
- **s5 (4 min)**  
  *Parent does:* Now try the staircase job with each joining. Start with the bulb dark. Switch it on with the first switch, and then switch it off with the second switch. Try it in a row, and then side by side.  
  *Parent says:* Switch the light on at the bottom and off at the top. Can you do it with a row or with side by side? What goes wrong?  
  *Child mode:* Try to switch the bulb on with switch 1 and off with switch 2. Does it work?
  - Note: In a row, closing switch 1 does nothing until switch 2 is closed too. Side by side, the first switch lights the bulb. Opening the second switch changes nothing, because the first is still closed. Neither joining does the job, and this is the puzzle. Let your child struggle for a minute before you go on.
  - Think: What would a switch need to do, so that flipping it always changes the light?
- **s6 (8 min) · grown-up needed**  
  *Parent does:* Make two new cards. On each, a grown-up pushes three pins into a triangle, about 2 centimetres apart. Call the top pin C and the two lower pins A and B. Hook a paper clip round pin C so that it can swing to touch A or B. Lay one foil strip from pin A on card 1 to pin A on card 2. Put each end under a pin head. Lay a second strip between the two B pins in the same way. Keep the strips apart. Then join the cells and the bulb in a loop. The loop runs from pin C on card 1 to pin C on card 2.  
  *Parent says:* This switch never has a gap at its middle. The clip always rests on A or on B. What do you think a switch like this does?  
  *Child mode:* Make two three-pin cards. Join the A pins with one foil strip and the B pins with another. Put the cells and bulb between the C pins.
  - Note: The pins are sharp, so you push them in. Fold each foil strip in three along its length so that it does not tear. If the foil does not hold, use leads instead of foil, which works the same way. The two strips are called travellers. Keep them from touching each other. Do not join the cell's two ends without the bulb in the loop.
- **s7 (8 min)**  
  *Parent does:* Guess and try all four positions of the pair. Card 1 on A and card 2 on A. Card 1 on A and card 2 on B. Card 1 on B and card 2 on B. Card 1 on B and card 2 on A. Write your guess first, then what the bulb did. Then say the rule you found.  
  *Parent says:* Before each try, guess. Is the bulb lit or dark? Then look for a rule that covers all four.  
  *Child mode:* Try all four positions. Guess first, then try. Write what you see. Find the rule.
  - Ask: In which positions is the bulb lit? (good: When both clips are on A, or both are on B.; When the two switches match.)
  - Ask: Look at card 1 alone, with its clip on A. Is the bulb lit or dark? (good: It can be either, because it depends on card 2.; You cannot tell from one switch alone.)
  - Note: Expect the bulb lit on A and A, and on B and B. Expect it dark when the clips rest on different strips. If the bulb is dim, shine the pins and press each clip firmly. Try each position twice.
- **s8 (3 min)**  
  *Parent does:* Now do the staircase job. Start with card 1 on A and card 2 on B, so the bulb is dark. Flip card 1 to B to switch the light on at the bottom. Then flip card 2 to A to switch it off at the top. Then flip card 1 to A and see what happens.  
  *Parent says:* Which way is 'up'? Does a clip pointing at A always mean on?  
  *Child mode:* Switch the light on with card 1 and off with card 2. Then flip card 1 again.
  - Note: Every flip changes the light, whatever the other card is doing. Real staircase switches have three screws for wires and always sit inside a wall, so never open one.
  - Think: If the bottom switch is up and the light is off, what must have happened at the top?

## Activities
### a1 · A clothes-peg switch that works both ways (20 min)
- **record:** Draw the peg at rest and the peg squeezed. Write 'open' or 'closed' beside each, and say whether the peg is normally open or normally closed.
- **a1s1 (6 min)**  
  *Parent does:* Wrap foil round the tip of each jaw of the peg. Tape it on the outside, so the shiny sides meet when the peg is closed. Clip a lead to the foil on each jaw. Join the leads to the bulb and the cells in one loop.  
  *Parent says:* When the peg rests with its jaws closed, do you think the bulb will be lit? Guess first.  
  *Child mode:* Wrap foil on the jaws. Clip leads to them. Join the cells and the bulb.
  - Note: If the bulb stays dark, press the jaws together firmly or flatten the foil so that two shiny faces meet.
- **a1s2 (6 min)**  
  *Parent does:* Let the peg rest. Is the bulb lit? Now squeeze the peg open. What happens? Then let go. Say whether the peg is normally open or normally closed.  
  *Parent says:* A switch that is joined when nobody touches it is called normally closed. Which is this one?  
  *Child mode:* Let the peg rest. Squeeze it. Let go. Watch the bulb each time.
  - Ask: Is the peg normally open or normally closed? (good: Normally closed, because it is joined when nobody squeezes it.; Closed at rest, and squeezing opens it.)
  - Note: Expected result: lit at rest, dark when squeezed. The spring in the peg holds the contacts together. This is a normally closed switch, like the button for a fridge light.
- **a1s3 (8 min)**  
  *Parent does:* Slide a strip of card between the closed jaws. The bulb should go dark. Now pull out the card. What happens? Then think where a switch like this would be useful. One example is a bag that rings an alarm when the card is pulled out.  
  *Parent says:* Why does the bulb go dark when the card goes in, and light when it comes out?  
  *Child mode:* Slide the card in. Pull it out. Watch the bulb. Where could a switch like this be useful?
  - Note: Card is an insulator and it keeps the foil apart. Pulling it out lets the spring close the contacts. The peg with card is now a normally open switch that closes when a person pulls the card.
  - Think: Which would you use for an alarm on a bag, a normally open or a normally closed switch, and why?
### a2 · A tilt switch from a foil ball (20 min)
- **record:** Write how far you tipped the box when the bulb lit. Draw the box with the ball resting on the strips.
- **a2s1 (8 min)**  
  *Parent does:* Tape two strips of foil across one end of the box floor, about 1 centimetre apart. Let each end stick out over the edge. Squeeze a ball of foil, about as big as a large marble, as hard as you can. Put it in the box. Clip a lead to the end of each strip and join them to the bulb and the cells.  
  *Parent says:* When the ball rolls onto both strips, what do you think it will do to the circuit?  
  *Child mode:* Tape two foil strips in the box. Squeeze a foil ball. Clip a lead to each strip.
  - Note: If the ball does not touch both strips at once, move the strips 1 centimetre closer or squeeze a bigger ball. Keep the cells and bulb outside the box.
- **a2s2 (7 min)**  
  *Parent does:* Tilt the box so the ball rolls away from the strips and the bulb is dark. Then tilt it back so the ball rolls onto both strips. What happens? Find how far you must tip the box before the bulb lights. Try it three times.  
  *Parent says:* What is the mover in this switch? What closes the gap?  
  *Child mode:* Tilt the box one way and the other. When does the bulb light?
  - Ask: What makes this switch close? (good: The ball rolling onto both strips when the box tips.; A tilt, and not a finger.)
  - Note: The ball is the mover and the strips are the contacts. If the bulb flickers, shake the box gently to settle the ball. Nobody pressed anything, and the tilt closed the gap.
- **a2s3 (5 min)**  
  *Parent does:* Name two real things that might use a switch like this, and say what each one would do when tipped. Then think of one that should switch off when tipped, such as a lamp that goes off if it falls over.  
  *Parent says:* Where would a tilt switch be useful? What should happen when something tips over?  
  *Child mode:* Think of one thing that should switch on when tipped. Think of one that should switch off.
  - Note: Real tilt switches are inside some heaters and lamps, so that they switch off if they fall over. Any answer that links a tip to a change is fine.
  - Think: If a lamp falls over, should its tilt switch be normally open or normally closed?
### a3 · Switch patterns: how many messages can a row of cups make? (20 min)
- **record:** Write a table with the number of cups and the number of patterns. Add the rule you found, and write one message in cup patterns.
- **a3s1 (7 min)**  
  *Parent does:* Put out one cup. It can be up or upside down, so it makes 2 patterns. Add a second cup. List every pattern of the two cups on paper, with U for up and D for upside down. Then do three cups.  
  *Parent says:* How many patterns do you think three cups will make? Guess first, then list them all.  
  *Child mode:* Line up two cups. Write every pattern. Then do three cups. Count the patterns.
  - Note: Two cups make 4 patterns and three cups make 8. Let your child find the order by themselves, for example by holding the first cup still and trying both of the next.
- **a3s2 (5 min)**  
  *Parent does:* Look at your counts: 2, 4, 8. What happens each time you add a cup? Use the rule to say how many patterns four cups and five cups make. Then check the four-cup number by listing the patterns.  
  *Parent says:* What happens to the number of patterns each time you add one cup?  
  *Child mode:* Find the rule. Say how many patterns four cups and five cups make.
  - Ask: How many patterns do five cups make? (good: 32, because each new cup doubles the count: 2, 4, 8, 16, 32.; 32. Double four times.)
  - Note: Each extra cup doubles the count, so four cups make 16 and five cups make 32. Eight switches make 256 patterns, enough for every key on a keyboard.
- **a3s3 (8 min)**  
  *Parent does:* Agree a code with a friend or a grown-up. The letter A is up-up-up-up-up, B is up-up-up-up-down, then the next letter for each next pattern. Make a pattern of five cups for the first letter of your name. Ask the other person to read it. Then swap.  
  *Parent says:* How can five switches say a whole letter?  
  *Child mode:* Agree a code. Make a pattern for one letter. Ask someone to read it.
  - Note: Five cups can hold 32 patterns, which is enough for the letters of the English alphabet. The pattern means nothing without the code, so someone who knows the code must read it.
  - Think: Is the letter in the cups, or does it need someone who can read the pattern?

## Projects
### p1 · The switch hunt: what moves each switch in your home? (65 min, 3 days)
- **record:** Make a table with the name of each switch, a drawing, what moves it, and whether it is normally open or normally closed. Write which ones you could not test and why.
- **schedule:** day 1: Walk round your home and draw 10 switches or buttons you can see. Do not open any of them. (20 min); day 2: Press the safe ones that use cells, such as a torch, a toy and a remote. Then sort all 10 by what moves them. (20 min); day 3: Sort them again into normally open and normally closed, and pick one to redesign. (25 min)
- **p1s1 (20 min)**  
  *Parent does:* Walk round your home with a pencil and paper. Draw 10 switches or buttons that you can see and name each one. Include the ones on a doorbell, a fan regulator, a torch, a remote, a fridge door, a lift button or a gate. Look and draw only. Never open a wall switch or put anything into a socket.  
  *Parent says:* A switch is a place where a gap can be closed or opened. How many can you find in your home?  
  *Child mode:* Find 10 switches or buttons. Draw each one. Look, but never open a wall switch.
  - Note: Let your child point at them from a step away and draw them. Include things that switch by themselves, such as a fridge, an iron or a water tank pump if you know it.
  - Wait: Come back to this on day 2
- **p1s2 (20 min)**  
  *Parent does:* Press the safe ones that run on cells, such as a torch, a toy and a remote. For the rest, ask a grown-up what moves each one. Write for each switch what moves it: a finger, a door, a tilt, water, heat, light or a magnet. Check the fridge door button with a finger, taking care not to touch anything else inside.  
  *Parent says:* What moves the switch in each case? Does the mover always have to be a finger?  
  *Child mode:* Press the safe switches. Write down what moves each switch.
  - Note: A fridge door button, an iron and a tank pump switch are moved by something other than a finger. Do not open any switch.
  - Wait: Come back to this on day 3
- **p1s3 (25 min)**  
  *Parent does:* Sort your 10 switches into normally open (a gap until pressed) and normally closed (joined until pressed). Pick one switch that you think could be better and draw a new design. Say what moves it, what it rests as, and why.  
  *Parent says:* Which of your switches are open when nobody touches them? Which are closed?  
  *Child mode:* Sort your 10 switches into normally open and normally closed. Then redesign one.
  - Note: Ask: what should happen if nobody presses it? That is the question designers use. A fridge-light button is normally closed. A doorbell is normally open.
  - Think: Which of the switches in your home would you most like to improve, and how?

## Challenges
### ch1 · A tank-full alarm: light a bulb when water reaches the line (40 min)
- **problem:** Build a float switch that lights a bulb when water in a plastic tub rises to a line. The bulb stays dark below the line. There is more than one good way to do it.
- **your turn:** Build your own float switch from things at home. What did you change to make it work every time? What would a water tank on a roof need that your tub does not?
- **constraints:** Use only the cells. Keep the cells, the bulb and the leads dry and above the water.; The switch must close when the water reaches the line you draw, and open again when the water falls.; Test it at least three times, filling and emptying the tub.; Water must never be the thing that carries the current. The contacts must be metal.
- **general:** A float with a straw upright on it, whose top lifts a foil flap onto a contact.; A foil patch on top of the float that rises against two foil strips fixed above the tub.; A float on a card lever with a foil tip that touches a fixed contact when the lever tips.
- **creative:** A float that pulls a clothes-peg switch closed as it rises, by a thread that runs over a pencil.; A switch that lights when the water is low, using a normally closed contact that the float's weight opens.; Two floats, one for low and one for high, wired so that a bulb lights between the lines.
- **ch1s1 (8 min)**  
  *Parent does:* Draw a line near the top of the tub. Make a float from a cap or a cork. Join the cells and the bulb to two foil contacts that sit above the water. Fill the tub slowly and see what happens when the float rises. Keep the cells dry and at a distance from the water.  
  *Parent says:* How can a rising float close a gap? What must touch what?  
  *Child mode:* Draw a line in the tub. Make a float. Join the contacts to the cells and the bulb.
  - Note: Water and metal contacts at 3 volts are safe, but keep the cells and leads dry to protect the bulb. A towel and a tray under the tub help.
- **ch1s2 (10 min)**  
  *Parent does:* Try the usual solutions. Stand a straw upright on the float so that its top pushes a foil flap up against a second foil patch. Or tape a foil patch on the top of the float so that it lifts against two foil strips above it. Test each one three times.  
  *Parent says:* Which way closes the gap at the line, and not before or after?  
  *Child mode:* Try the straw. Try a patch on top of the float. Fill and empty three times each.
  - Note: Both ways make the float the mover. Tune the gap by taping a thin card to raise or lower the contacts.
- **ch1s3 (10 min)**  
  *Parent does:* Try something unusual. Let the float lift a paper lever that swings a foil flag onto the contact. Or hang the float on a string that pulls a peg switch open or closed. Or make the bulb light when the water drops, using a normally closed arrangement. Test one of them.  
  *Parent says:* Could your float switch work the other way round, lighting the bulb when the water is low?  
  *Child mode:* Try one unusual design. Does it work at the line?
  - Note: A switch that lights when water is low suits a tank that is running dry. It needs a normally closed contact that the float's weight opens. There is no one right answer.
- **ch1s4 (12 min)**  
  *Parent does:* Design your own. Draw your float switch with arrows showing what moves, and test it. Then compare your design with another person's and say what each does well.  
  *Parent says:* What would you change if the water were salty or muddy?  
  *Child mode:* Draw and test your own design. Compare it with someone else's.
  - Note: Muddy or salty water can carry a little current between bare metal. Keeping the contacts well above the water avoids this.
  - Think: Does your switch decide anything, or does the water do all the deciding?

## Worksheets
### Switches, contacts and the two ways to rest (core) (core, 15 questions)
1. (mcq) A bell rings only while a button is held down. Is the button normally open or normally closed?  
   Options: Normally closed / Normally open / Neither, because it has no gap  
   **Answer:** Normally open. *Why:* Normally open means a gap until pressed. The bell rings only while the press closes the gap. Normally closed would ring until you pressed.
2. (fill) A closed switch makes the loop ____ (complete or broken).  
   **Answer:** ['complete']. *Why:* The contacts touch, so the current has a whole path.
3. (truefalse) An open switch means the light is on.  
   **Answer:** False. *Why:* False. Open means a gap. The current cannot cross it, so the light is off.
4. (match) Match each part of a hand-made switch to its job.  
   **Answer:** the two contacts → the metal pieces that touch; the mover → swings the contacts together or apart; the insulating body → keeps current away from your hand; the spring → holds the mover where it rests. *Why:* Each part has one job. The body is an insulator, and the other three are what close and open the gap.
5. (sort) Sort each button by how it rests.  
   **Answer:** a doorbell button → Normally open; the button for a fridge light → Normally closed; a key on a keyboard → Normally open; a burglar alarm loop of wire → Normally closed; a car's door-light button → Normally closed. *Why:* A normally open button rests with a gap and closes when pressed. A normally closed button rests joined and opens when pressed.
6. (order) Put these in order from the fewest patterns to the most.  
   **Answer:** ['One switch', 'Two switches', 'Three switches', 'Four switches']. *Why:* Each extra switch doubles the count of patterns: 2, 4, 8 and 16.
7. (write) A friend's torch flickers. She says the cells must be flat. Give one other cause and one thing to try first.  
   **Answer:** A loose or dull contact is another cause. Try shining the contacts with an eraser and pressing the cap on firmly.. *Why:* A strong answer names the touch between the contacts and a way to improve it before changing cells.
8. (draw) Draw two switches in a row with a cell and a bulb. Mark the path of the current when both are closed.  
   **Answer:** A loop of cell, switch, switch and bulb, with arrows all the way round, and both switches drawn closed.. *Why:* In a row, the current passes through each switch one after the other, so both must be closed.
9. (mcq) Out of the four positions of two switches side by side, how many light the bulb?  
   Options: 1 / 2 / 3 / 4  
   **Answer:** 3. *Why:* Side by side, the bulb lights if either switch is closed. Only the position with both open leaves it dark.
10. (perspective) Should a door alarm use a normally open or a normally closed switch?  
   **Answer:** Answers vary. A strong answer notices that the closed loop catches a cut wire but costs current. The open one saves current, but a cut wire goes unnoticed.. *Why:* Both are real trade-offs. Each gains one thing and loses another, and neither is wrong.
11. (truefalse) A switch always needs a finger to work.  
   **Answer:** False. *Why:* False. A float, a tilt, heat, light and a magnet can all move the contacts.
12. (mcq) A float switch in a tank is moved by what?  
   Options: The rising water / A finger / The weight of the pump  
   **Answer:** The rising water. *Why:* A float rises with the water and closes the contacts at the right level. Nobody has to press anything.
13. (count) A staircase has two switches. Each can be up or down. How many positions do the two make in all?  
   **Answer:** 4. *Why:* Two switches with two states each give 2 x 2 = 4 positions.
14. (fill) A switch that has a gap until it is pressed is called normally ____.  
   **Answer:** ['open']. *Why:* Open means a gap, and the press closes it.
15. (odd) Which is the odd one out and why? A doorbell, a torch button, a fridge-light button, a keyboard key.  
   **Answer:** The fridge-light button, because it rests closed. The other three rest open.. *Why:* A fridge-light button is pressed by the door as it shuts, which opens it and turns the light off.
### Rows, pairs and tiny switches (stretch) (stretch, 15 questions)
1. (mcq) A lift moves only if the door is shut and a floor button has been pressed. Which logic rule is this?  
   Options: And / Or / Not  
   **Answer:** And. *Why:* And needs both to be true. Two switches in a row make an and rule.
2. (fill) Eight switches can make ____ different patterns.  
   **Answer:** ['256']. *Why:* 2 x 2 x 2 x 2 x 2 x 2 x 2 x 2 = 256.
3. (truefalse) In a two-way pair, the position of one switch alone tells you whether the light is on.  
   **Answer:** False. *Why:* False. The light is on when the two switches match, so you need to know both.
4. (mcq) The staircase light is on. Flip the top switch, then the bottom, then the top. Is it on or off?  
   Options: On / Off / It depends on which way the switches began  
   **Answer:** Off. *Why:* Each flip changes the light. Three flips leave it changed from how it began, so on becomes off.
5. (match) Match each switch to what moves it.  
   **Answer:** a float switch → rising water; a reed switch → a magnet nearby; a thermostat → heat; a tilt switch → tipping over. *Why:* Each mover is something that can push or pull the contacts together.
6. (order) Put these in order from the slowest at switching to the fastest.  
   **Answer:** ['A finger flipping a wall switch', 'A relay', 'A transistor in a phone chip']. *Why:* A finger takes a moment. A relay swings in a few thousandths of a second. A transistor has nothing to swing.
7. (sort) Sort each switch by what moves it.  
   **Answer:** a relay in a fridge → Moved by electricity; a doorbell button → Moved by something else; a transistor in a phone chip → Moved by electricity; a float in a tank → Moved by something else; a relay for a car horn → Moved by electricity. *Why:* A relay and a transistor are worked by a small current or voltage. A button and a float are moved by a finger and by water.
8. (write) A friend says a transistor is only a tiny relay. Say one thing that is the same and one that is different.  
   **Answer:** The same: both use a small signal to switch a bigger current. Different: a relay moves a strip and a transistor has no moving part.. *Why:* A strong answer names both a shared job and the difference in moving parts.
9. (draw) Draw a two-way pair on a staircase with two switches and two traveller wires. Mark one position that lights the bulb.  
   **Answer:** Two cards with three pins and a clip each, two foil strips between them, and a bulb lit when the clips match.. *Why:* A drawing shows what is hidden in the wall. The bulb lights when the clips match.
10. (perspective) A phone screen is dimmed to half. Is it half on?  
   **Answer:** Answers vary. A strong answer says both are true at different levels, and that what we see is the average of the on and off.. *Why:* The lamp does one thing and the eye does another, and the same screen can be described both ways.
11. (mcq) How many patterns can four switches make?  
   Options: 8 / 12 / 32 / 16  
   **Answer:** 16. *Why:* Each extra switch doubles the count: 2, 4, 8, 16.
12. (truefalse) A relay lets a small current control a large one.  
   **Answer:** True. *Why:* True. The small current only works the electromagnet. The large current flows through the contacts it closes.
13. (count) Ten switches make 1,024 patterns. How many patterns do twelve switches make?  
   **Answer:** 4096. *Why:* Each extra switch doubles the count. So 1,024 x 2 = 2,048 for eleven, and 2,048 x 2 = 4,096 for twelve.
14. (fill) An ion channel in a cell's skin is either open or ____.  
   **Answer:** ['closed']. *Why:* Like a switch, it lets ions through when open and stops them when closed.
15. (mcq) A buzzer is joined to three switches side by side. Two are open. Can the buzzer sound?  
   Options: No, because two are open / Only if all three are closed / Yes, if the third is closed  
   **Answer:** Yes, if the third is closed. *Why:* Side by side, one closed switch is enough, whatever the other two are doing.
### Counting, logic and open questions (challenge) (challenge, 15 questions)
1. (mcq) Three switches in a row sit side by side with a fourth switch. Of the 16 positions, how many light the bulb?  
   Options: 8 / 9 / 11 / 12  
   **Answer:** 9. *Why:* If the fourth is closed, the bulb lights whatever the row does, which gives 8 positions. If the fourth is open, only the position with all three closed lights it, which gives 1 more. 8 + 1 = 9.
2. (truefalse) A two-way pair that lights when the switches match follows the same rule as 'and'.  
   **Answer:** False. *Why:* False. 'And' lights only when both are closed. The pair is lit when both are closed or both are open.
3. (write) Explain why every flip of a switch in a two-way pair changes the light.  
   **Answer:** A flip changes one switch, so a match becomes a mismatch, and a mismatch becomes a match. The light shows whether they match.. *Why:* A strong answer uses the rule that the bulb is lit when the two switches match.
4. (fill) Seven switches in a row make ____ patterns.  
   **Answer:** ['128']. *Why:* Each extra switch doubles: 2, 4, 8, 16, 32, 64, 128.
5. (match) Match each logic rule to a circuit.  
   **Answer:** and → two switches in a row; or → two switches side by side; not → a normally closed button. *Why:* In a row, both must be closed. Side by side, either will do. A normally closed button is on until it is pressed.
6. (mcq) A fan regulator slows a fan by passing current for part of each moment. What does it do to the current?  
   Options: Makes it flow backwards / Keeps it half-strength all the time / Switches it on and off very quickly  
   **Answer:** Switches it on and off very quickly. *Why:* Many modern regulators work like a very fast switch. Through the fan the share of time on decides the speed.
7. (order) Put these in order of what happens when a relay closes.  
   **Answer:** ['A small current flows in the coil', 'The coil becomes a magnet', 'The magnet pulls an iron strip', 'The contacts close and the large circuit works']. *Why:* Each step causes the next. The small current makes the magnet, and the magnet moves the strip that closes the second circuit.
8. (odd) Which is the odd one out and why? A relay, a transistor, an ion channel, a paper-clip switch.  
   **Answer:** The paper-clip switch, because it is the only one moved by a finger. The others are worked by a small current, a small voltage or a signal in a cell.. *Why:* Each of these four opens and closes, but only one is moved by a hand.
9. (perspective) A biologist watches a gene in one cell. Is the gene simply on or off?  
   **Answer:** Answers vary. A strong answer says the switch picture helps for many cells, while single cells show bursts. It may suggest watching one cell for a long time.. *Why:* Neither is simply wrong. The picture depends on how closely you look.
10. (write) Name one thing in your home that makes a choice with only on and off signals. What question does it answer?  
   **Answer:** Any real example, such as a fridge deciding whether it is cold enough, or an iron deciding whether it is hot enough. The question is the yes-or-no it checks.. *Why:* A strong answer names the sensor, the switch and the question that the two answer together.
11. (draw) Draw a table of the four positions of a two-way pair. Mark the lit ones with a star.  
   **Answer:** A table with A-A, A-B, B-B and B-A, with stars on A-A and B-B only.. *Why:* The stars mark the matching positions, because the pair is lit when the two switches match.
12. (mcq) A chip checks a switch a million times each second and has no debouncing. You press once. What might it do?  
   Options: Count several presses / Count no presses / Count exactly one press  
   **Answer:** Count several presses. *Why:* Contacts bounce for a few thousandths of a second. A fast chip sees each bounce as a press, unless it waits briefly.
13. (truefalse) A dimmed lamp that looks half bright is a lamp sitting half-way between on and off.  
   **Answer:** False. *Why:* False. Many such lamps flash fully on and fully off very quickly, and your eyes add the flashes together.
14. (count) A switch bounces for 3 thousandths of a second. A chip checks 1,000,000 times each second. How many checks fall in the bounce?  
   **Answer:** 3000. *Why:* 1,000,000 checks each second means 1,000 checks in each thousandth of a second. So 3 thousandths holds 3 x 1,000 = 3,000 checks.
15. (write) Write one question about switches that nobody can answer yet. Say how to start testing it.  
   **Answer:** An honest open question, such as how small a switch can be made. A first test, such as building a smaller one or watching a single channel.. *Why:* A strong answer asks a real open question and suggests a first test.

## Videos
- **How a staircase two-way switch is wired** (, 5 min) id `to find`: To see the three-wire switch and the two travellers drawn as a diagram, after you have built the paper version. *Check:* Video id not yet found. Search for a short animated explanation of two-way switches. Preview it first and skip any part that opens a real wall switch.
- **How a transistor works** (, 8 min) id `to find`: To see how a small voltage on one part of a transistor lets current through the rest, with nothing moving. *Check:* Video id not yet found. Search for a short animated explanation of how a transistor works. Preview it and check that it uses the word switch.
- **Ion channels opening and closing in a cell** (, 4 min) id `to find`: To see the gates in a cell's skin open and close as a nerve signal runs along. *Check:* Video id not yet found. Search for a short animation of ion channels and a nerve signal. Preview it first, as some are made for older students.

## Quiz
1. (mcq) A torch is glowing in your hand. What is true of its switch?  
   Options: It is open, because the light is on / It is closed, because the loop is complete / It has no gap, so it is not a switch  
   **Answer:** It is closed, because the loop is complete. *Why:* A closed switch has its contacts touching, so the loop is complete and the current flows. If you chose open, you may be thinking of a door, which stops people when it is closed. Look at the gap inside the torch next time.
2. (mcq) A friend unscrews a bulb a little in its holder and the light goes out. What have they made?  
   Options: A smaller bulb / A closed switch / A stronger push in the loop / A gap, so the holder worked as an open switch  
   **Answer:** A gap, so the holder worked as an open switch. *Why:* Unscrewing breaks the touch, so the loop has a gap. Any gap you can make and unmake on purpose works as a switch. Try it with a torch cap.
3. (mcq) A paper-clip switch will not light the bulb. The clip has a coloured plastic coat. What is wrong?  
   Options: The coat is an insulator, so no current passes where it touches / The clip is too long / Plastic uses up the push of the cells / The pins are made of metal  
   **Answer:** The coat is an insulator, so no current passes where it touches. *Why:* Plastic does not let current through. Scrape the coat off the part that touches the pin. The clip is then a conductor again.
4. (mcq) In a hand-made switch, which part keeps the current away from a person's hand?  
   Options: The paper clip / The drawing pins / The card or plastic body / The leads  
   **Answer:** The card or plastic body. *Why:* The body of the switch is an insulator, so your finger touches only the insulator. The clip, pins and leads are metal and carry current.
5. (mcq) A torch has new cells but lights only when shaken. Which is the most likely cause?  
   Options: The cells are too strong / The bulb is too bright / The switch is normally open / A loose or tarnished contact / The leads are the wrong colour  
   **Answer:** A loose or tarnished contact. *Why:* Shaking makes a loose touch connect for a moment. The fault is in the touch. Clean the contacts and press them firmly with a spring.
6. (mcq) A wall plug at home feels hot and crackles. What should you do?  
   Options: Stay away and tell a grown-up at once / Press it in harder / Rub its pins with an eraser / Pull it out with a wet hand  
   **Answer:** Stay away and tell a grown-up at once. *Why:* A bad contact in a mains plug can start a fire or give a shock. Never touch it or try to mend it. Tell a grown-up and they can switch it off at the board.
7. (mcq) A mixer starts only when its jar is locked and its knob is turned. How are its two switches joined?  
   Options: Side by side / As a two-way pair / In a row  
   **Answer:** In a row. *Why:* In a row, both must be closed. Side by side would start the mixer with the jar unlocked, which is unsafe.
8. (mcq) A school has bell buttons in three rooms, and any one rings the same bell. How are they joined?  
   Options: In a row / Side by side / As a two-way pair  
   **Answer:** Side by side. *Why:* Side by side, one closed switch is enough. In a row, all three buttons would have to be held at once.
9. (mcq) Morning: the bottom staircase switch is up and the light is on. Evening: it is up and the light is off. What is the best explanation?  
   Options: Someone flipped the top switch in between / The bottom switch is broken / Up always means off in the evening  
   **Answer:** Someone flipped the top switch in between. *Why:* In a two-way pair the light shows whether the switches match, so one switch alone does not say. Flipping the top one changed the match.
10. (mcq) A two-way pair is dark. You flip one of the switches once. What happens?  
   Options: Nothing changes / The bulb lights only after you flip the other one too / The bulb lights  
   **Answer:** The bulb lights. *Why:* A flip of either switch always changes the light. The switches did not match before the flip and they match now.
11. (mcq) In a relay, what takes the place of a finger?  
   Options: A bigger cell / An electromagnet that pulls the contacts together / A magnet that never changes  
   **Answer:** An electromagnet that pulls the contacts together. *Why:* A small current in a coil turns an iron core into a magnet for as long as the current flows. The magnet pulls a strip and closes a second circuit.
12. (mcq) Why can a transistor switch billions of times a second when a relay cannot?  
   Options: It uses a larger cell / It is always half open / It is made of iron / Nothing in it has to swing  
   **Answer:** Nothing in it has to swing. *Why:* A relay has a strip that must move, so it is slow and it wears out. A transistor is changed by a small voltage and has no moving part.
13. (mcq) A skin cell and a nerve cell carry the same genes. Why do they behave so differently?  
   Options: Each uses a different set of the genes / They carry different genes / One of them has no genes / They both use all genes equally  
   **Answer:** Each uses a different set of the genes. *Why:* Nearly every cell in a body has the same full set of genes. A cell makes what it needs by switching some genes on and leaving others off.
14. (mcq) Which of these is still an open question among scientists?  
   Options: Whether a relay uses an electromagnet / Whether two switches in a row both need to be closed / Whether nature is yes-or-no at its smallest size  
   **Answer:** Whether nature is yes-or-no at its smallest size. *Why:* Relays and rows of switches are well understood. Whether the deepest level of nature is made of yes-or-no answers is not known, and some think it is smooth.

## Applications
- Many kitchen mixer-grinders will not spin until the jar is locked. The jar lock and the knob are two switches in a row, so a loose jar cannot be spun by mistake.
- Overhead tanks in flats have a float switch. It starts the pump when the water is low and stops it when the tank is full, so no one has to climb up and look.
- A lift follows a rule built from switches. The door, the floor button and the weight sensor each work one.
- A car horn button carries a small current. That current works a relay. The relay switches the large current the horn needs, so thin wires can be used inside the cabin.
- The chip in a phone holds several billion transistors, each a tiny switch. Together they store numbers, words, songs and photographs as long rows of off and on.
- Many door alarms use a reed switch in the frame and a magnet in the door. Opening the door moves the magnet away, and the alarm switches on or off by that change.

## Spotted around us
- Open and close a fridge door slowly and watch the light. Find the small button in the door frame and press it with a finger. Notice that the light goes out when the button is pressed, because that button rests closed.
- Look at a doorbell or a lift button. Listen for the click when you press. Notice that the bell or the light works only while you hold the button down, because the button rests open.
- Next to an overhead water tank in a block of flats, ask a grown-up where the float is. Notice that the pump stops when the water is high and starts again when it falls.
- At a big bus stand or railway platform, look for lamps that switch on at dusk by themselves. Notice that a lamp can come on a little earlier on a cloudy evening.
- Look at an electric iron or a rice cooker with a light that comes on and goes off. Notice the click as it switches. A bent strip of two metals inside opens the contacts when it is hot enough.
- On a staircase in a block of flats, find the switch at the bottom and the switch at the top. Flip each in turn and notice that neither is marked on or off.

## Open questions
- **Is nature made of yes-or-no steps at the smallest size, or is it smooth?** The tested laws of physics describe smooth fields in smooth space and time. Some ideas for joining gravity with quantum physics suggest that space may come in tiny steps. No experiment has yet been able to look at sizes small enough to tell.
- **How small can a working switch be made?** Transistor parts are now only a few dozen atoms across. Researchers have made switches from single molecules and even single atoms in the laboratory. Nobody knows yet whether these can be built by the billion, or what will limit them first: leaking current, heat or cost.
- **How does a cell combine thousands of noisy, flickering switches into a steady choice?** One channel or one gene behaves partly by chance. Yet a touch-me-not folds reliably and an embryo grows the right parts in the right places. Biologists can describe some of the circuits involved. They do not have a full account of how reliability comes out of the noise.
- **Is a nerve cell's signal the whole of how a brain handles information?** The all-or-nothing signal along a nerve fibre is well measured. But chemicals around the cells, the cells' own branches and other kinds of brain cell also shape what happens. How much of thinking these carry is not agreed.

## Questions to ask kids
- Look at a switch in your home. What do you think is moving inside it when you press it?
- Think of one thing that switches itself on or off. What does it sense, and what happens next?
- If you could make one switch that did something new, what would it sense?
- Why do you think staircase switches are not marked on and off?

## Jokes
- How many switches does it take to light a staircase? *Two. One to turn the light on and one for someone to argue about which way is up.*
- What goes up and down but never moves, with a switch at each end? *A staircase.*
- Why is the electrician so good at making friends? *She is always making connections and never leaves anyone open.*
- I once tried to catch the fridge light switching off. *I am still trying. The door keeps closing first.*
- There are 10 kinds of people in the world. *Those who understand binary and those who do not. In binary, 10 means two.*
- Why did the electrician stay up all night studying? *She wanted to be a bright spark.*
- Why would the two-way switch not give anyone directions? *It only ever says 'left road or right road', and never 'on'.*
- What kind of exam can a row of switches pass? *A true or false one. They are always either on or off.*

## Connected maths
- A keyboard has 100 keys. Each key needs its own pattern of switches, up or down. What is the fewest switches that give every key its own pattern? **7 switches.**. 6 switches make 2 x 2 x 2 x 2 x 2 x 2 = 64 patterns, which is too few for 100 keys. 7 switches make 128 patterns, which is enough. (queues `math.number-sense.powers-and-roots.L4`)
- A two-way pair lights a bulb. Now add a normally closed button in a row with the pair. Out of the four positions of the pair, how many light the bulb when the button is not pressed? How many light it when the button is pressed? **Lit in 2 positions when the button is not pressed, and in 0 positions when it is pressed.**. The pair is lit when the switches match, which is 2 of the 4 positions. The button in a row is closed when not pressed, so nothing changes, and 2 positions light the bulb. When pressed, the button opens the row, so no position lights the bulb. (queues `math.logic.true-false.L4`)

## Song
One Path or Many Paths (sci.electricity.L4): Topic-level song

## Links

## Things to buy
- [4 AA cells and a holder for 2 cells with leads](https://www.amazon.in/s?k=AA+battery+holder+2+cell+with+leads) (tool): To power the circuits. AA cells cost about Rs 10 to 20 each. A holder with leads costs about Rs 20 to 40. Used in e1, a1, a2, ch1. Use 2 AA cells taped end to end with a lead taped to each end. Keep to AA or AAA cells. A coin cell is dangerous if a small child swallows it.
- [2 torch bulbs of 2.5 to 3.8 volts with holders](https://www.amazon.in/s?k=torch+bulb+holder+3.8v) (tool): To show when the loop is complete. Bulbs and holders cost about Rs 10 to 30 each at an electronics shop. Used in e1, a1, a2, ch1. Take the bulb from an old torch and hold its two contacts with leads. Or use a 3 volt LED torch bulb. A loose LED from a pack can burn out on 3 volts and needs a grown-up to add a resistor.
- [A set of 10 leads with crocodile clips](https://www.amazon.in/s?k=alligator+clip+leads+set) (tool): To join cells, bulbs and switches without twisting wire. A set costs about Rs 60 to 120. Used in e1, a1, a2, ch1. Ask a grown-up to strip about 1 centimetre of plastic from the ends of short wires. Press the ends under tape.
- [A box of drawing pins](https://www.amazon.in/s?k=drawing+pins) (supply): To make the contacts in the paper-clip switches. A box costs about Rs 20 to 40 at a stationery shop. Used in e1. Use foil pads taped to the card, with a foil-wrapped clothes peg or a folded strip of foil as the mover. Keep pins away from children under 5.
- [A roll of kitchen foil](https://www.amazon.in/s?k=aluminium+foil+roll) (supply): For the foil strips, the foil ball and the peg switch. A small roll costs about Rs 40 to 100. Used in e1, a1, a2, ch1. Use the foil from the inside of a sweet or biscuit wrapper, or the foil lid of a curd cup.
- [A roll of masking tape](https://www.amazon.in/s?k=masking+tape) (supply): To fix cards and foil to the table. A roll costs about Rs 20 to 50. Used in e1, a1, a2, ch1. Use cellophane tape or a few dabs of cooked rice paste.
- [A pack of 5 paper cups](https://www.amazon.in/s?k=paper+cups) (supply): For the pattern game of up and down cups. A pack costs about Rs 20 to 40. Used in a3. Use five steel bowls or small plastic tumblers from the kitchen.
- [Printing for the game cards and the worksheets](https://www.amazon.in/s?k=printer+paper+a4) (print): To print the 24 game cards and the score sheet on card or paper. A page costs about Rs 2 to 5 at any print shop. Used in g1, ws-core, ws-stretch, ws-challenge. Copy the cards by hand on small pieces of paper, with the question on one side and the answer on the other.

## Warm-up
- What do we call the two metal pieces in a switch that touch? → Contacts.
- Name one conductor and one insulator that you used in this lesson. → Conductors: a paper clip or foil. Insulators: card or plastic.
- What do we call a switch that is moved by water rising? → A float switch.
- How many patterns can two switches make? → 4.
- Which tiny switch has no moving parts? → A transistor.
- What does 'closed' mean for a switch? → The contacts touch and the current can pass.

## Plan
- Start options: e1, story, big_questions, cards, g1, ch1
- Default order: intro → e1 → summary → terms → explanations → story → a1 → g1 → how_we_found_out → agreed → challenging → ch1 → big_questions → open_questions → roots → quiz → a2 → a3 → p1 → ws-core → ws-stretch → ws-challenge
- Core: e1, a1, g1

## Sources
- DeepKids principles: many views, no false simplifying, living beings and the molecules that do life's work are never 'it', thinking as a basic process of sensing and switching.
- George Boole, 'An Investigation of the Laws of Thought', 1854.
- Claude Shannon, 'A Symbolic Analysis of Relay and Switching Circuits', master's thesis, Massachusetts Institute of Technology, 1937.
- Erwin Neher and Bert Sakmann, 'Single-channel currents recorded from membrane of denervated frog muscle fibres', Nature, 1976.
- François Jacob and Jacques Monod, 'Genetic regulatory mechanisms in the synthesis of proteins', Journal of Molecular Biology, 1961.
- Barbara McClintock, Nobel Lecture, 'The significance of responses of the genome to challenge', 1983.
- John Wheeler, 'Information, physics, quantum: the search for links', 1989.
- Warren McCulloch and Walter Pitts, 'A logical calculus of the ideas immanent in nervous activity', 1943.
