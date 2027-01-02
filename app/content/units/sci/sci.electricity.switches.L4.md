# Switches: how to build one, and how two switches share one light
`sci.electricity.switches.L4`

**Summary.** A staircase light can be switched on at the bottom and off at the top, and then the other way next time. So which way is on? In this lesson you build a switch from a clothes peg, then one from a paper clip, and then the two-way switch that staircases have. You'll see why up means on at one moment and off at the next. After that you meet switches that no finger presses: relays, the billions of tiny switches in a phone, and the gates in living cells.

**Intro.** *You press the switch at the bottom of the stairs, the light comes on, and you climb up. At the top you press another switch, and it goes off. Tomorrow you might switch it on at the top and off at the bottom. How can two switches share one light, so that either of them can always change it?* First you'll make a very simple switch from a clothes peg and some foil. Later you'll build switches from paper clips and drawing pins, and with two of them you'll make your own staircase light on the table.

Everything here runs on two AA batteries, the small ones from a TV remote. The switches and sockets on your wall are a different matter. The electricity in them comes from the power station and is called mains electricity, and it's strong enough to kill. So we never open them and never put anything into them.

**The big question, asked again at the end.** A staircase has one light, a switch at the bottom and a switch at the top. How can either of them always change the light, whatever the other one is doing?

**The idea a true answer holds (only IAm sees this).** A staircase switch never just opens the loop. It chooses one of two wires that run between the two switches. If both have chosen the same wire, the loop is whole and the light is on. If they've chosen different wires, there's a gap and it's dark. Whenever you press one of them, a match turns into no match or the other way, so the light always changes. That's why one switch alone can't tell you whether the light is on.

## Learning outcomes
0. I can say what a switch is: a gap in the loop that can be closed and opened whenever you want.
1. I can build a switch that works, and name its contacts, its mover and its insulator.
2. I can say why a loose or dirty contact makes a light flicker, and what to do if a plug gets hot.
3. I can say what two switches will do in a row, side by side, and what normally open and normally closed mean.
4. I can build a pair of two-way switches and explain why up doesn't always mean on.
5. I can explain how a relay and a transistor are switched by electricity.
6. I can say how gates in living cells are like switches, and how a touch-me-not uses them.

## Terms
- **Switch**: A gap in a circuit that you can close and open whenever you want. *e.g.* The button on a torch closes a gap inside, and the bulb shines.
- **Circuit**: A whole loop that electricity can go round. *e.g.* Two batteries, two wires and a bulb joined in a ring are a circuit.
- **Current**: The electricity that goes round a circuit. In a wire it's made of tiny electrons that all move along. *e.g.* When a torch is on, there's a current through the bulb.
- **Open switch**: A switch with a gap in it, so the current can't get through. *e.g.* When a torch is off, its switch is open.
- **Closed switch**: A switch whose metal pieces touch, so the current can get through. *e.g.* When a torch is shining, its switch is closed.
- **Contact**: One of the pieces of metal in a switch that touch each other to close it. *e.g.* The two drawing pins in a paper clip switch are its contacts.
- **Conductor**: A material that lets a current through easily. *e.g.* Paper clips and kitchen foil are metal, so they're conductors.
- **Insulator**: A material that lets hardly any current through. *e.g.* Cardboard, plastic and air are insulators.
- **Voltage**: How hard the electricity is pushed. We measure it in volts. *e.g.* Two AA batteries one behind the other push with 3 volts.
- **Volt**: The unit that we use to measure the push of a battery or a socket. *e.g.* One AA battery gives 1.5 volts, and a wall socket in India gives 230.
- **Spark**: A bright flash when electricity jumps through the air. *e.g.* When you pull off a woollen sweater in dry air, you can hear tiny sparks.
- **Arc**: A spark that doesn't stop. It goes on crossing the gap and is very hot and very bright. *e.g.* A welder uses an arc to melt metal, and nobody should look at it without a dark mask.
- **Tarnish**: A thin dull layer that metal gets when it's in the air for a long time. *e.g.* An old silver spoon is dull because of tarnish.
- **Contact resistance**: How much the place where two contacts touch holds the current back. *e.g.* If the touch is loose or dirty the contact resistance is high, and the bulb flickers.
- **Spring**: A piece of metal that you can bend or press, and that pushes back to its old shape. *e.g.* The spring in a clothes peg pushes the jaws together.
- **Sensor**: A part that changes when something around it changes, so that a machine can notice it. *e.g.* A float in a tank is a sensor for water, because it goes up when the water does.
- **Tilt switch**: A switch that closes or opens when you tip it. *e.g.* A foil ball that rolls onto two contacts makes a tilt switch.
- **Reed switch**: Two thin iron strips in a small glass tube. They touch when a magnet comes near. *e.g.* Many door alarms have a reed switch in the frame and a magnet in the door.
- **Float switch**: A switch that is moved by something floating on water. *e.g.* When a tank is full, the float switch stops the pump.
- **Thermostat**: A switch that is worked by heat and keeps a thing at about the same warmth. *e.g.* The thermostat in an iron switches off when the iron is hot enough, and on again when it cools.
- **Normally open**: A switch that has a gap while nobody touches it. *e.g.* A doorbell button is normally open. Your press closes it.
- **Normally closed**: A switch that is joined while nobody touches it, and opens when it's pressed. *e.g.* The button for a fridge light is normally closed, and the shut door presses it open.
- **Series**: One after the other in the same loop. We also say in a row. *e.g.* With two switches in series, both must be closed before the bulb shines.
- **Parallel**: Each on a branch of its own. We also say side by side. *e.g.* With two switches in parallel, one closed switch is enough.
- **Two-way switch**: A switch that joins one contact to either of two others, so it chooses between two wires. *e.g.* There's one at the bottom and one at the top of many staircases.
- **Traveller wires**: The two wires that run from one two-way switch to the other. *e.g.* In the staircase test, the two long foil strips are the travellers.
- **Logic**: The study of how true and false sentences fit together. *e.g.* The door is shut and the button is pressed. Only if both are true does the lift move.
- **And, or, not**: The three basic words of logic. And needs both, or needs at least one, and not turns the answer around. *e.g.* A microwave runs if the door is shut and start was pressed.
- **Fuzzy logic**: A kind of logic in which a sentence can be partly true. *e.g.* A washing machine can treat clothes as a little dirty, and not only as clean or dirty.
- **Electromagnet**: A wire wound round a piece of iron. The iron is a magnet while a current flows in the wire. *e.g.* A relay uses one to pull its contacts together.
- **Relay**: A switch that is moved by an electromagnet and not by a finger. *e.g.* The click of a fridge when it starts is often a relay.
- **Transistor**: A tiny switch in which nothing moves. A small voltage opens a path for the current. *e.g.* A phone has billions of transistors.
- **Semiconductor**: A material between a metal and an insulator. We can make it let a current through or stop it. *e.g.* Silicon is a semiconductor, and chips are made of it.
- **Silicon**: A grey, shiny material that we get from sand. Sand is silicon and oxygen joined together. *e.g.* The chip in a phone is made of silicon.
- **Chip**: A small flat piece of silicon with very many tiny switches on it. *e.g.* The main chip of a phone is about as big as a fingernail.
- **Binary**: A way of writing numbers with only 0 and 1. *e.g.* In binary, 5 is written 101, which means one 4, no 2 and one 1.
- **Bit**: One single 0 or 1, one yes-or-no answer. *e.g.* With 8 bits you can make 256 different patterns.
- **Contact bounce**: When the contacts of a switch touch and come apart a few times before they stay together. *e.g.* A spoon that you drop on a table rattles in the same way before it lies still.
- **Debouncing**: Waiting for a moment after a press, so that one press is counted only once. *e.g.* A TV remote waits a tiny moment before it believes your press.
- **Oscilloscope**: An instrument that draws a picture of how a voltage changes from moment to moment. *e.g.* On an oscilloscope, one press of a switch looks like several quick jumps.
- **Membrane**: The very thin skin round every living cell. *e.g.* Ion channels sit in the membrane of a cell.
- **Ion**: An atom that carries an electric charge, plus or minus. *e.g.* When salt melts away in water, its ions swim about separately.
- **Ion channel**: A protein in the skin of a cell with a passage that opens and closes. Ions go through it. *e.g.* When you touch a touch-me-not, ion channels open in the leaf.
- **Protein**: One of the tiny working parts that living cells make. Each is a long chain that is folded up. *e.g.* The ion channels in your nerves are proteins.
- **Gene**: A stretch of DNA that says how to make one working part of a cell. *e.g.* A skin cell and a nerve cell have the same genes, but they read different ones.
- **DNA**: The very long molecule in a cell that holds the instructions for the body's working parts. *e.g.* Nearly every cell in your body has the same DNA.
- **Quantum physics**: The science of the very smallest things, like atoms and light. *e.g.* In quantum physics some measurements can have only two results.
- **Gravity**: The pull between all things that have mass. It makes things fall, and it keeps the Moon near the Earth. *e.g.* A spoon falls when you let go because the Earth pulls on it.
- **Vacuum**: A space with no air in it, or hardly any. *e.g.* Between the stars there's almost a vacuum.
- **Mains electricity**: The electricity that comes into your home from the power station. It's strong enough to kill. *e.g.* Wall sockets and wall switches have mains electricity behind them, so we never open or poke them.

## Explanations
### A switch is a gap in the loop that you can close and open whenever you want · *defined*
**Definition:** A switch is a part of a circuit where two pieces of metal can touch, so that the loop is whole, or be held apart, so that it's broken.

Pick up a torch and press its button, and the bulb shines. Press again and it's dark. What did your finger do in there? It can't have made any electricity, because all of that comes from the batteries.

A battery can push electricity round only if there's a whole loop, from one end of the battery through the wires and the bulb and back to the other end. The electricity that goes round is called the current, and the loop is called a circuit. Now suppose you cut the wire at one place and hold the two metal ends a little apart. The current can't get across the gap, and then it stops in the whole loop, so the bulb goes dark. Let the two ends touch again and it shines.

A switch is a gap like that, made so that you can close it and open it whenever you want. When the two pieces of metal touch, we say the switch is closed. When they're apart, we say it's open.

These words can mix you up, because a door works the opposite way. A closed door stops you, but a closed switch lets the current through. It helps to think of the loop instead of the door: when the switch is closed, the loop is closed, and there's no gap left in it.

Does it matter where in the loop the switch is, before the bulb or after it? No, because the current has to come all the way round and back to the battery. A gap at any place stops all of it.

One more word. Many school books call a single AA battery a cell. Here we say battery, the way everybody does at home, because further on we also meet living cells, the tiny pieces that your body is made of.
- e.g. If you unscrew the cap of a torch a little, the light goes out. You've made a gap, so the cap is working as a switch.
- e.g. Pull one wire off a battery and the bulb goes dark. That time your hand was the switch.
- e.g. In a circuit drawing, an open switch is drawn as a line with one piece lifted up, like a gate that's standing open.
### The current can't jump the gap, because the push of a battery is far too small · *defined*
**Definition:** Voltage is how hard the electricity is pushed, and we measure it in volts. Dry air needs about 3,000 volts before a spark crosses one millimetre.

Why can't the current jump across? The gap is so small, and there seems to be nothing in the way. But there is something in it, and that's air. Some materials let a current pass easily, like the metal in a wire, and we call them conductors. Others let hardly anything through, like plastic, dry cardboard and air, and these are called insulators.

Could a stronger push get across the air? The push of a battery is called its voltage, and we measure it in volts. An AA battery (the small ones in a TV remote or a wall clock) pushes with 1.5 volts, and two of them one behind the other push with 3 volts. People have measured how much it takes to send a spark through dry air, and it's about 3,000 volts for a gap of only 1 millimetre. So your two batteries have about a thousandth of the push they would need.

That's why a switch can be so small. The metal inside a torch switch moves only a millimetre or two, and that's plenty.

The switches on your wall have 230 volts behind them. That can't jump a gap of a millimetre either, but it can go through a person who touches the bare metal, and it can kill. So never open a wall switch, and never put anything into a socket. Everything you build here runs on two AA batteries, and their push is too small to give you a shock.
- e.g. Lightning does get across the air. A storm cloud builds up a push of many millions of volts before that happens.
- e.g. When you pull off a woollen sweater in dry winter air, you sometimes hear tiny crackles. Those are sparks. The rubbing makes thousands of volts, but with so little electricity behind them that they only tickle.
- **Electricians who fit wall switches:** In their daily work they can treat air as a perfect insulator. A gap of a few millimetres in the switch keeps 230 volts apart, and it does so for years.
- **Engineers who build switches for power stations:** They work with lakhs of volts, and there air isn't good enough any more. When such a switch opens, the current keeps going through the air as a bright hot spark called an arc. So for them it always depends on two things, how hard the push is and how wide the gap is.
### Every switch has contacts that touch, something that moves them, and an insulator that holds them · *defined*
**Definition:** The contacts are the pieces of metal that touch. The mover brings them together or takes them apart. The insulator holds everything and keeps the current away from your hand.

Let's look at a switch that you can make yourself, because nothing is hidden in it. Two metal drawing pins are pushed into thick cardboard, and a paper clip is hooked round one of them. One wire goes to the first pin and another wire to the second. The clip can swing like a gate. If you swing it onto the second pin the loop is closed, and if you swing it away the loop is open.

Every switch that you press has the same three parts. The pieces of metal that touch are called contacts, and here they are the two pins. Something has to join them and separate them again, so we call that the mover, and here it's the paper clip. And it all sits on an insulator, which is the cardboard.

What would happen without the insulator? If the pins were stuck into a metal plate, the current would simply go through the plate from one pin to the other, and the bulb would shine wherever the clip is. In a wall switch the insulator has one more job. Your finger touches only the plastic and never the metal behind it, and that's what keeps you safe.

The pins are about 2 centimetres apart. We chose that because a paper clip is about 3 centimetres long, so it reaches easily from one pin to the other.
- e.g. If you have no drawing pins, tape two pieces of kitchen foil onto cardboard and press a third piece across both of them.
- e.g. A clothes peg with foil round each jaw is a switch too. The spring of the peg does the moving.
- e.g. A paper clip with a coloured plastic coat won't work, because the plastic is an insulator. A grown-up has to scrape it off where the clip touches the pins.
### If the contacts touch badly, the light flickers, and in a wall switch the bad touch gets hot · *defined*
**Definition:** Contact resistance is how much the touching place holds the current back. It's high when the touch is light, loose or dirty.

Sometimes a switch that you've made is closed, and still the bulb flickers. The batteries are good and so is the bulb. Then it's worth looking very closely at the place where the clip touches the pin.

Metal feels smooth to your finger, but if you could see it a thousand times bigger, it would be full of hills and valleys. So two pieces of metal don't touch everywhere. They touch only where a hill meets a hill, and the whole current has to squeeze through those few tiny places. If you press lightly there are only very few, and when the clip shakes they come and go. That's when the bulb flickers.

Dirt makes it worse. Metal that has been in the air for a long time gets a thin dull layer, called tarnish, and hardly any current gets through that. You can rub it off with an eraser. How much the touching place holds the current back is called its contact resistance. To keep it small, a good switch has a spring that presses the contacts hard together, and in many switches they also slide over each other a little, so that the dull layer is scraped away.

All this squeezing makes heat. With two small batteries you won't notice it, but the current in a wall switch or a plug can be much stronger, and a loose contact there can get hot enough to start a fire. So if a plug or a wall switch feels hot, crackles or smells of burning, don't touch it, and tell a grown-up at once.
- e.g. A torch that works only when you shake it usually has a loose or dull contact. The batteries may be perfectly fine.
- e.g. The click of a wall switch comes from a spring that throws the contacts together, fast and hard, so that they touch well from the first moment.
### Some switches rest open and some rest closed, and a press does the opposite · *defined*
**Definition:** A normally open switch has a gap until somebody presses it. A normally closed switch is joined until somebody presses it.

Open your fridge and the light inside is on. Close the door and it goes off. Who is pressing the switch there? The door is. In many fridges there's a small button near the edge, and the door pushes it in when it shuts.

But look what that means. When the button is pressed the light goes off, and when nobody presses it the light is on. A doorbell does the opposite, because it's quiet until you press. So there have to be two kinds of button.

The only difference is where the spring holds the mover while nobody is pressing. In a doorbell button the spring keeps the contacts apart, so there's a gap, and your press closes it. We say this switch is normally open, and normally just means when nobody touches it. In the fridge button the spring keeps the contacts together, and the press pushes them apart. That one is normally closed.

How do the people who build things choose between the two? They ask what should happen when nobody is pressing. A doorbell should be quiet then. The alarm wire round a shop is made normally closed, and there's a clever reason for that. If a thief cuts the wire, the loop opens, and that is exactly what sets off the alarm.
- e.g. Dry your hands, ask a grown-up, and then open the fridge and press the small button near the door with your finger. The light goes out. (Some newer fridges have no button, because a magnet in the door works a hidden switch.)
- e.g. Many cars have a light inside that comes on when a door opens. Its switch works like the one in the fridge.
- e.g. A key on a keyboard is normally open. It's closed only while you hold it down.
### Two switches in a row must both be closed, and side by side one is enough · *defined*
**Definition:** In a row (in series) the current has to go through both switches. Side by side (in parallel) each switch has a branch of its own, and the current can take either.

What happens if one light has two switches? There are two ways of joining them, and each one gives you a different rule.

You can put them in a row, one after the other in the same loop. Then the current has to go through the first switch and after that through the second. If one of them is open there's a gap, and the bulb stays dark, so both have to be closed. People who build circuits say that these switches are in series.

Or you can put them side by side. The wire splits into two branches with one switch on each, and after the switches the branches join again. Now the current can take either road, so one closed switch is enough. If both are closed the bulb shines too. These switches are in parallel.

When would you want which? A mixer in the kitchen should turn only if the jar is locked and the knob is turned as well, because the blades could cut somebody if the jar were loose. So those two switches are in a row. A doorbell with one button at the gate and one at the door has to ring for either of them, so there they're side by side.
- e.g. A microwave oven runs only if the door is shut and somebody has pressed start. The door works a switch of its own, in a row with the start switch.
- e.g. In some city buses there's a stop button near every few seats, and any one of them rings the bell. All those buttons are side by side.
### On a staircase neither a row nor side by side does the job · *defined*
**Definition:** A staircase light has to change whenever somebody presses either of the two switches, whatever the other one is doing.

Now think of a staircase with one light, one switch at the bottom and one at the top. It's night. You want to switch the light on at the bottom, climb up, and switch it off at the top. Can we do that with the two ways we know?

Let's try a row first. You close the bottom switch. But the top one is still open, so there's a gap, and you have to climb up in the dark.

Then let's try side by side. You close the bottom switch and the light comes on, which is a good start. At the top you want to switch it off. But the top switch is open already, and if you close it the light just stays on, because the current is still going through the bottom one. To get it off you'd have to walk all the way down again.

So we need something else. Every time somebody presses one of the switches the light has to change, no matter how the other one stands. What would a switch have to do so that pressing it always changes something? Think about it for a minute before you go on.
- e.g. It's the same in a long corridor with a switch at each end, and in a bedroom with one switch at the door and one beside the bed.
### A two-way switch never switches off. It chooses between two wires · *defined*
**Definition:** A two-way switch has three contacts. The mover joins the one in the middle either to contact A or to contact B.

The switch on a staircase doesn't open and close a gap. It has three contacts. The wire comes in at one of them, and from there the mover always goes to one of the other two, either to A or to B. So it has no off. It only chooses which of two roads the current takes, and that's why it's called a two-way switch.

You can make one with three pins. Hook the clip round pin C, so that it can swing to pin A or to pin B, and always leave it on one of the two.

Now take two of these switches. One wire goes from A on the first switch to A on the second, and another wire goes from B to B. Electricians call these two wires travellers. The batteries and the bulb are in the rest of the loop, between the two C pins.

When does the bulb shine? Say both clips are on A. Then the current goes through the first clip, along wire A and through the second clip, and the loop is whole. Now leave the first clip on A and swing the second one to B. The current can still get into wire A, but at the other end nothing is touching pin A. So there's a gap, even though each of the two clips is touching something.
- e.g. A plain wall switch has two screws for wires at the back, and a staircase switch has three. Shopkeepers know it as a two-way switch.
- e.g. In North America the same switch is called a three-way switch, because people there count the three screws instead of the two roads.
### The staircase light is on when the two switches match · *defined*
**Definition:** With a pair of two-way switches the light is on when both have chosen the same wire, so pressing either one always changes the light.

There are two clips, and each of them can be on A or on B. That gives four ways in which they can stand, so we can simply go through all of them.

If both are on A, the bulb shines. If both are on B it shines too, because now the current takes the other wire. If one is on A and the other on B it's dark, and it doesn't matter which of them is on A. So the light is on when the two switches match.

And that's what we wanted for the staircase. If they match and you move one of them, they don't match any more, so the light goes off. If they don't match and you move one, they do, so it comes on. It works with either switch, and it works every time.

But which way is on? Look only at the first clip, and only when it's on A. In one picture the bulb is shining and in another it's dark, and the first clip hasn't moved. So from one switch alone you can't tell whether the light is on. You have to know where the other one is as well, and that's why staircase switches don't have on and off written on them.
- e.g. The bottom switch can be up in the morning with the light on, and still be up in the evening with the light off. Somebody pressed the top one in between.
- e.g. A long corridor can have three or more switches for one light. The ones in the middle swap the two travellers, so again every press changes the light.
- **The people in a block of flats who share one staircase light:** For them the button means change the light. They don't need to know which way is on. They look at the lamp, and if they want it the other way, they press.
- **An engineer who designs computer chips:** For this engineer the pair answers a question: are these two the same? Chips have many small circuits that follow the same rule, and they use them to compare two numbers, one place after another.
### A relay is a switch that is pressed by electricity · *defined*
**Definition:** In a relay an electromagnet moves the contacts. A current in one circuit closes or opens a switch in another circuit.

So far we always needed something to push the contacts, a finger or a door. Could one circuit press the switch of another circuit? Then machines could switch each other on. For that we need something that pulls while there's a current and lets go when the current stops.

There is such a thing. If you wind a wire many times round a piece of iron and send a current through the wire, the iron becomes a magnet. When the current stops, it's hardly a magnet any more. This is called an electromagnet. (Don't try it with just any wire and a battery. If the coil is short, far too much current flows, and the wire gets hot enough to burn you.)

A relay is an electromagnet with a switch beside it. Near the iron there's a small iron strip that can move, and it carries a contact. When a small current goes through the coil, the magnet pulls the strip, the contacts touch, and a second circuit is closed. When the small current stops, a spring pulls the strip back and the second circuit is open again. The two circuits aren't joined anywhere. Only the strip moves.

What is that good for? The horn of a car needs a strong current, and a strong current needs thick wires. With a relay, the button at the steering wheel switches only a small current through thin wires, and then the relay switches the strong one near the horn.
- e.g. When a fridge or an inverter starts, you often hear a click. Many times that's a relay closing.
- e.g. Old telephone exchanges were big rooms full of relays, and they clicked all day long to connect one caller with another.
- e.g. In 1947 a big computer at Harvard in the United States, built with relays, stopped working properly. The people who ran it found a moth between the contacts of one relay, and the moth's body was keeping the switch from closing. They taped the moth into their logbook, and Grace Hopper, who worked with that computer, often told the story later.
### A transistor is a switch in which nothing moves, and a phone has billions of them · *defined*
**Definition:** A transistor is a switch made from a semiconductor. A small voltage on one of its connections lets a current pass between the other two.

The strip in a relay has to swing, and that takes a few thousandths of a second. For us that's quick, but a phone has to switch a million times faster. The strip also wears out in the end, because it keeps bending and hitting the contact. So can there be a switch in which nothing moves at all?

There can, and it's called a transistor. It's made of silicon, and we get silicon from sand, because sand is silicon and oxygen joined together. Silicon is a semiconductor, which means that it's somewhere between a metal and an insulator. What makes it so useful is that we can make it let a current through, or stop it, with a little electricity.

A transistor has three connections. A current can go in at one and come out at another, and the third one is the control. While there's a small voltage on the control, the current can pass between the other two. Without it, the current can't. So the control does what your finger does to the paper clip.

But how can a voltage open a path? A current in silicon is made of electrons that move along. (Electrons are tiny pieces that are in everything, and in a metal wire there are plenty that are free to move.) In the middle part of this transistor there are hardly any free ones, so nothing gets across. The voltage on the control pulls electrons into the middle part, and now there's a path. Take the voltage away, and they leave again. This is how the transistors in a phone work, and there are other kinds too.

Since nothing has to swing, a transistor can switch billions of times in a second. And it can be made so small that more than a thousand fit side by side across one of your hairs. So there's room for many billions of them on a chip, which is a flat piece of silicon about as big as a fingernail.

What does a phone do with all those switches? A row of them, some on and some off, can stand for a number, and a number can stand for a letter or for the colour of one tiny spot in a photo. So your messages, songs and pictures are all kept as very long rows of on and off.
- e.g. The first transistor that worked was built in 1947, and it was big enough to hold between your fingers.
- e.g. Even a transistor that's off lets a very tiny current through. That's one of the reasons why a phone slowly loses its charge when nobody uses it.
- **John Bardeen, Walter Brattain and William Shockley, at Bell Labs in the United States, in 1947:** They built the first transistor that worked. It was made of germanium, a semiconductor like silicon, and in 1956 they received the Nobel Prize for it.
- **Mohamed Atalla, born in Egypt, and Dawon Kahng, born in Korea, also at Bell Labs, in 1959:** They built another kind, from silicon with a thin layer of oxide on it. It could be made very small and in huge numbers, and almost every transistor in use today is of their kind. Still, far fewer people know their names.
- **People who design chips today:** For them a transistor is never perfectly on or perfectly off. They choose one voltage and say that above it we call it on, and another and say that below it we call it off. So on and off are names for enough and not enough.
### Living cells have gates that open and close, and your nerves work with them · *defined*
**Definition:** An ion channel is a protein in the skin of a living cell. When it's open, ions can stream through, and when it's closed, they can't.

Touch a leaf of a touch-me-not, a plant who is called thottalvadi in Tamil and lajwanti in Hindi, and the small leaflets fold up. There are no wires in the plant and no batteries. But there are things that open and close, and you have them too, like every living being.

All living beings are made of cells. Most cells are far too small to see, and each of them has a very thin skin all around, called a membrane. In this skin there are gates, called ion channels. Each one is a protein, which is one of the tiny working parts that cells make, and in the middle there's a narrow passage.

What goes through the passage? Ions do. Everything is made of very tiny pieces called atoms, and an ion is an atom that carries an electric charge, either plus or minus. The salt in your food is made of ions, and there's salty water in and around all your cells. When a channel is open, thousands of ions can stream through in a thousandth of a second. When the channel is closed, they have to stay out. And charge that moves is a current, so these gates really do switch tiny currents on and off.

Who opens the gates? Some open when they're pushed or stretched, and some when the voltage around them changes. In the touch-me-not, your finger makes the first ones open. That changes the voltage there, so the next ones open, and then the next, and a signal runs along the leaf. At the foot of every leaflet some cells then lose water and go soft, and the leaflet folds.

The signals in your nerves run in the same way, from one channel to the next. So when you want to press a switch, a huge number of gates open and close in your arm first, and only then does your finger move.
- e.g. A Venus flytrap shuts when an insect touches the hairs inside twice within about 20 seconds. One touch alone usually isn't enough, so a falling raindrop doesn't shut the trap so easily.
- e.g. Some bacteria have channels that open when the cell swells up too much. Water and salts go out, and so they don't burst.
- **Erwin Neher and Bert Sakmann, in Germany, in 1976:** They pressed a very fine glass tube against a cell and measured the current through a single channel. It jumped between two values, open and closed. They received the Nobel Prize in 1991.
- **Jagadish Chandra Bose, in Kolkata, in the early 1900s:** Bose built instruments that could record electrical signals in plants like the touch-me-not, and said that plants respond to the world much as animals do. The measurements were real and far ahead of their time. Bose also thought that metals, plants and animals all respond in one and the same way, and most scientists don't agree with that part.
- **Many biologists today:** They say that switch is a helpful word for a channel, but only a comparison. One channel opens and closes partly by chance, all the time. What matters for the cell is how thousands of them behave together.
### A switch can also be moved by a tilt, by water, by a magnet or by heat · *defined*
**Definition:** Anything that can move the contacts can work a switch, and then the switch responds to that thing.

Does it have to be a finger that moves the contacts? No, anything that can move them will do. And then something interesting happens, because the switch notices something by itself and nobody has to press it.

In a tilt switch there's a metal ball that can roll. Tip it, and the ball rolls onto two contacts and joins them. In another kind the ball rolls away and leaves a gap. Some room heaters have one like that, so that they go off if somebody knocks them over.

In many water tanks there's a float switch. The float goes up with the water, and when the tank is full, its arm opens the contacts and the pump stops.

A reed switch has two thin iron strips in a small glass tube, with a tiny gap between them. When a magnet comes near, both strips become magnets too and pull each other together. Many door alarms have the magnet in the door and the reed switch in the frame.

And in an electric iron there's a strip made of two metals that are stuck together. When they get hot, one of them grows a little longer than the other, so the strip has to bend, and at the right heat it pulls the contacts apart. Then the iron cools down a little, the strip goes straight again, and the iron heats up once more.
- e.g. Some street lamps have a sensor for daylight and come on by themselves when it gets dark, so they're a little earlier on a cloudy evening.
- e.g. The switch that keeps an iron, a fridge or a geyser at the right heat is called a thermostat.
- **Electricians and engineers:** For them the float and the metal strip are simple machines. Water rises, so the arm moves, so the contacts open. Nothing in there decides anything.
- **Norbert Wiener, an American mathematician, in the book Cybernetics of 1948:** Wiener looked at machines and living beings with the same ideas. A thermostat notices the heat and then does something that changes the heat, and your body does that too when it keeps you at the same warmth all day. Many biologists find this helpful. Others say that it hides how different a living being is.
### Switches follow the rules of and, or and not · *defined*
**Definition:** Logic is the study of how true and false sentences fit together. A closed switch can stand for true and an open one for false.

Say the rules for two switches once more and listen to the small words in them. In a row, the bulb shines if the first switch and the second switch are closed. Side by side, it shines if the first or the second is closed. And with a normally closed button it shines if the button is not pressed.

And, or and not are also the words we use when we think something through. You can go out to play if the homework is done and it's not raining. The study of how such sentences fit together is called logic. In logic a sentence is either true or false, and a switch is either closed or open. So we can say that closed stands for true. Then a circuit works out an answer for us, and the bulb shows what it is.

That's what a computer does, with transistors as its switches. When it adds two numbers it uses only these three rules, but very many times and very fast.
- e.g. A lift moves only if the door is shut and somebody has pressed a button and the load is not too heavy.
- e.g. The staircase rule can be built from the three words as well. The light is on if the first and the second are on A, or if the first is not on A and the second is not on A.
- **George Boole, an English mathematician, in the book The Laws of Thought, 1854:** Boole wrote thinking down as a kind of algebra with only two values, true and false. Electric switches played no part in it. Boole was writing about thought.
- **Jain philosophers, in the teaching called syadvada:** They say that a sentence is true in some respect, seen from one side. They list seven ways to speak of a thing, among them that it is, that it is not, that it is and is not, and that it can't be put into words. Two values are too few, they say, for the real world.
- **Lotfi Zadeh, born in Baku and working in California, in 1965:** Zadeh thought of a logic where a sentence can be partly true, called fuzzy logic. That the clothes are dirty could be 0.7 true, where 1 is completely true and 0 is not true at all. Some washing machines and cameras use it, and inside their chips it's still worked out with switches that are on or off.
### Each new switch in a row doubles the number of patterns · *defined*
**Definition:** Binary is a way of writing numbers with only two signs, 0 and 1. Each 0 or 1 is called a bit.

A switch can only be on or off, so with one switch you can say just two different things. How many can you say with a whole row of them?

With two switches there are four patterns: off-off, off-on, on-off and on-on. Now add a third switch. Each of these four patterns can have the new switch off or on, so each one turns into two, and you get eight.

It goes on like that, and every new switch doubles the number: 2, 4, 8, 16, 32, 64, 128, 256. So eight switches can make 256 patterns already.

We can also use the patterns as numbers, with 0 for off and 1 for on. This is called binary, and each 0 or 1 is a bit. How do you read it? In the numbers we use every day there are ten signs, 0 to 9, so each place is worth ten times as much as the place to its right: 1, 10, 100. In binary there are only two signs, so each place is worth two times as much: 1, 2, 4, 8. So 101 in binary is one 4, no 2 and one 1, and together that's 5.
- e.g. Ten switches make 1,024 patterns, and twenty make more than ten lakh.
- e.g. With fingers up and down you can count to 31 on one hand, and to 1,023 on both.
- **Pingala, who wrote in Sanskrit about the rhythms of poetry, about two thousand years ago:** Every syllable in a Sanskrit verse is either short (laghu) or long (guru). In the Chandahshastra, Pingala gave rules for listing all the patterns of short and long that a line can have, and for counting them. That's counting with two signs. Nobody is sure when exactly Pingala lived.
- **The I Ching, a Chinese book that is more than two thousand years old:** It has 64 figures, and each is a stack of six lines that are either whole or broken. Six lines with two kinds each give exactly 64 patterns. The book uses them for thinking about change, and not for sums.
- **Gottfried Leibniz, a German mathematician, in a paper of 1703:** Leibniz showed how to do sums with only 0 and 1, and in the same paper pointed to the figures of the I Ching as a much older example.
### Letters and photos become rows of on and off because people agreed on a code · *defined*
**Definition:** A code is a list that people agree on, and it says which pattern stands for which thing.

So a row of switches can hold a number. But how does a phone keep the letter A, or a photo of your friend?

For letters, people simply agreed on a list in which every letter has a number. In that list A is 65, B is 66, and it goes on like that. In binary 65 is 01000001, so eight switches can hold it. The switches don't know that this is an A. Whoever reads them has to use the same list.

The world has many more letters than eight switches have patterns, so today there's one very long list for all of them, called Unicode. The Hindi अ has the number 2309 in it and the Tamil அ has 2949, and these take more than eight switches.

A photo is cut into a grid of tiny squares, millions of them. For each square the phone keeps three numbers, which say how much red, how much green and how much blue light there is. Put all these numbers one after the other, and the photo is a very long row of on and off.
- e.g. A song is kept as numbers too. Tens of thousands of times in every second of music, the machine measures how hard the sound is pushing and writes the number down.
- e.g. If you open a photo with a program that expects text, you get pages of odd letters. The row of on and off is the same, but it's read with the wrong list.
### A switch doesn't close once. Its contacts bounce · *defined*
**Definition:** Contact bounce is when the contacts touch and come apart several times in the first few thousandths of a second after a press.

When you press a switch it feels like one press. But the contacts are two pieces of metal, and when one hits the other they jump apart a little, like a ball that you've dropped. They touch and come apart a few times, and only then do they stay together. This is called contact bounce, and it's over in a few thousandths of a second.

With a lamp you would never notice, because your eyes are much too slow for that. But a chip can look at the switch a million times in a second. It sees every one of those little touches, and it would think that you pressed several times.

So the chip is told to wait for a moment after the first touch, until the bouncing must be over, and then to look again. Engineers call this debouncing.
- e.g. If an old keyboard writes tt when you press t once, that key is probably bouncing for longer than the keyboard waits.
- e.g. Drop a steel spoon flat on the table and listen to it rattle before it lies still. Contacts do the same, only much faster.
- **Somebody who rings a doorbell:** For them it was one press. It happened at one moment, and the bell rang.
- **An engineer who watches the press on an oscilloscope, an instrument that draws how a voltage changes:** The engineer sees the contacts close and open several times. Which of them was the press? That's something the engineer chooses, by deciding how long the chip should wait.
### A lamp can be made dim by switching it on and off very fast · *defined*
**Definition:** The lamp is switched fully on and fully off many times a second. The longer it's on each time, the brighter it looks.

If a switch is only ever on or off, how can a phone screen be half bright? In many phones and lamps it isn't half bright at all. The light is switched fully on and fully off again, hundreds of times in every second.

Your eyes can't follow that. They add it all up, so you see one steady light. If the light is on for half of the time, only half as much light reaches your eyes, and the screen looks dimmer. If it's on for a tenth of the time, it looks dimmer still.

Sometimes you can catch a lamp doing it. Wave your hand quickly in front of a dimmed LED lamp. If you see several hands with gaps between them, and not one blur, the lamp is flashing. With some lamps you'll see only a blur, because they're dimmed in another way, with a smaller current that stays on.
- e.g. Point the camera of a second phone at a dimmed screen. Sometimes dark bands crawl over the picture, and they come from the flashing too.
- e.g. Many fan regulators whose knob turns smoothly work like this. They let the current through for only a part of each moment, and so the fan turns more slowly. Very old regulators used a coil of wire, and that got hot and wasted electricity.
### Genes are switched on and off too, and that's how one body gets many kinds of cell · *defined*
**Definition:** A gene is a stretch of DNA that says how to make one working part of a cell. A gene is on while the cell is reading it.

A skin cell is flat and keeps the rain out. A nerve cell is long and thin and carries signals. You'd think that they must have been given different instructions. But nearly every cell in your body has the same ones.

The instructions are in the DNA, a very long and thin molecule inside each cell. (A molecule is a group of atoms that hold on to each other.) A stretch of DNA that says how to make one working part is called a gene, and you have about 20,000 of them. No cell uses all of them. A skin cell reads some of them and a nerve cell reads others. While a cell is reading a gene, we say that the gene is switched on.

How can a gene be switched? The bacteria called E. coli, who live in your gut, show one way. They can digest milk sugar, but for that they need special tools, and making tools is work. So a protein sits on the DNA just before the genes for these tools and blocks the way. When milk sugar comes along, some of it sticks to this protein, and then the protein lets go of the DNA. Now the genes can be read. When the milk sugar is used up, the protein goes back to the old place.
- e.g. A caterpillar and the butterfly they turn into have the same genes. In each part of their life different ones are switched on.
- e.g. A calico cat has patches of orange and black fur. There's one gene for orange and one for black, and in each patch one of the two has been switched off.
- e.g. A mango tree switches on the genes for flowers only at a certain time of the year, when the weather is right.
- **Barbara McClintock, an American scientist who studied maize from the 1940s on:** McClintock looked at the speckled colours of maize grains and worked out that some pieces of DNA move to other places and switch genes on and off there. Most scientists took no notice for many years. The Nobel Prize came in 1983.
- **François Jacob and Jacques Monod, in Paris, in 1961:** They worked out how E. coli control the genes for milk sugar. After that, many people thought of every gene as a switch like this one.
- **Biologists who measure single cells, since about 2000:** They see that one cell reads a gene in bursts, with quiet times in between, and partly by chance. So on and off describe many cells together well, and one cell at one moment not so well.
### Is the whole world made of yes and no at the bottom? Nobody knows · *idea*
**Definition:** Some physicists think that nature, at its very smallest, is made of yes-or-no answers. Others think that nature is smooth, and that on and off is something we make out of it.

You've seen switches in your hand, in a phone and in living cells, and each time there were just two ways to be, open or closed. So is the whole world like that at the very bottom, made out of yes and no?

Nobody knows yet. Some physicists think that it could be. When you measure the very smallest things, some measurements can have only two results, and you never get anything in between.

Others say that we should look more closely at our switches. The contacts touch at a few rough hills that come and go. A transistor that is off still lets a little current through. A gene is read in bursts. So maybe on and off are only names that we give to enough and not enough, and underneath everything is smooth.

The theories that have been tested best so far describe a smooth world. But nobody has been able to look closely enough to be sure. What do you think, and where would you look first?
- e.g. A dimmed lamp looks smooth, but it's made of on and off. A switch looks like on and off, but its contacts are rough and they bounce.
- e.g. In the physics of the smallest things, called quantum physics, people talk about an observer. They mean anything that measures, like a detector, and it doesn't need a mind.
- **John Wheeler, an American physicist, in a talk in 1989 with the title It from Bit:** Wheeler suggested that every smallest thing in nature gets its meaning, in the end, from yes-or-no answers that measuring instruments give. It's an idea, and no experiment has shown it.
- **Konrad Zuse, a German engineer who built early computers from relays, in a book of 1969:** Zuse thought that the whole universe could be a kind of computer that goes forward in small steps. Few physicists agree, because the laws of nature that we know work smoothly.
- **Most physicists:** For them nature is smooth as far as anyone has tested it, and two-way things turn up only in special cases. A switch is something that we build so that a smooth world gives two clear answers, because two clear answers are easy to copy without mistakes.

## Mostly agreed
- When a switch with a strong current in it opens, there's a spark, and big switches need a way to put it out. *How we know:* When the contacts come apart, the last tiny place where they touch gets so hot that for a moment the air there conducts. The big switches of the electricity company open inside a vacuum (a space with no air in it) or in a special gas, so that the spark dies quickly. In a dark room you can sometimes see a faint blue flash through the edge of a wall switch as somebody switches it off. Just look from where you stand.
- A switch that moves wears out, and the people who make switches test how many presses it can take. *How we know:* Every press bends a spring and rubs the contacts. So the makers let a machine press some of their switches until they stop working, and count. Keys on a keyboard are often made for millions of presses. A transistor has nothing that rubs, so it isn't worn out by being pressed.
- The memory of a phone keeps its pattern of on and off even when there's no power. *How we know:* The memory has very many tiny traps for electrons, and electrons stay caught in them for years. In the simplest kind, a trap with electrons in it means one thing and a trap without them means the other. (Newer ones also measure how many are caught, so one trap can hold more than one yes or no.) A phone with 64 gigabytes can keep more than five hundred billion yes-or-no answers.

## How we found out
**George Boole, Akira Nakashima, Claude Shannon, 1854 to 1937.** For a long time logic, the study of true and false, belonged to people who thought and wrote. Wiring up switches was something you learnt by trying. Nobody saw that the two had anything to do with each other.

In 1854 George Boole, who had taught himself most of his mathematics and was now teaching at a college in Cork in Ireland, published a book called The Laws of Thought. Boole wrote reasoning down as a kind of algebra with only two values, true and false. For about eighty years hardly anyone found a use for it.

Meanwhile telephones had come, and with them telephone exchanges, where thousands of relays connected one caller with another. Engineers designed these circuits by experience and by trying out, and the circuits got bigger and more tangled every year. In Japan, the engineer Akira Nakashima began to publish papers in about 1935 which showed that relay circuits follow an algebra with two values. In the United States, a student called Claude Shannon, 21 years old, showed in 1937 that it was Boole's algebra. Every circuit of relays can be written down in it, and everything you can write in it can be built from relays.

Shannon became famous for this, while Nakashima's work was hardly known outside Japan for decades. Since then people can design a circuit on paper, as a problem in logic, before they build it. All computer chips are designed in this way now.  
*What people believed before:* People thought that only minds can do logic, and that a circuit of switches was just a kind of plumbing for electricity. That was easy to believe, because logic was written in words and circuits were made by hand, and the people who did the one hardly ever met the people who did the other.

## Challenging perspectives
- **Everything in the universe comes, at the bottom, from yes-or-no answers.** (John Wheeler in 1989, and some physicists who study information since then; *minority*)  
  For: When you measure the very smallest things, some measurements have exactly two possible results. And there seems to be a limit to how many yes-or-no answers fit into a piece of space. So perhaps information is more basic than matter.  
  Against: No experiment has shown that space or time come in steps. The laws that are tested best describe a smooth world. Counting yes-or-no answers may just be a good way to describe nature, and not what nature is made of.
- **A gene is a switch that is either on or off.** (François Jacob and Jacques Monod in 1961, and many school books since; *debated*)  
  For: In E. coli bacteria a protein either sits on the DNA and blocks a gene, or doesn't. And when things around them change, whole groups of cells start or stop using a gene quite sharply.  
  Against: When you measure one cell at a time, you see that genes are read in bursts, sometimes big and sometimes small. Many genes listen to dozens of signals at once and can be read a little or a lot, more like a lamp with a dimmer than one with a switch.
- **A nerve cell is a simple switch, and a brain is a big network of such switches.** (Warren McCulloch and Walter Pitts, in a paper of 1943; *debated*)  
  For: A nerve cell either sends a signal along its long fibre or doesn't. McCulloch and Pitts showed that a network of such on-or-off parts can work out any question made of and, or and not. Today's artificial neural networks grew out of this idea.  
  Against: Later it turned out that a lot is already worked out inside the branches of a single nerve cell. Nerve cells also change when they're used, and chemicals around them change how they answer. Many brain scientists now say that one nerve cell is more like a small computer than like one switch.

## Roots
You've made a switch and a pair of them, and you've met the gates in living cells. What can a switch tell us about ourselves and about the world?

**Deep truth.** In the Staircase Switch Test the left clip was on A and the bulb was shining. Then you moved only the right clip, and the bulb went dark, while the left clip was still on A. So there's no place where that switch is on. On is something that the whole loop does, and one part of it can't do it alone.  
*Habit it breaks:* We say that the switch is on, as if on were inside the switch, the way its colour is. Then it's easy to think that we can understand every part by looking only at that part.  
*Evidence:* Your table with the four results. The left clip is on A in two of them, and the bulb is shining in one and dark in the other. It's the same with the left clip on B.

- *who am i:* Before your finger pressed the clip, gates opened and closed in the nerves of your arm, and before that in your brain. You didn't work any of these gates yourself, and still it was you who pressed. So are you one of the parts, or are you what all of them do together?
- *what is life:* A cell stays alive by opening and closing gates, and by using some genes and leaving others, as things around them change. Bacteria do it, a touch-me-not does it, and so do you. Living seems to be a great deal of noticing and answering, in every cell at once.
- *what is this world:* A switch works because of a gap, and in the gap there's only air. Gap or no gap, just those two, are enough to write down every number, word and picture. So a great many things can be made from very little, if the little can be put in order.

A two-way switch chose one of two wires, and whether the light came on depended on another choice, made at the other end of the stairs. That's simply how it's wired. But look around and you'll find the same thing in other places. A word means something only together with other words, and you're somebody's friend only together with that friend. Our teachings go one step further. They say that the parts and the whole were never really separate, because all of it comes out of one consciousness. Many scientists don't go that far, and you can read below what they say.

- **Tao Te Ching, chapter 11:** Thirty spokes meet in the middle of a wheel, but it's the empty hole for the axle that makes the wheel useful. A pot is made of clay, but it's the empty space inside that you use. What is there helps us, and what is not there is what we use. (Laozi was writing about how to live, and not about electricity. But a switch is a good example of it. The metal carries the current, and it's the gap, where there's no metal, that lets us choose.)
- **Tao Te Ching, chapter 42:** The Way gives birth to one. One gives birth to two, two gives birth to three, and three gives birth to the ten thousand things. (In this lesson two things, open and closed, were enough for every photo and every song in a phone. The verse is about how the many come from the simple, and binary numbers don't prove it. They only show how much you can make out of two.)
- **Rig Veda 10.129, the Nasadiya Sukta:** The hymn thinks of a time before the world, and says that then there was neither is nor is not. It asks where everything came from, and says at the end that perhaps even the one who watches from the highest heaven doesn't know. (On means something only because off is possible too. The hymn asks what there was before there were any such pairs, and it says honestly that it has no answer. Science also has questions like that, and one of them is whether the world is made of yes and no at all.)
- Science (settled): People have measured single ion channels in living cells and seen the current jump between open and closed. The signals of nerves, and the electrical signals in plants, are made by such channels.
- Science (idea): Some physicists think that information, counted in yes-or-no answers, is more basic than matter. No experiment has decided it.
- Other view, Physicalism, the view of most brain scientists, and the Charvaka thinkers of ancient India: They say that a switch is matter in which one thing causes the next, and that a cell is too. A brain is a very large number of such parts put together, and it makes awareness, which ends when the body ends. For them nothing lies underneath matter. A staircase and a person may look alike in one way, but that doesn't prove anything.
- Practice, Find the gap (3 min): Sit together and be still. Say: 'Breathe in slowly. Before the breath goes out again there's a small pause. Can you notice it? Now breathe out. There's another pause at the end. Do that for five breaths, and only look for the two pauses.' Then ask: 'Did you make the breath turn, or did it turn by itself?'
- Ask: The left clip stayed on A, and the light was on one time and off the next. Is there anything about you that stays the same, whatever the people around you do?
- Ask: Your finger moved the paper clip. What opened the gates in the nerves of your finger? And what came before that?
- Ask: The gap in a switch is almost nothing, and it does the most important work. Where are there gaps in your day, and what can happen in them?

## Deep and big questions
- *deep:* On a staircase the bottom switch is up and the light is on. An hour later the switch is still up and the light is off. Did the switch change, or did the meaning of up change? (hint: Ask what else you'd need to know before you could say what up means.)
- *deep:* You press a switch once, but its contacts touch several times before they stay together. If you looked closely enough at a clap or a blink, would that also turn out to be many smaller things? (hint: Choose one of them and imagine that you film it slower and slower. Do you ever have to stop?)
- *deep:* A float switch stops the pump when the tank is full. Did the switch decide that, or did the person who designed it decide it years ago? (hint: Compare it with a touch-me-not who folds a leaf, and with you when you pull your hand back from something hot. Where is the deciding in each of them?)
- *deep:* A dimmed lamp is only ever fully on or fully off, and still you see it half bright. What is its real brightness, what the lamp does or what you see? (hint: Who is adding up the flashes? Would a very fast camera agree with your eyes?)
- *big:* A phone keeps a photo of your friend as a long row of on and off. Is the photo in the switches, or does it need somebody who can read them? (hint: Imagine that a machine reads the same row but expects a song.)
- *big:* People often ask questions as yes or no: right or wrong, friend or not, clever or not. Which of these really have only two answers, and which have been squeezed into two because that's easier? (hint: In a chip, engineers choose where on begins and where off ends. Who chooses it in the questions you thought of?)
- *big:* Your cells open and close millions of gates every second without asking you. Are you the one who works these switches, or are you what all the switching adds up to? (hint: Try to find one thing that you do without any gate in any cell opening or closing.)
- *big:* A switch works because of a gap with only air in it. Where else does an empty space do useful work? (hint: Look at a cup, a doorway, a flute, and the pauses between words when somebody speaks.)

## Story: The Label That Would Not Stay True
*This story is made up, and it's set in Kozhikode in Kerala. What's real is how staircase switches are wired, why nobody can label them, and how a touch-me-not folds. Shyamala shows a spare switch that isn't joined to any wire. A switch on the wall carries mains electricity, and only an electrician opens one, with the mains switched off.*

The house on Beach Road had two floors and one staircase light. Nilofer, who was nine, lived downstairs. Upstairs lived Joseph uncle, who was new, and who had bumped his knee on the stairs twice in one week.

'It is the switches,' he said. 'I can never tell which way is on.'

So Nilofer made labels. She cut four small squares of paper and wrote ON and OFF on them in green and red. She stuck ON above the bottom switch and OFF below it. The light was on and the switch was up, so that had to be right. She ran upstairs and did the same at the top.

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

After she had gone down to the pump, Nilofer stayed on the step. The light was on. Her switch downstairs was down, and so was this one. She knew that only because she had counted. If somebody pressed one of them now the light would go off, and still there would be nothing wrong with either switch.

She wrote CHANGE on a new square of paper. Then she sat a little longer, watching the touch-me-not, waiting to see the first leaflet open.

**For the parent:** A staircase switch has no on of its own. Its position means something only together with the other switch, so a label that was true in the morning can be false in the evening without anybody touching it.

- Ask: Nilofer's label was true in the morning and false in the evening, and nobody had touched it. Is there something you could say about yourself that could become false because of what somebody else does, far away?
- Ask: Is there any word, like on, tall, left or first, that is true of a thing all by itself, with nothing else to compare it with?
- Ask: Shyamala chechi says that a lot of switching goes on that no finger does. Who or what did the switching in the touch-me-not?

## Games
### g1 · Lit or Dark? A card game about switches (25 min)
- **rules:** Shuffle the 24 cards and put them in a pile with the questions up. Take turns at being the Reader. With 2 players each one reads 12 cards, with 3 players 8 cards, and with 4 players 6 cards.; The Reader takes the top card and reads the question aloud, without looking at the back. Everybody else writes LIT or DARK on a slip of paper, and you all show the slips at the same moment.; The Reader turns the card over and reads the answer. Each right guess is 1 point. If you also said a reason that fits the one on the card, you get 1 more.; If somebody guessed wrong, the card goes on the tricky pile. When the main pile is finished, play the tricky pile once, and there all points count double.; When both piles are finished, add up the points. The most points win, and if two players have the same, they share the win.; Keep pencils and slips of paper away from children under 5.
- **Printable cards: 24 circuit cards (front and back):** Two switches are in a row with a bulb. Both are closed. Lit or dark? (back: LIT. In a row, the current passes through both, and both are closed.); Two switches are in a row with a bulb. One is closed and one is open. Lit or dark? (back: DARK. In a row, one open switch breaks the loop.); Two switches are side by side with a bulb. One is open and one is closed. Lit or dark? (back: LIT. Side by side, the current can go through the closed one.); Two switches are side by side with a bulb. Both are open. Lit or dark? (back: DARK. There is no closed path for the current.); A two-way pair has both clips on A. Lit or dark? (back: LIT. The clips are on the same strip, so the loop is complete.); A two-way pair has the first clip on A and the second on B. Lit or dark? (back: DARK. The clips are on different strips, so the loop is broken.); A two-way pair has both clips on B. Lit or dark? (back: LIT. Both clips are on the same strip, whichever one it is.); A two-way pair has the first clip on B and the second on A. Lit or dark? (back: DARK. The two clips do not match.); A bulb is joined through a normally closed button. Nobody presses it. Lit or dark? (back: LIT. A normally closed button is joined while nobody presses it.); A bulb is joined through a normally closed button. Someone presses it. Lit or dark? (back: DARK. Pressing opens the gap.); A bulb is joined through a normally open button. Someone holds it down. Lit or dark? (back: LIT. Pressing closes the gap.); A bulb is joined through a normally open button. Nobody touches it. Lit or dark? (back: DARK. It rests open.); A staircase light is on. You press the top switch once. Lit or dark? (back: DARK. Pressing either switch changes the light.); A staircase light is off. You press the bottom switch once. Lit or dark? (back: LIT. Every press changes the light.); A staircase light is on. You press the bottom switch and then the top one. Lit or dark? (back: LIT. It changes twice, so it's on again.); Three switches are in a row with a bulb. Two are closed and one is open. Lit or dark? (back: DARK. In a row, all three must be closed.); Three switches are side by side with a bulb. Only one is closed. Lit or dark? (back: LIT. Side by side, one closed switch is enough.); A bulb is joined through a normally open reed switch. A magnet comes close to it. Lit or dark? (back: LIT. The magnet makes the two iron strips touch.); A bulb is joined through a float switch that closes only when the tank is full. The tank is half empty. Lit or dark? (back: DARK. The float is too low, so there's still a gap.); A closed switch is in a row with a normally closed button that nobody presses. Lit or dark? (back: LIT. Both parts of the row are closed.); A closed switch is in a row with a normally closed button that someone presses. Lit or dark? (back: DARK. Pressing opens the button, which breaks the row.); Two branches are side by side. Branch A has two switches in a row, one open and one closed. Branch B has two switches in a row, both closed. Lit or dark? (back: LIT. Branch B is complete, and that is enough.); Two branches are side by side. Branch A has two switches in a row, one open and one closed. Branch B has two switches in a row, one closed and one open. Lit or dark? (back: DARK. Each branch has an open switch, so neither is complete.); A two-way pair has both clips on A. The second clip moves to B and then back to A. Lit or dark at the end? (back: LIT. Both clips are on the same strip again.)
- **Printable score sheet: Score sheet, to copy by hand: a row for each Reader, with a column for each player's points:** Row 1. The first Reader. Points for each guesser.; Row 2. The second Reader. Points for each guesser.; Row 3. The third Reader, if there are three or four players. Points for each guesser.; Row 4. The fourth Reader, if there are four players. Points for each guesser.; Total points for each player at the end of the pile.
- **g1s1 (5 min)**  
  *Parent does:* Each card tells you about a circuit. You say if the bulb is lit or dark, and why.  
  *Parent says:* Cut out the cards, read the reminders and shuffle.  
  *Know this first:* A closed switch lets the current through, and an open one has a gap. In a row, all the switches must be closed. Side by side, one closed switch is enough.

A normally open button has a gap until somebody presses it. A normally closed button is joined until somebody presses it.

A two-way pair is the staircase kind. Each switch has a clip that is always on strip A or on strip B, and the bulb shines when both clips are on the same strip.

A float switch is moved by water. A reed switch has two iron strips that touch when a magnet comes near.  
  *Child mode:* Cut out the 24 cards. Each one has a circuit on the front, and lit or dark on the back. Read the reminders above together, because you need them for the game. Then shuffle the cards, put them in a pile with the questions up, and choose who reads first. Lit means that the bulb is shining. Whoever has the most points at the end wins.
  - Note: With younger children a grown-up does the cutting. Leave the reminders on the table while you play.
- **g1s2 (15 min)**  
  *Parent does:* Why lit? Can you say the rule in one sentence?  
  *Parent says:* Play through the pile.  
  *Child mode:* The Reader reads the top card aloud without looking at the back. Everybody else writes LIT or DARK on a slip of paper, and all of you show your slips at the same moment. Say why you think so. Then the Reader turns the card over and reads the answer. A right guess is 1 point, and a good reason is 1 more. If somebody guessed wrong, put the card on the tricky pile. Then the next player is the Reader.
  - Ask: Which rule do you use for the two-way cards? (good: It's lit when both clips are on the same strip.; It's lit when they match.)
  - Note: Take time for the reasons, they matter more than the points. If you don't agree about a card, draw the circuit and follow the current with a finger.
- **g1s3 (5 min)**  
  *Parent does:* What would help you to remember that rule next time?  
  *Parent says:* Play the tricky pile and add up.  
  *Child mode:* Play the cards on the tricky pile once more, with double points: 2 for a right guess and 2 for a good reason. Add up all the points. Which kind of card was the hardest for your family?
  - Note: The two-way cards and the ones with two branches are the hardest for most families.

## Experiments
### e1 · The Staircase Switch Test: can two switches share one light? (48 min)
- **question:** Can two switches share one light, so that either of them can always change it?
- **predict:** Before each try, guess if the bulb will shine or stay dark, and say why. First for two switches in a row, then side by side, and then for the two-way pair.
- **fair test:** You use the same two batteries, the same bulb and the same clips every time. Only the way in which the switches are joined changes, and you move only one switch at a time. Try everything twice, because a clip that touches badly can fool you once.
- **safety:** Use only the two AA batteries. Never join anything to a wall socket or a wall switch, and never open one, because mains electricity can kill. Drawing pins are sharp, so a grown-up pushes them in and covers any tip that comes through. Always keep the bulb in the loop. A lead that joins the two ends of the batteries without the bulb gets hot enough to burn you. Keep pins and batteries away from children under 5, and never use coin batteries where a small child lives, because a swallowed one burns inside the body.
- **record:** Fill in the table with your guess and with what happened, for every way the switches can stand. Then write one sentence of your own about the two-way pair. Your switches are made of cardboard and clips, so this test doesn't show you the inside of a wall switch, and you must never open one to look. What else would you like to test?
- **results table:** Joining | Switch 1 | Switch 2 | My guess: lit or dark | What happened
- **s1 (7 min) · grown-up needed**  
  *Parent does:* The paper clip will be our switch. What should happen when it touches the second pin?  
  *Parent says:* The grown-up pushes the pins in, and you put the foil and the clip under them and join the loop.  
  *Know this first:* A battery can push electricity round only if there's a whole loop: out at one end of the batteries, through the bulb, and back in at the other end. The electricity going round is called the current. If there's a gap anywhere in the loop, the current stops and the bulb is dark.

A switch is a gap in the loop that you can close and open whenever you want.

The two pins are called the contacts, because they're the pieces that get joined. The paper clip joins them, and the cardboard, which lets hardly any current through, holds them. The foil strips are only there so that your leads have something to hold on to. A clip is about 3 centimetres long, so we put the pins 2 centimetres apart, and then it reaches.

A bulb holder has two screws or two wires, one for each side of the bulb. The current goes in at one and out at the other, so you always need one lead on each. A lead is a wire with a clip at both ends.  
  *Child mode:* First make one switch. A grown-up pushes two drawing pins into a piece of doubled cardboard, 2 centimetres apart. Before each pin goes in all the way, put the end of a small foil strip under its head, so that the other end sticks out over the edge of the cardboard. Under the head of pin 1 put one end of the paper clip too. Now the clip can swing round pin 1 and reach the head of pin 2. Tape the cardboard to the table. Then make the loop with three leads: batteries to one side of the bulb, other side of the bulb to the foil of pin 1, foil of pin 2 back to the batteries.
  - Note: Pins are sharp, so you push them in. Look under the cardboard: if a tip comes through, put an eraser or a thick piece of tape over it. Pins and clips must be bare metal. Plastic or paint stops the current. An LED bulb works only one way, so if you use one and it stays dark, swap the two leads on the batteries.
- **s2 (4 min)**  
  *Parent does:* When the clip touches the pin, do we call the switch open or closed?  
  *Parent says:* Test the switch five times and make it reliable.  
  *Know this first:* When the contacts are joined, the switch is closed, because the loop is closed. When there's a gap, the switch is open. It's the opposite of a door, where closed means that you can't get through.

Metal that has been lying around gets a thin dull layer that stops some of the current. That's why rubbing helps.  
  *Child mode:* Swing the clip onto pin 2 and away again, five times, and watch the bulb. If it flickers, rub the pins and the clip with the eraser until they shine, and press the clip down with your finger. Write in the table what you saw with the clip on and with the clip off.
  - Ask: The bulb is shining. Is the switch open or closed? (good: Closed, because the clip joins the two pins and the loop is whole.)
  - Note: The bulb shines with the clip on and is dark with it off. If it still flickers, wrap a little foil round the head of pin 2.
- **s3 (7 min)**  
  *Parent does:* If only one of them is closed, what will the bulb do?  
  *Parent says:* Join the two switches in a row, guess, and try all four ways.  
  *Know this first:* In a row means one after the other in the same loop. Follow the loop with your finger. You'll go through the first switch and then through the second, and there's no other way round. We try every way twice because a clip that touches badly can fool you once.  
  *Child mode:* Make a second switch like the first one. Now join both in a row: batteries to the bulb, bulb to pin 1 of the first switch, pin 2 of the first switch to pin 1 of the second, pin 2 of the second back to the batteries. That takes four leads. There are four ways in which the two switches can stand: both closed, only the first, only the second, both open. For each one write your guess in the table first, and then try it twice.
  - Ask: What is the rule for two switches in a row? (good: Both have to be closed.; One open switch is enough to stop the current.)
  - Note: The bulb shines only when both are closed. If something else happens, press the clips down and check that no foil strips touch each other.
- **s4 (7 min)**  
  *Parent does:* Follow the loop with your finger. How many roads are there now?  
  *Parent says:* Join the two switches side by side, guess, and try all four ways.  
  *Know this first:* Side by side means that the road splits into two, with one switch on each branch, and then the two branches come together again. On some of the foil strips there are now two clips, and that's how the road splits.  
  *Child mode:* Now join the same two switches side by side. You need all five leads. Batteries to pin 1 of the first switch. Pin 1 of the first switch to pin 1 of the second. Pin 2 of the first switch to pin 2 of the second. Pin 2 of the second switch to the bulb. Bulb back to the batteries. Again there are four ways. Write your guess for each one, and then try it twice.
  - Ask: What is the rule for side by side? (good: One closed switch is enough.; The current can take either branch.)
  - Note: The bulb shines if either of the two is closed, and also if both are. Only with both open is it dark.
- **s5 (4 min)**  
  *Parent does:* You're upstairs now. Is there anything you can do with this switch to make it dark?  
  *Parent says:* Try to switch on with one and off with the other.  
  *Know this first:* On a real staircase you want to switch the light on at the bottom and off at the top, without walking back down. The next day it should also work from the top to the bottom. So either switch must always be able to change the light.  
  *Child mode:* Pretend that the first switch is at the bottom of a staircase and the second one at the top. Leave them side by side and open both, so that it's dark. Switch the light on with the first switch. Now you've climbed up, so you may touch only the second switch. Can you switch the light off with it? Look at your table and say if it would work with the two in a row.
  - Note: It can't be done. Side by side, the first switch stays closed and the bulb goes on shining. In a row, the first switch alone doesn't light the bulb at all. Give your child time to try everything before you go on.
  - Think: What would a switch have to do so that moving it always changes the light?
- **s6 (9 min) · grown-up needed**  
  *Parent does:* This clip will always lie on A or on B. So where is its off?  
  *Parent says:* The grown-up pushes in three pins on each piece, and you add the clips and the two long strips.  
  *Know this first:* This is a two-way switch. The clip at C can swing to A or to B, and you always leave it on one of them. So it never simply switches off. It chooses which of the two long strips the current takes.

We call the pins A, B and C only so that we can talk about them. C is the one where the clip is fastened. If the two long strips touched each other, there would be only one road, and the switches would have nothing to choose. The clip is about 3 centimetres long, so from C it reaches A or B, which are 2 centimetres away, and because A and B are 2 and a half centimetres apart it can never sit on both.  
  *Child mode:* Make two new switches with three pins each. Put two pieces of doubled cardboard side by side. On each one, pin C goes near the outer edge, and pins A and B go near the inner edge, A further away from you and B nearer to you. C is 2 centimetres from A and 2 centimetres from B, and A and B are 2 and a half centimetres apart. Hook a clip under pin C on each, with a small foil strip. Put one long foil strip from pin A on the left to pin A on the right, and the other from pin B to pin B. They must not touch. Then three leads: batteries to the bulb, bulb to C on the left, C on the right back to the batteries.
  - Note: You push the pins in, and check again that no tip comes through below. Cut the long strips 3 centimetres wide and fold them in three, so they're 1 centimetre wide and don't tear. If the foil is a nuisance, use two leads and clip them to short foil strips at the A and B pins. Keep the bulb in the loop, because without it the leads get hot.
- **s7 (7 min)**  
  *Parent does:* Follow the current with your finger before you guess. Does it get all the way round?  
  *Parent says:* Guess and try all four ways of the pair.  
  *Know this first:* To guess, start at the batteries and follow the road: through the bulb, to C on the left, along the clip to A or B, and along that long strip to the other side. Is there a clip waiting at the other end?  
  *Child mode:* There are four ways in which the two clips can stand: A and A, A and B, B and B, B and A. The first letter is the left switch and the second is the right one. Write a guess for each, then try it twice and write down what the bulb did. Then look at your four results and find one rule that fits them all.
  - Ask: When does the bulb shine? (good: When both clips are on the same strip.; When the two switches match.)
  - Ask: The left clip is on A. Can you tell from that alone if the bulb is shining? (good: No, it depends on the other one too.)
  - Note: The bulb shines with A and A and with B and B, and it's dark with A and B and with B and A. So it shines when the two match. If it stays dark with A and A, press the clips and the foil under the pins.
- **s8 (3 min)**  
  *Parent does:* Is there a move that doesn't change anything?  
  *Parent says:* Play the staircase with the two-way pair.  
  *Know this first:* The left switch is the one at the bottom of the stairs, and the right switch is the one at the top. We start with the clips on different strips, because then the stairs are dark and you have a reason to switch on.  
  *Child mode:* Now do the staircase with the pair. Put the left clip on A and the right one on B. Switch on at the bottom by moving the left clip. Climb up, and switch off at the top by moving the right clip. Then move the left one again, and then the right one again. What does every move do?
  - Note: Every move changes the light, whichever clip it is. Real staircase switches work in this way, with three screws for wires inside. They carry mains electricity, which can kill, so nobody in the family opens one to look.
  - Think: The bottom switch is where you left it, and still the light has gone off. What must have happened at the top?

## Activities
### a1 · A switch from a clothes peg (20 min)
- **record:** Draw the peg at rest and squeezed. Write closed or open beside each drawing, and say if the peg is normally open or normally closed.
- **a1s1 (6 min)**  
  *Parent does:* Each jaw gets its own piece of foil. Where will the two pieces touch?  
  *Parent says:* Wrap foil round each jaw.  
  *Know this first:* A battery can push electricity round only if there's a whole loop: out at one end of the batteries, through the bulb, and back in at the other end. The electricity going round is called the current. If there's a gap anywhere in the loop, the current stops and the bulb is dark.

A switch is a gap in the loop that you can close and open whenever you want.

This switch is made from a clothes peg. Foil is metal, and a current goes through metal easily. The wood of the peg hardly lets any through. So the current can get from one jaw to the other only where foil touches foil.  
  *Child mode:* Tear off two pieces of kitchen foil, each about as big as your palm, and fold each one into a flat strip about 2 centimetres wide. Wrap one strip round the tip of one jaw of the peg and the other strip round the tip of the other jaw. Let one end of each strip stick out to the side, because you'll clip a lead to it. Put tape on the outside to hold them, so that bare foil meets bare foil when the peg closes. Keep the two pieces of foil apart everywhere else.
  - Note: If the foil tears, fold it once more. The two pieces should touch only at the tips of the jaws, and not at the metal spring.
- **a1s2 (7 min)**  
  *Parent does:* Guess first. Nobody is touching the peg. What will the bulb do when the last lead goes on?  
  *Parent says:* Join the batteries, the peg and the bulb in one loop, guess, and then squeeze and let go.  
  *Know this first:* A bulb holder has two screws or two wires, one for each side of the bulb. The current goes in at one and out at the other, so you always need one lead on each. A lead is a wire with a clip at both ends.

Always keep the bulb in the loop. If a lead goes straight from one end of the batteries to the other, far too much current flows, and the lead and the batteries get hot enough to burn you.  
  *Child mode:* Now make the loop with three leads. Clip the first from one end of the batteries to the foil on one jaw. Clip the second from the foil on the other jaw to one side of the bulb. Before you clip the last one, guess what the bulb will do. Then clip the third lead from the other side of the bulb to the other end of the batteries, and look. Now squeeze the peg so that it opens, let go, and do that five times.
  - Ask: What does your hand do to the loop when it squeezes? (good: It pulls the two pieces of foil apart, so there's a gap.; It opens the switch.)
  - Note: The bulb should shine while the peg is at rest and go dark while it's squeezed. If it stays dark, press the jaws together, flatten the foil and check each clip. An LED bulb works only one way, so if you have one, swap the two leads on the batteries.
- **a1s3 (7 min)**  
  *Parent does:* The peg is squeezing as hard as before. So what has the cardboard changed?  
  *Parent says:* Slide cardboard in, pull it out, and draw the peg.  
  *Know this first:* When the metal pieces of a switch touch, we say that the switch is closed, because the loop is closed. When they're apart, we say it's open. A switch that is closed while nobody touches it is called normally closed, and one that has a gap while nobody touches it is called normally open.

Cardboard lets hardly any current through. A material like that is called an insulator.  
  *Child mode:* Let the peg rest. Slide a strip of cardboard between the jaws, so that it sits between the two pieces of foil, and look at the bulb. Then pull the cardboard out quickly and look again. Draw the peg twice, at rest and squeezed, and write closed or open beside each drawing. Then think of a place where you could use a switch that works when something is pulled out.
  - Ask: Is the peg by itself normally open or normally closed? (good: Normally closed, because the foil touches when nobody squeezes.)
  - Note: The peg by itself is normally closed, because its spring holds the foil together. With the cardboard in, the switch rests with a gap, and pulling the cardboard out closes it. A toy or an alarm with a strip that you pull out works like that.
  - Think: A bag should ring when somebody takes it away. How could you use the peg, the cardboard and a string for that?
### a2 · A tilt switch with a foil ball (20 min)
- **record:** Write how far you had to tip the box. Draw the box with the ball in the corner, and mark the two places where the ball touches foil.
- **a2s1 (8 min)**  
  *Parent does:* Two strips, and they don't touch. What could join them?  
  *Parent says:* Put one foil strip on the floor and one on the wall, and make a foil ball.  
  *Know this first:* A battery can push electricity round only if there's a whole loop: out at one end of the batteries, through the bulb, and back in at the other end. The electricity going round is called the current. If there's a gap anywhere in the loop, the current stops and the bulb is dark.

A switch is a gap in the loop that you can close and open whenever you want.

Here the gap is between two strips of foil, one on the floor of the box and one on the wall. Foil is metal, so a current goes through it easily. We put the second strip on the wall because a ball touches a flat floor at only one place. When the ball lies in the corner it touches the floor at one place and the wall at another.  
  *Child mode:* You need a small box with sides at least 2 centimetres high. Make two foil strips, each about 12 centimetres long, 2 centimetres wide and folded double. Tape the first one across the floor of the box, half a centimetre away from one of the short walls, so that it can't touch the strip that goes on the wall. Tape the second one on the inside of that same wall. The two strips must not touch each other. Let one end of each strip stick out of the box, one on the left and one on the right. Now squeeze some foil into a ball as big as a large marble, as hard and as round as you can, and put it in the box.
  - Note: Check that there's a clear gap between the strips. The tape should hold them only at the sides, so that bare foil is left in the middle where the ball comes.
- **a2s2 (7 min)**  
  *Parent does:* Nobody will press anything. What is going to move here?  
  *Parent says:* Join the strips, the batteries and the bulb, and tip the box.  
  *Know this first:* A bulb holder has two screws or two wires, one for each side of the bulb. The current goes in at one and out at the other, so you always need one lead on each. A lead is a wire with a clip at both ends.

Keep the bulb in the loop the whole time. A lead straight from one end of the batteries to the other gets hot enough to burn you.  
  *Child mode:* Make the loop. Clip a lead from one end of the batteries to the first strip. Clip another from the second strip to one side of the bulb, and a third from the other side of the bulb to the other end of the batteries. Hold the box so that the ball is at the far end. Now guess what will happen, tip the box slowly until the ball rolls to the strips, and look at the bulb. Do it three times, and notice how far you have to tip it.
  - Ask: What closes this switch? (good: The ball, when it touches both strips.; Tipping the box. No finger presses anything.)
  - Note: When the ball lies in the corner and touches both strips, the bulb shines. If it only flickers, tip the box a little further so that the ball presses harder, or make the ball smoother by rolling it on the table. This is called a tilt switch.
- **a2s3 (5 min)**  
  *Parent does:* What should happen to a hot room heater when somebody knocks it over?  
  *Parent says:* Think of two uses for a tilt switch.  
  *Know this first:* Your switch has a gap while it stands straight, and tipping it closes the gap. That's called normally open.  
  *Child mode:* Think of one thing that should switch on when it's tipped, and one that should switch off when it's tipped. Draw one of them and show where the ball is before and after.
  - Tried it? See why: You could also build one where the ball lies on the strips at first and rolls away when it's tipped. That one is normally closed.
  - Note: Some room heaters go off when they fall over, so that they don't burn the floor. They need the normally closed kind. Any answer is good if your child can say what the ball does.
  - Think: A lamp should go off when it falls over. Should its tilt switch be normally open or normally closed?
### a3 · Cup patterns: how much can a row of switches say? (20 min)
- **record:** Make a table with the number of cups and the number of patterns. Write the rule that you found, and one letter or word in cup patterns.
- **a3s1 (7 min)**  
  *Parent does:* How many ways will there be with three cups? Guess first.  
  *Parent says:* Find all the patterns of one, two and three cups.  
  *Know this first:* A switch can only be on or off. We use a row of cups because you can see all the switches at once. One way in which the whole row can stand is called a pattern. Up-down and down-up are two different patterns, because the left cup and the right cup aren't in the same place.  
  *Child mode:* Each cup is a switch. Standing up means on, and upside down means off. Put out one cup. There are two ways for it to stand, so write down 2. Now take two cups in a row, left and right. Find all the ways in which the two can stand, and write each way as two letters, U for up and D for down. Guess how many ways there are with three cups, and then find them all.
  - Note: Two cups have 4 patterns (UU, UD, DU, DD) and three cups have 8. If some are missing, keep the first cup as it is and try everything with the others, and then turn the first cup over and do it again.
- **a3s2 (5 min)**  
  *Parent does:* Why should one more cup change the number like that?  
  *Parent says:* Find the rule and use it for four and five cups.  
  *Know this first:* Here is a way to see why there's a rule.  
  *Child mode:* Write your three numbers in a row. What happens to the number each time you add a cup? Use that to say how many patterns four cups have, and how many five cups have. Then check the four by writing down all the patterns.
  - Ask: How many patterns do five cups have? (good: 32, because it doubles each time: 2, 4, 8, 16, 32.)
  - Tried it? See why: Take all the patterns of two cups and put a third cup beside them. Every old pattern can have the new cup up, and it can also have it down.
  - Note: Each new cup doubles the number, so four cups have 16 patterns and five cups have 32. Eight switches have 256.
- **a3s3 (8 min)**  
  *Parent does:* Could they read your letter without the table?  
  *Parent says:* Send a letter with five cups.  
  *Know this first:* A code is a list that people agree on. We need 26 patterns for the 26 letters from A to Z. Four cups have only 16 patterns, which is too few, and five cups have 32, so we take five. We chose which pattern means which letter, and any other list would work too, as long as both of you use the same one. U is up and D is down:

A UUUUU, B UUUUD, C UUUDU, D UUUDD, E UUDUU, F UUDUD, G UUDDU, H UUDDD, I UDUUU, J UDUUD, K UDUDU, L UDUDD, M UDDUU

N UDDUD, O UDDDU, P UDDDD, Q DUUUU, R DUUUD, S DUUDU, T DUUDD, U DUDUU, V DUDUD, W DUDDU, X DUDDD, Y DDUUU, Z DDUUD  
  *Child mode:* Use the code table. Choose the first letter of your name, and set up five cups in a row in its pattern. Another person sits on the same side of the table as you, looks at the cups and finds the letter. Then swap. If you like, send a whole short word, one letter after the other.
  - Note: A phone does the same, with tiny switches and a much longer list. If the reader sits on the opposite side, left and right are swapped and the letter comes out wrong.
  - Think: Is the letter in the cups, or does it need somebody who knows the code?

## Projects
### p1 · The switch hunt: what moves each switch in your home? (65 min, 3 days)
- **record:** Make a table with the name of each switch, a drawing, what moves it, and if it's normally open, normally closed or stays where you leave it. Write down which ones you couldn't test, and why.
- **schedule:** day 1: Walk round your home and draw 10 switches or buttons. Don't open any of them. (20 min); day 2: Press the switches with a grown-up, with dry hands. Then sort all 10 by what moves them. (20 min); day 3: Sort them again into normally open and normally closed, and design a better one. (25 min)
- **p1s1 (20 min)**  
  *Parent does:* How many switches do you think we have at home? Shall we count?  
  *Parent says:* Find and draw 10 switches.  
  *Know this first:* A switch is a place where the loop of an electric circuit can be closed and opened. When it's closed the current goes round, and when it's open there's a gap and everything stops. Some switches don't look like switches, because a door or the heat works them and not a finger.  
  *Child mode:* Walk round your home and find 10 switches or buttons. Draw each one and write its name beside it. Look at the doorbell, the torch, the remote, the fridge door, the fan, the lift and the gate. Today you only look and draw. Never open a switch or anything that has a plug, and never put anything into a socket.
  - Note: Wall switches and sockets carry mains electricity, which can kill. Let your child draw them from a step away. An iron, a fridge and a water pump switch by themselves, so they count too.
  - Wait: Come back to this on day 2
- **p1s2 (20 min) · grown-up needed**  
  *Parent does:* Is it always a finger that moves the switch?  
  *Parent says:* Sort the switches by what moves them.  
  *Know this first:* Inside a switch, something has to push two pieces of metal together or pull them apart, and we call that the mover. It can be a finger. But a door that shuts can also push, water that rises can lift something, and some metal strips bend when they get hot.  
  *Child mode:* Today you can press them, with a grown-up beside you. Dry your hands first. Ask before you press a wall switch, a doorbell or the little button at the fridge door. If you get a yes, press it the way you do every day, and watch what changes. Don't open anything to look inside. Things with a plug stay shut, always. What moved each switch? Make a table with a column for each mover: finger, door, tipping, water, heat, light, magnet. Put each of your 10 switches in the right column.
  - Note: Pressing a wall switch or the little button at the fridge door with dry hands is what we all do every day, so it's fine when you say yes. But nothing with a plug is ever opened, and only battery things are taken apart or wired. If a switch is cracked, loose, hot or crackling, nobody presses it until an electrician has seen it. Some newer fridges have no button, because a magnet does it. Your child can't see what moves the switch in an iron or a water pump, so help there: it's heat in the iron, and water or a finger at the pump.
  - Wait: Come back to this on day 3
- **p1s3 (25 min)**  
  *Parent does:* What should happen when nobody is there to press it?  
  *Parent says:* Sort the switches again and design a better one.  
  *Know this first:* A normally open switch has a gap while nobody touches it, like a doorbell button. A normally closed switch is joined while nobody touches it, and a press opens it, like the button for the light in a fridge. The shut door presses that button all the time, and that's why it's dark inside.  
  *Child mode:* Sort your 10 switches once more, now into normally open and normally closed. For each one ask: if nobody touches it, is there a gap? For a switch that stays where you leave it, like a wall switch, write stays. Then choose one switch that could be better, and draw your own design. Write what moves it and what happens when nobody touches it.
  - Note: A wall switch or a torch button stays where you leave it, so it's neither. A doorbell, a remote and a lift button are normally open.
  - Think: Which switch at home would you most like to change, and how?

## Challenges
### ch1 · A tank-full alarm: a bulb that tells you when the water reaches the line (40 min)
- **problem:** Build a float switch that changes a bulb when the water in a container reaches a line. There's more than one good way to do it.
- **your turn:** Build your own float switch from things at home. What did you have to change so that it worked every time? And what would a tank on a roof need that your container doesn't?
- **constraints:** Use only the two AA batteries, and keep them, the bulb and the leads dry.; The switch must close when the water reaches your line, and open again when the water goes down.; Fill and empty the container at least three times to test it.; Foil has to touch foil. The water itself must not carry the current.
- **general:** A float with foil on top that rises against two foil strips under a bridge.; A float with a straw that goes through a hole in the bridge and lifts a flap off two contacts.; A float at one end of a cardboard lever, with a foil tip at the other end that touches a contact when the lever tips.
- **creative:** A float that pulls a clothes-peg switch with a thread that runs over a pencil.; A switch that puts the light on when the water is too low.; Two floats, one low and one high, so that the bulb shines only while the water is between the two lines.
- **ch1s1 (10 min)**  
  *Parent does:* Water can't press a button. So what could it do to a switch?  
  *Parent says:* Think of a switch that water can work, and draw it.  
  *Know this first:* A battery can push electricity round only if there's a whole loop: out at one end of the batteries, through the bulb, and back in at the other end. The electricity going round is called the current. If there's a gap anywhere in the loop, the current stops and the bulb is dark.

A switch is a gap in the loop that you can close and open whenever you want.

Your switch needs a gap too, and it has to close without any finger. Water can't press a button. We call a thing like that a float. How the float closes the gap is for you to find out, and there's more than one way. Why is the line 3 centimetres below the rim? So that there's still room before the water spills over.  
  *Child mode:* Draw a line on the container, 3 centimetres below the rim. When the water reaches it, your bulb should come on. Now look at your things: the closed box, the foil, the cardboard, the tape and the straw. Somewhere in your switch, foil has to touch foil when the water gets to the line, and come apart again when the water goes down. What will the water move? Where does the foil go, and what holds it there? Draw two different ideas with arrows for everything that moves, and then choose the one you want to build.
  - Tried it? See why: When water rises, it lifts whatever floats on it, and a small box that's shut tightly floats very well.
  - Note: Give your child time, and don't show a design yet. If nothing comes after five minutes, ask: what goes up when the water goes up? And then: what could ride on top of it? If they're still stuck, here is one way that works. Lay a strip of cardboard across the container like a bridge. Tape two strips of foil under it, 1 centimetre apart, and let one end of each stick out at the side for the leads. Tape a square of cardboard covered with foil on top of the closed box. When the box floats up, its foil joins the two strips. The container should be only a little wider than the box, so that it can't drift away. Stand everything on a tray.
- **ch1s2 (15 min)**  
  *Parent does:* How can you make it switch a little earlier, or a little later?  
  *Parent says:* Build your switch, fill slowly, and set it to your line.  
  *Know this first:* A bulb holder has two screws or two wires, one for each side of the bulb. The current goes in at one and out at the other, so you always need one lead on each. A lead is a wire with a clip at both ends.

The foil must do the switching, and not the water. Water from the tap lets a little current through as well, so keep the strips and the clips dry.

Keep the bulb in the loop, because a lead straight from one end of the batteries to the other gets hot.  
  *Child mode:* Build your switch while the container is still empty. Move the part that floats up with your hand. Does foil touch foil, and does it come apart again? Now join the loop with three leads: from the batteries to one side of your gap, from the other side of the gap to the bulb, and from the bulb back to the batteries. Put the batteries and the bulb an arm's length away from the water. Pour slowly, and stop as soon as the bulb comes on. Is the water at your line? If it's too early or too late, what could you make higher or lower? Change one thing and try again. Then take some water out with a cup and see if the switch opens again. Do it three times.
  - Note: Two AA batteries are safe near water. Anything that's plugged into the wall is not, so keep chargers and lamps away from the table. If the bulb comes on too early, the foil on the float sits too high, so less cardboard under it helps, and if it's too late, more. If it flickers, flatten the foil.
- **ch1s3 (10 min)**  
  *Parent does:* Which one would you want for a pump that fills a tank?  
  *Parent says:* Make a switch that opens when the water reaches the line.  
  *Know this first:* A switch that closes when something happens is called normally open. One that is closed at first and opens when something happens is normally closed. A real water tank needs the second kind. The pump should run while the tank is not full, and stop when it is.  
  *Child mode:* Now make it work the opposite way. The bulb shines while the container is filling, and it goes off when the water reaches the line. So this time foil touches foil from the start, and the rising water has to take the two apart. How could it do that? Draw your idea first, then build it and test it three times. You can change your first switch or start a new one.
  - Note: If your child is stuck, ask what the float could lift away. One way: cut a hole in a cardboard bridge, and tape a straw upright onto the float, so that it comes up through the hole. On top of the bridge lay a small flap of cardboard, with foil on its underside, across two strips of foil. Tape the flap along one edge only, so that it works like a lid, and the straw pushes it up. If the straw leans, make the hole smaller.
- **ch1s4 (5 min)**  
  *Parent does:* What would have to be different in a real tank on a roof?  
  *Parent says:* Draw it, explain it and make it better.  
  *Know this first:* People who design things test them again and again, and change only one thing at a time. If you change two things at once, you can't tell which of them helped.  
  *Child mode:* Draw your best switch. Use arrows to show what moves, and write where the gap is. Show it to somebody and let them tell you what will happen when the water rises. Then change one thing that makes it better, and test it again.
  - Note: A real switch has to work for years, in rain and heat, and its contacts are closed up so that they stay dry.
  - Think: Does your switch decide anything, or is it all done by the water?

## Worksheets
### Switches and the two ways to rest (core) (core, 15 questions)
1. (mcq) A normally open button has a gap while nobody touches it. A normally closed one is joined while nobody touches it. A bell rings only while you hold its button down. Which kind is the button?  
   Options: Normally closed / Normally open / Neither, because it has no gap  
   **Answer:** Normally open. *Why:* The bell is quiet while nobody presses, so there must be a gap. With a normally closed button it would ring until you pressed.
2. (fill) When a switch is closed, the loop is ____ (whole or broken).  
   **Answer:** ['whole']. *Why:* The pieces of metal touch, so the current can go all the way round.
3. (truefalse) An open switch means the light is on.  
   **Answer:** False. *Why:* False. Open means that there's a gap. The current can't get across, so the light is off.
4. (match) Match each part of a hand-made switch to its job.  
   **Answer:** the contacts → the pieces of metal that touch; the mover → brings the contacts together or takes them apart; the insulator → keeps the current away from your hand; the spring → holds the mover where it rests. *Why:* In a paper clip switch the contacts are the pins, the mover is the clip and the insulator is the cardboard. Most bought switches have a spring as well.
5. (sort) Nobody is touching these. Which have a gap, and which are joined? Sort them.  
   **Answer:** a doorbell button → Normally open; the button for a fridge light → Normally closed; a key on a keyboard → Normally open; a burglar alarm loop of wire → Normally closed; a car's door-light button → Normally closed. *Why:* The ones with a gap are closed by a press. The ones that are joined are opened, by the shut door or by a thief who cuts the wire.
6. (order) Every switch can be on or off. One way in which a row of switches can stand is a pattern. Put these in order from the fewest patterns to the most.  
   **Answer:** ['One switch', 'Two switches', 'Three switches', 'Four switches']. *Why:* Each new switch doubles the number of patterns, so it goes 2, 4, 8, 16.
7. (write) A friend's torch flickers, and the friend says that the batteries must be empty. What else could it be, and what would you try first?  
   **Answer:** A loose or dull contact. Try rubbing the contacts with an eraser and screwing the cap on firmly.. *Why:* A good answer looks at the place where metal touches metal, and tries that before buying new batteries.
8. (draw) Draw two switches in a row with a battery and a bulb. Both are closed. Draw arrows for the current.  
   **Answer:** One loop with the battery, two closed switches and the bulb, and arrows all the way round.. *Why:* In a row the current goes through one switch after the other.
9. (mcq) Two switches are side by side, and each can be open or closed. That makes four ways. In how many of them does the bulb shine?  
   Options: 1 / 2 / 3 / 4  
   **Answer:** 3. *Why:* One closed switch is enough. Only when both are open is it dark, so the bulb shines in 3 of the 4.
10. (perspective) Should a door alarm have a switch that is normally open or normally closed? Read what two people think.  
   **Answer:** Both can be right. The closed loop notices a cut wire but uses some current. The open one saves the batteries, but nobody notices when the wire is cut.. *Why:* Each of them is better at one thing and worse at another, so it depends on what matters most to you.
11. (truefalse) A switch always needs a finger to work.  
   **Answer:** False. *Why:* False. Water, heat, a magnet or a door can also bring the contacts together.
12. (mcq) A float is something light that swims on water. What moves the float switch in a water tank?  
   Options: The rising water / A finger / The weight of the pump  
   **Answer:** The rising water. *Why:* The float goes up with the water, and at the right height it moves the contacts.
13. (count) A staircase has two switches, and each of them can be up or down. In how many ways can the two stand?  
   **Answer:** 4. *Why:* The first can be up or down, and for each of these the second can be up or down. So it's 2 x 2 = 4.
14. (fill) A switch that has a gap until you press it is called normally ____.  
   **Answer:** ['open']. *Why:* Open means that there's a gap, and normally means while nobody touches it.
15. (odd) Which one is the odd one out, and why? A doorbell, a lift button, the button for a fridge light, a key on a keyboard.  
   **Answer:** The button for the fridge light, because it's joined while nobody presses it. The other three have a gap until somebody presses.. *Why:* The shut door presses the fridge button and opens it, and so the light goes off.
### Pairs, patterns and tiny switches (stretch) (stretch, 15 questions)
1. (mcq) Logic looks at the small words and, or and not. A lift moves only if the door is shut and somebody has pressed a button. Which of the three words is this rule about?  
   Options: And / Or / Not  
   **Answer:** And. *Why:* Both things have to be true. Two switches in a row follow the same rule.
2. (fill) One switch has 2 patterns, on and off. Each new switch doubles the number. So eight switches have ____ patterns.  
   **Answer:** ['256']. *Why:* 2, 4, 8, 16, 32, 64, 128, 256. That's eight steps.
3. (truefalse) In a two-way pair, the position of one switch alone tells you whether the light is on.  
   **Answer:** False. *Why:* False. The light is on when the two switches match, so you have to know both.
4. (mcq) The staircase light is on. You press the top switch, then the bottom one, then the top one again. Is the light on or off?  
   Options: On / Off / It depends on which way the switches began  
   **Answer:** Off. *Why:* Every press changes the light. So it goes off, on, off.
5. (match) Match each switch to what moves it. (A reed switch has two thin iron strips. A thermostat keeps an iron at the right heat.)  
   **Answer:** a float switch → rising water; a reed switch → a magnet nearby; a thermostat → heat; a tilt switch → tipping over. *Why:* A switch can be moved by anything that is able to push or pull its contacts.
6. (order) Put these in order from the slowest to the fastest. (A relay is moved by an electromagnet, and in a transistor nothing moves.)  
   **Answer:** ['A finger flipping a wall switch', 'A relay', 'A transistor in a phone chip']. *Why:* A finger needs a good part of a second. The strip in a relay needs a few thousandths of a second. In a transistor nothing has to swing, so it can switch billions of times in a second.
7. (sort) Is it electricity that works these switches, or something else? Sort them.  
   **Answer:** a relay in a fridge → Moved by electricity; a doorbell button → Moved by something else; a transistor in a phone chip → Moved by electricity; a float in a tank → Moved by something else; a relay for a car horn → Moved by electricity. *Why:* In a relay a small current makes a magnet, and a transistor needs only a small voltage. The doorbell is pressed by a finger and the float by water.
8. (write) A friend says that a transistor is just a tiny relay. Write one thing that's the same and one that's different.  
   **Answer:** In both of them a little electricity switches another current. In a relay a strip moves, and in a transistor nothing does.. *Why:* A good answer says what both do, and how they do it differently.
9. (draw) Draw a pair of two-way switches on a staircase with the two wires between them. Draw them so that the light is on.  
   **Answer:** Two switches with three contacts each, two wires between them, and both switches on the same wire.. *Why:* The light is on when both have chosen the same wire.
10. (perspective) Many phone screens are dimmed by switching the light fully on and fully off, hundreds of times a second. Is a screen like that really half on?  
   **Answer:** Both can be right. One describes what the lamp does, and the other what the eyes make of it when they add up the flashes.. *Why:* The lamp does one thing and the eye does another, so there are two honest ways to describe it.
11. (mcq) How many patterns can four switches make?  
   Options: 8 / 12 / 32 / 16  
   **Answer:** 16. *Why:* Each new switch doubles the number: 2, 4, 8, 16.
12. (truefalse) With a relay, a small current can switch a large one.  
   **Answer:** True. *Why:* True. The small current only has to make the magnet. The large one goes through the contacts that the magnet closes.
13. (count) Ten switches make 1,024 patterns. How many patterns do twelve switches make?  
   **Answer:** 4096. *Why:* Each new switch doubles the number. Eleven switches have 1,024 x 2 = 2,048 patterns, and twelve have 2,048 x 2 = 4,096.
14. (fill) An ion channel is a gate in the skin of a living cell. It lets ions through when it's open and stops them when it's ____.  
   **Answer:** ['closed']. *Why:* Ions are atoms with an electric charge. An open gate lets them stream through, and a closed one keeps them out.
15. (mcq) A buzzer is joined to three switches side by side. Two are open. Can the buzzer sound?  
   Options: No, because two are open / Only if all three are closed / Yes, if the third is closed  
   **Answer:** Yes, if the third is closed. *Why:* Side by side, one closed switch is enough, whatever the others do.
### Counting, logic and open questions (challenge) (challenge, 15 questions)
1. (mcq) Three switches are in a row. A fourth one is side by side with that whole row. The four switches can stand in 16 ways. In how many does the bulb shine?  
   Options: 8 / 9 / 11 / 12  
   **Answer:** 9. *Why:* If the fourth is closed the bulb shines, whatever the other three do, and they can stand in 8 ways. If the fourth is open, all three in the row must be closed, and that's 1 way more. 8 + 1 = 9.
2. (truefalse) The pair on a staircase follows the rule and.  
   **Answer:** False. *Why:* False. And means that both must be closed. The staircase light is on whenever the two match, so both on A and both on B.
3. (write) Explain why every press of a two-way switch changes the light.  
   **Answer:** A press moves one of the two switches. If they matched before, now they don't, and if they didn't match, now they do. The light is on when they match.. *Why:* A good answer uses the rule that the light is on when the two match.
4. (fill) Seven switches in a row have ____ patterns.  
   **Answer:** ['128']. *Why:* Each new switch doubles the number: 2, 4, 8, 16, 32, 64, 128.
5. (match) And, or and not are the three basic words of logic. Match each one to a circuit that works like it.  
   **Answer:** and → two switches in a row; or → two switches side by side; not → a normally closed button. *Why:* In a row, the first and the second must be closed. Side by side, the first or the second is enough. With a normally closed button the light is on while it's not pressed.
6. (mcq) Some fan regulators let the current through for only a part of each moment, many times a second. What do they do to the current?  
   Options: Make it flow backwards / Make it half as strong all the time / Switch it on and off very fast  
   **Answer:** Switch it on and off very fast. *Why:* They work like a very fast switch. The longer the current is on each time, the faster the fan turns.
7. (order) A relay is a switch that is moved by an electromagnet. Put the steps in order.  
   **Answer:** ['A small current flows in the coil', 'The iron in the coil becomes a magnet', 'The magnet pulls an iron strip', 'The contacts touch and the second circuit is closed']. *Why:* Each step makes the next one happen.
8. (odd) Which is the odd one out, and why? A relay, a transistor, an ion channel, a paper clip switch.  
   **Answer:** The paper clip switch, because a finger moves it. (You could also say the ion channel, because it's in a living cell and people didn't build it.). *Why:* More than one answer can be right, if the reason is good.
9. (perspective) A cell uses a gene by reading it. Is a gene in one cell simply on or off?  
   **Answer:** The picture of a switch is good for many cells together, and single cells show the bursts. You could watch one cell for a long time.. *Why:* It depends on how closely you look.
10. (write) Find one thing at home that decides something with only yes or no. What is the question it asks?  
   **Answer:** For example a fridge that asks if it's cold enough, or an iron that asks if it's hot enough.. *Why:* A good answer says what is being noticed, what gets switched, and the yes-or-no question between them.
11. (draw) Make a table of the four ways in which a two-way pair can stand, with A and B. Put a star where the light is on.  
   **Answer:** A-A, A-B, B-B and B-A, with stars at A-A and B-B.. *Why:* The stars are where the two switches match.
12. (mcq) The contacts of a switch bounce, so they touch several times before they stay together. A chip looks at the switch a million times a second and has not been told to wait. You press once. What might the chip do?  
   Options: Count several presses / Count no presses / Count exactly one press  
   **Answer:** Count several presses. *Why:* The chip is fast enough to see every single touch, and it takes each one for a press.
13. (truefalse) Some lamps are dimmed by switching them on and off very fast. While such a lamp looks half bright, it's standing still halfway between on and off.  
   **Answer:** False. *Why:* False. It goes from fully on to fully off and back, and your eyes add up the flashes.
14. (count) A switch bounces for 3 thousandths of a second. A chip looks at it 1,000 times in each thousandth. How often does the chip look during the bouncing?  
   **Answer:** 3000. *Why:* 3 thousandths with 1,000 looks in each makes 3 x 1,000 = 3,000.
15. (write) Write down a question about switches that nobody can answer yet. How could somebody begin to test it?  
   **Answer:** For example: how small can a switch be and still work? You could build smaller and smaller ones until they stop working.. *Why:* A good answer asks something that is really open, and has a first step.

## Videos
- **The Power of Circuits! | Technology for Kids | SciShow Kids** (SciShow Kids, 5 min) id `HOFp8bHTN30`: You see how a switch opens and closes a loop. *Check:* 
- **How does a transistor work as a switch | What is the application of transistor as a switch** (Jan visual physics, 3 min) id `oE1_CO4bpHI`: You see how a small voltage on a transistor lets a current through, with nothing moving. *Check:* 
- **Ion Channels Explained With Fun Animations!** (The Artful Medic, 2 min) id `jTrGwO6CwZQ`: You see how the gates in the skin of a nerve cell open and close while a signal runs along. *Check:* 

## Quiz
1. (mcq) A torch is shining in your hand. What is its switch like?  
   Options: It's open, because the light is on / It's closed, because the loop is whole / It has no gap, so it isn't a switch  
   **Answer:** It's closed, because the loop is whole. *Why:* In a closed switch the metal pieces touch, so the loop is whole and the current goes round. If you said open, you were probably thinking of a door.
2. (mcq) A friend unscrews a bulb a little in its holder, and it goes dark. What has your friend made?  
   Options: A smaller bulb / A closed switch / A stronger push in the loop / A gap, like an open switch  
   **Answer:** A gap, like an open switch. *Why:* The bulb no longer touches the metal in the holder, so there's a gap in the loop. You could use that as a switch.
3. (mcq) You build a paper clip switch and the bulb stays dark. The clip has a coloured plastic coat. What is wrong?  
   Options: The plastic is an insulator, so no current gets from the pin into the clip / The clip is too long / The plastic uses up the push of the batteries / The pins are made of metal  
   **Answer:** The plastic is an insulator, so no current gets from the pin into the clip. *Why:* Plastic lets hardly any current through. If you scrape it off where the clip touches the pins, metal touches metal and it works.
4. (mcq) Which part of a switch keeps the current away from your hand?  
   Options: The mover / The contacts / The plastic or cardboard around it / The wires  
   **Answer:** The plastic or cardboard around it. *Why:* Plastic and cardboard are insulators. You touch only them, while the current goes through the metal.
5. (mcq) A torch has new batteries but shines only when you shake it. What is the most likely reason?  
   Options: The batteries are too strong / The bulb is too bright / Its button is normally open / A contact is loose or dull  
   **Answer:** A contact is loose or dull. *Why:* Shaking makes the loose contacts touch for a moment. Clean them and make sure that they press together firmly.
6. (mcq) A plug at home feels hot and crackles. What do you do?  
   Options: Stay away and tell a grown-up at once / Push it in harder / Rub its pins with an eraser / Pull it out with a wet hand  
   **Answer:** Stay away and tell a grown-up at once. *Why:* A bad contact in a plug can start a fire, and mains electricity can kill. A grown-up can switch it off at the main switch and call an electrician.
7. (mcq) A mixer runs only if its jar is locked and the knob is turned. How are its two switches joined?  
   Options: Side by side / As a two-way pair / In a row  
   **Answer:** In a row. *Why:* In a row both have to be closed. Side by side, the blades could turn while the jar is loose.
8. (mcq) A school bell has a button in each of three rooms, and any one of them rings it. How are they joined?  
   Options: In a row / Side by side / As a two-way pair  
   **Answer:** Side by side. *Why:* Side by side, one closed switch is enough. In a row, three people would have to press together.
9. (mcq) In the morning the bottom staircase switch is up and the light is on. In the evening the switch is still up, and the light is off. Why?  
   Options: Somebody pressed the top switch in between / The bottom switch is broken / Up always means off in the evening  
   **Answer:** Somebody pressed the top switch in between. *Why:* The light is on when the two switches match. Somebody moved the top one, so they don't match any more.
10. (mcq) A staircase light with two two-way switches is off. You press one of the switches once. What happens?  
   Options: Nothing changes / It comes on only after you press the other one too / The light comes on  
   **Answer:** The light comes on. *Why:* It was off because the two didn't match. When you move one of them, they do.
11. (mcq) In a relay, what does the work of a finger?  
   Options: A bigger battery / An electromagnet that pulls the contacts together / A spring that never moves  
   **Answer:** An electromagnet that pulls the contacts together. *Why:* While a small current flows in the coil, the iron is a magnet and pulls the strip with the contact. That closes the second circuit.
12. (mcq) Why can a transistor switch so much faster than a relay?  
   Options: It has a bigger battery / It is always half open / It is made of iron / Nothing in it has to swing  
   **Answer:** Nothing in it has to swing. *Why:* In a relay a strip has to move. In a transistor a small voltage opens a path for the current, and no part moves.
13. (mcq) You touch a touch-me-not and the leaflets fold. What happens first in the plant?  
   Options: Gates in the skin of some cells open / A battery in the stem switches on / The leaf gets too heavy  
   **Answer:** Gates in the skin of some cells open. *Why:* Your touch opens ion channels. Ions stream through, the next channels open, and a signal runs along the leaf.
14. (mcq) A skin cell and a nerve cell have the same genes. Why are they so different?  
   Options: Each of them reads different genes / One of them has no DNA / They both read all the genes  
   **Answer:** Each of them reads different genes. *Why:* No cell uses all its genes. A skin cell has some of them switched on, and a nerve cell has others.
15. (mcq) Which of these does nobody know yet?  
   Options: How a relay closes its contacts / If two switches in a row must both be closed / If nature is made of yes and no at the very smallest  
   **Answer:** If nature is made of yes and no at the very smallest. *Why:* We know how relays and rows of switches work. But nobody has been able to look closely enough at nature to answer the last one.

## Applications
- In many mixers the jar has to be locked before the blades turn. The lock and the knob are two switches in a row, so nobody can start it with a loose jar.
- In many water tanks a float switch starts the pump when the water is low and stops it when the tank is full, so nobody has to climb up and look.
- A lift moves only if the door is shut, a button has been pressed and the load isn't too heavy. Each of these works a switch.
- The horn button in a car switches only a small current. That current works a relay, and the relay switches the strong current for the horn.
- The chips in a phone have many billions of transistors, and each is a tiny switch. They keep your words, songs and photos as long rows of on and off.
- Many door alarms have a magnet in the door and a reed switch in the frame. When the door opens the magnet moves away, and the switch changes.

## Spotted around us
- Open a fridge door slowly and watch the light. Is there a small button near the edge? Ask a grown-up, and press it with a dry finger, and the light goes out, because this button is joined until something presses it. (In newer fridges it can be a hidden switch worked by a magnet.)
- Ask a grown-up, and with a dry finger press a doorbell or a lift button and listen for a click. Does it work only while you hold it down? Then it has a gap until somebody presses.
- Ask a grown-up if your building has a water tank with a float. When the water is high, the float moves a switch and the pump stops. Look from below, and never climb up to a tank.
- Watch the street lamps when it gets dark. Nobody goes round to switch them on. Many have a sensor for daylight, so they come on a little earlier on a cloudy evening.
- Watch the small light on an electric iron while a grown-up is ironing. It goes on and off by itself. Inside, a strip of two metals bends when it's hot enough and opens the contacts. Don't touch the iron, it burns.
- On a staircase, find the switch at the bottom and the one at the top. Ask a grown-up, and press each of them once with dry hands. Is there on or off written on them?

## Open questions
- **Is nature made of yes-or-no steps at the smallest size, or is it smooth?** The laws that have been tested describe smooth space and smooth time. Some ideas that try to join gravity with the physics of the smallest things say that space could come in tiny steps. These steps would be so small that no experiment has come anywhere near them.
- **How small can a switch get and still work?** Parts of a transistor are now only a few dozen atoms wide. In laboratories people have made switches from single molecules and even from single atoms. Nobody knows yet whether you could make billions of those, and what would stop it first: current leaking through, heat, or the cost.
- **How do thousands of channels that open and close partly by chance add up to one steady answer?** One channel or one gene behaves partly by chance. Still, a touch-me-not folds nearly every time, and in a baby before birth the right parts grow in the right places. Biologists understand pieces of this, but not yet the whole of it.
- **Is the signal of a nerve cell all there is to how a brain works?** The signal that runs along a nerve is well measured. But the chemicals around the cells, the branches of each cell and other kinds of cells in the brain also change what happens. Nobody can say yet how much of our thinking depends on them.

## Questions to ask kids
- Look at a switch in your home. What do you think moves inside it when you press it?
- Think of something that switches itself on or off. What does it notice, and what happens then?
- If you could build one switch that nobody has built before, what would it notice?
- Why do you think staircase switches don't have on and off written on them?

## Jokes
- How many switches do you need for a staircase light? *Two. One to switch it on, and one so that somebody can complain that it was on.*
- What goes up and down all day and never moves? *A staircase.*
- Why does everybody like the electrician? *Because the electrician has good contacts.*
- How long did the child wait to see the fridge light go off? *Until the ice cream had melted. Then the grown-ups closed the door.*
- There are 10 kinds of people in the world. Who are they? *The ones who understand binary and the ones who don't. (In binary, 10 means two.)*
- What did the two-way switch say when somebody asked if the light was on? *Ask the one upstairs.*
- Why did the transistor win the race against the relay? *It never had to move.*
- Why was the loose contact always late? *It kept losing touch.*

## Connected maths
- A keyboard has 100 keys, and every key needs a pattern of its own. A row of switches, each up or down, makes the patterns. How many switches do you need at least? **7 switches.**. Each new switch doubles the number of patterns: 2, 4, 8, 16, 32, 64, 128. Six switches have only 64 patterns, which is too few for 100 keys. Seven have 128, and that's enough. (queues `math.number-sense.powers-and-roots.L4`)
- A two-way pair lights a bulb. Now you add a normally closed button in a row with the pair. (Such a button is joined until somebody presses it.) The pair can stand in four ways. In how many does the bulb shine while nobody presses the button, and in how many while somebody does? **In 2 while nobody presses, and in 0 while somebody does.**. The pair lets the current through when its two switches match, and that's in 2 of the 4 ways. While nobody presses, the button is joined and changes nothing. While somebody presses, there's a gap in the row, so the bulb is dark whatever the pair does. (queues `math.logic.true-false.L4`)

## Song
One Path or Many Paths (sci.electricity.L4): Topic-level song

## Links

## Things to buy
- [4 AA batteries and a holder for 2 batteries with leads](https://www.amazon.in/s?k=AA+battery+holder+2+cell+with+leads) (tool): They push the current in all the circuits. An AA battery costs about Rs 10 to 20, and a holder with leads about Rs 20 to 40. Used in e1, a1, a2, ch1. Tape 2 AA batteries end to end, the plus of one against the minus of the other, and tape a lead to each end. Use only AA or AAA batteries. A coin battery burns inside a small child who swallows it.
- [2 torch bulbs of 2.5 to 3.8 volts with holders](https://www.amazon.in/s?k=torch+bulb+holder+3.8v) (tool): They show you when the loop is whole. Bulbs and holders cost about Rs 10 to 30 each in an electronics shop. Used in e1, a1, a2, ch1. Take the bulb out of an old torch and hold a lead to each of its two contacts, or use a torch bulb with an LED that is made for 3 volts. Don't use a loose LED from a pack, because it can burn out without a resistor.
- [A set of 10 leads with crocodile clips](https://www.amazon.in/s?k=alligator+clip+leads+set) (tool): You join batteries, bulbs and switches with them, without twisting any wire. A set costs about Rs 60 to 120. Used in e1, a1, a2, ch1. Ask a grown-up to strip about 1 centimetre of plastic from the ends of short wires. Press the ends under tape.
- [A box of drawing pins with bare metal heads](https://www.amazon.in/s?k=drawing+pins) (supply): They're the contacts of the paper clip switches. A box costs about Rs 20 to 40 in a stationery shop. Used in e1. Tape pads of foil to the cardboard, and use a folded strip of foil as the mover.
- [A roll of kitchen foil](https://www.amazon.in/s?k=aluminium+foil+roll) (supply): For the strips, the foil ball and the peg. A small roll costs about Rs 40 to 100. Used in e1, a1, a2, ch1. Use clean foil from a food packet that is metal on both sides, or the foil lid of a curd cup.
- [A roll of masking tape](https://www.amazon.in/s?k=masking+tape) (supply): It holds the foil and the cardboard in place. A roll costs about Rs 20 to 50. Used in e1, a1, a2, ch1. Use any sticky tape that you have.
- [A pack of 5 paper cups](https://www.amazon.in/s?k=paper+cups) (supply): For the cup patterns. A pack costs about Rs 20 to 40. Used in a3. Use five steel tumblers or bowls from the kitchen.
- [Printing for the game cards and the worksheets](https://www.amazon.in/s?k=printer+paper+a4) (print): To print the 24 game cards and the score sheet on card or paper. A page costs about Rs 2 to 5 at any print shop. Used in g1, ws-core, ws-stretch, ws-challenge. Copy the cards by hand on small pieces of paper, with the question on one side and the answer on the other.

## Warm-up
- What do we call the pieces of metal in a switch that touch? → Contacts.
- Name one thing you used that lets a current through, and one that doesn't. → A paper clip or foil does. Cardboard, plastic or wood hardly does.
- What does closed mean for a switch? → The pieces of metal touch, so the current can get through.
- Two switches are in a row. How many of them must be closed? → Both.
- When is a staircase light with two switches on? → When both switches have chosen the same wire.
- Which tiny switch has no moving parts? → A transistor.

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
