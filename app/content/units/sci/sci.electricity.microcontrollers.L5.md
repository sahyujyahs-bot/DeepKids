# The tiny computer inside things: how a microcontroller senses, follows a list and acts
`sci.electricity.microcontrollers.L5`

**Summary.** A washing machine fills with the right amount of water, spins, drains and beeps, and nobody stands beside it giving orders. So what is doing the deciding? Inside there is a microcontroller, which is a whole small computer on one chip. You'll find out how sensors tell it what is going on, how it follows a list of instructions that somebody wrote, and why it can be completely wrong without noticing. Then we ask who should decide what such a machine may do.

**Intro.** *You put in the clothes, shut the door and press a button. The washing machine lets water in, washes, spins and beeps, and nobody has to tell it when to do what. It does this right hundreds of times. Then one day it lets water in, and the drum is full, and it still lets water in. You would see that at once and close the tap. Why doesn't the machine?* Somewhere inside that washing machine there is a tiny computer. It has no screen like a laptop and no keyboard, so most people never notice it. There is one in the lift too, and in the traffic light, in the speedometer on a cycle and in a toy that talks when you press its tummy.

You won't build one in this lesson. You'll write the instructions for one, and somebody in your family will be the machine and do exactly what you wrote, even when it's silly. That's the quickest way to find out how these machines work and why they go wrong.

You need only paper, a pencil and a few things from the kitchen. We don't open any machine and we don't touch any wires, because the electricity from the wall socket can kill.

**The big question, asked again at the end.** A washing machine keeps letting water in, though the drum is already full. You would see it at once and close the tap. Why doesn't the machine?

**The idea a true answer holds (only IAm sees this).** The machine can't see the water. The small computer inside, the microcontroller, gets only a number from a sensor. If the thin tube to that sensor is blocked, the number says “empty” while the drum is full. Its list says: if it isn't full yet, let water in, so it does, again and again. It can't doubt the number. Only the person who wrote the list could have thought of a blocked tube and added a line for it.

## Learning outcomes
0. I can say what a microcontroller is: a whole small computer on one chip, built to do one job again and again.
1. I can say how a microcontroller is different from the computer in a laptop or a phone, and why the line between them is not sharp.
2. I can name the inputs, the sensors and the outputs of a machine such as a washing machine or a lift.
3. I can write a program as a list of instructions with a loop and an 'if', and follow one exactly as it is written.
4. I can explain how five machines sense, decide and act: a washing machine, a traffic light, a cycle speedometer, a lift and a toy.
5. I can tell how the microcontroller came about, and name people who made it possible.
6. I can give two different views on who should decide what a machine may do, and on repair and electronic waste.

## Terms
- **Microcontroller**: A whole small computer on one chip, with a processor, memory and pins, built into a machine to do one job. *e.g.* The one in a washing machine reads the buttons and the sensors and switches the motor and the water.
- **Chip**: A thin piece of silicon with a huge number of tiny switches on it, closed up in a small black case. *e.g.* The chip in a toy can be smaller than your fingernail.
- **Processor**: The part of a computer that does the instructions, one after another. It can add, compare and move numbers. *e.g.* When the lift's list asks if the doorway is clear, the processor does the checking.
- **Memory**: The part of a computer that keeps the list of instructions and the numbers it's using. *e.g.* A cycle speedometer keeps the size of your wheel in its memory.
- **Program**: A list of instructions, in order, that a computer follows exactly. *e.g.* 'Wait until the door is shut, then let the water in' is how a washing machine's program may begin.
- **Instruction**: One line of a program, which tells the computer one thing to do. *e.g.* 'Turn the buzzer on' is an instruction.
- **Input**: What goes into a machine: a signal that tells the chip something, from a button or a sensor. *e.g.* When you press a lift button, that's an input.
- **Output**: What comes out of a machine: a signal from the chip that makes a light, a sound or a movement. *e.g.* The beep at the end of a wash is an output.
- **Pin**: One of the metal legs of a chip. Signals go in and out through it. *e.g.* In a toy one pin is joined to the button and another to the buzzer.
- **Sensor**: A part whose electricity changes when something in the world changes, like light, heat or a push. *e.g.* A light sensor on a street lamp tells its chip that it's getting dark.
- **Signal**: Electricity that tells something, like 'pressed' or 'not pressed', or a number. *e.g.* When you press a button, the push on the pin goes from 0 volts to 5 volts, and that's the signal.
- **Loop**: A part of a program that goes back to its beginning and is done again and again. *e.g.* A traffic light goes round green, yellow and red all day, because its program has a loop.
- **Condition**: A question in a program with the answer yes or no. It usually starts with 'if'. *e.g.* In 'if the door is open, stop the drum', the condition is whether the door is open.
- **Bug**: A mistake in a program, so that the machine does something the writer didn't want. *e.g.* A list that only waits 5 seconds and doesn't look will miss a short press, and that's a bug.
- **Clock**: The steady ticking inside a chip. With each tick it can do about one small step. *e.g.* The chip on an Arduino Uno board ticks 16 million times in a second.
- **Flowchart**: A drawing of a program, with boxes for what it does, diamonds for questions and arrows for what comes next. *e.g.* In the flowchart of a washing machine, 'Is the door shut?' is in a diamond.
- **Embedded**: Built into a thing, so that you don't notice it. *e.g.* The chip in a rice cooker with a display is embedded. You use the cooker and never see the chip.
- **Microprocessor**: A chip that is mainly a processor. Its memory sits on other chips beside it. *e.g.* A laptop has a strong microprocessor and separate chips for its memory.
- **Actuator**: A part that does something in the world when it gets a signal, like a motor, a lamp or a buzzer. *e.g.* The valve that lets water into a washing machine is an actuator.
- **Sleep mode**: A chip's rest. It does no steps and uses hardly any power until something wakes it. *e.g.* The chip in a TV remote sleeps until you press a key, so the batteries last long.
- **Firmware**: The program that lives inside a machine and starts when the power comes on. *e.g.* When you plug in a rice cooker with a display, its firmware starts at once.
- **Reading**: One number from a sensor, measured at one moment. *e.g.* A heat sensor may give a reading of 31 degrees Celsius at 4 o'clock.
- **Threshold**: The number at which a program changes what it does. *e.g.* A street lamp goes on when the light reading falls below its threshold.
- **Pressure sensor**: A sensor that notices how hard something pushes on it. *e.g.* In a washing machine it feels the air that the rising water squeezes in a thin tube.
- **Load cell**: A sensor that notices how much weight is pressing on it. *e.g.* A lift can have one under its floor, so that it knows when it's too full.
- **Infra-red**: Light that our eyes can't see. Some sensors can notice it. *e.g.* Many lifts have an infra-red beam across the doorway, and if your hand breaks it, the door stays open.
- **E-waste**: Old or broken electronic things that are thrown away, like phones, chargers and toys with a board inside. *e.g.* A talking toy that nobody can mend any more becomes e-waste.
- **Right to repair**: The idea that people who own a thing should be able to mend it or have it mended, and get the parts and the information for it. *e.g.* If a repairer can buy a new sensor for your washing machine, that's the right to repair at work.
- **Open-source hardware**: A design for a machine that is published, so that anyone can study it, copy it and make it better. *e.g.* The plans of the Arduino boards are published, and other people build their own from them.
- **Byte**: A small piece of computer memory, made of eight on-or-off places. It's enough for one letter or for a number up to 255. *e.g.* One photo from a phone often needs 30 lakh bytes.
- **RISC-V**: A set of instructions for processors that anyone may use to build a chip. You say 'risk five'. *e.g.* The Shakti processors from IIT Madras understand this set.

## Explanations
### A microcontroller is a whole small computer on one chip · *defined*
**Definition:** A microcontroller is a small computer with all its parts on one chip, built into a machine to do one job.

When you hear “computer”, you probably think of a screen and a keyboard. But those are only the parts that are made for us. The computer itself is the part that follows a list of instructions, and that can be very small.

Look at the blue board in the photo. A board like this is used for learning, and the long black piece on it, with a row of metal legs on each side, is a chip. Inside its black case is a thin piece of silicon, which is a grey material made from sand, and on it there are many thousands of switches, far too small to see. They are switched on and off by electricity, and together they can follow instructions.

When a chip has everything a small computer needs on that one piece of silicon, we call it a microcontroller. Micro means very small, and a controller is something that controls, like the one who decides when the water comes in and when the drum turns.

Your washing machine has one behind its panel, on a board like the one in the picture. It knows nothing about songs or maps or homework. It runs the washing machine, and it does that every time you switch it on, for as many years as the machine lasts.
- e.g. A fully automatic washing machine and a TV remote each have at least one.
- e.g. A greeting card that plays a tune when you open it has a chip of this kind, thinner than your fingernail.
### The three parts on the chip: a processor, memory and pins · *defined*
**Definition:** The processor follows the instructions, the memory keeps the instructions and the numbers, and the pins join the chip to the world outside.

What does a small computer need? Think of yourself cooking from a recipe. Somebody has to do the steps, the recipe has to be written down somewhere, and things have to come in and go out of the kitchen. The chip has a part for each of these.

The processor does the steps, one after another. It can only do very simple ones, like adding two numbers or checking whether one is bigger than the other. The memory keeps the list of instructions and also the numbers the chip is using just now. And the pins are the metal legs. Everything that goes in or out goes through them. If a button is joined to a pin, the chip can find out whether you're pressing it, and that's called an input, because something goes in. If a buzzer is joined to another pin, the chip can make it beep, and that's an output.

What happens to the list when you pull out the plug? It's still there. The chip has two kinds of memory. The list is kept in one that doesn't need power, like writing in a notebook. When power comes back, the chip starts again from the first line. A program that lives inside a machine like this is called firmware. The numbers it's using just now are in the other kind, and that's more like a slate which gets wiped every time the power goes.

We count memory in bytes, and one byte is enough for one letter. The chip on the blue learning board has about 32,000 bytes for its list and about 2,000 bytes for its numbers. Is that a lot? One photo from a phone often needs 30 lakh bytes, so it would take 1,500 of these chips to hold that photo in their number memory. But for a washing machine it's plenty, because all it has to remember is a list and a few numbers like the water level and the minutes.
- e.g. A button joined to one pin tells the chip 'pressed' or 'not pressed'. A buzzer joined to another lets the chip beep.
- e.g. A tiny chip has 8 pins or even fewer, and a big one can have more than a hundred.
### A program is a list of instructions, and the chip does exactly what it says · *defined*
**Definition:** A program is a list of instructions, in order, that a computer follows exactly.

You know what a recipe looks like. Boil water, add rice, wait twenty minutes, turn off the heat. A program is a list like that, and each line is called an instruction.

But there's a big difference between a cook and a chip. If the recipe forgot to say “turn off the heat”, the cook would smell something burning and turn it off anyway. The chip wouldn't. It doesn't know what rice is, or that you wanted to eat it. It does the first line, then the second, then the third, and if a line is missing, then that thing doesn't happen.

Where does the list come from? A person writes it, usually sitting at a laptop, in words and signs made for this, and then sends it through a cable into the chip's memory. After that the laptop isn't needed any more.

A line like “lamp on” is already several steps for the chip, because its own steps are even smaller. And it's very fast at them. Inside it something ticks, like a clock, and with each tick it can do about one small step. On the blue learning board it ticks 16 million times (that's 160 lakh) in one second. Say you did one step every second, without sleeping or eating. You'd need about 185 days for what this chip does in one second.
- e.g. A greeting card's list can be as short as: when the card opens, play the tune, then stop.
- e.g. A traffic light's list says: show red, wait, show green, wait, show yellow, wait, and start again.
### How does a chip know that you pressed a button? · *defined*
**Definition:** A signal is electricity that tells something. On a pin the chip can feel whether there is a push of electricity or not.

The chip has no fingers and no eyes, so how can it know about your finger on a button? It can feel only one thing, and that's whether electricity is pushing on a pin.

We measure this push in volts. An AA battery, the small kind in a wall clock, pushes with 1.5 volts. On the blue learning board it's 5 volts. When you press the button, the wire gets joined up and there are 5 volts on the pin. When you let go, there are 0 volts. So the chip takes 5 volts as “yes, pressed” and 0 volts as “no, not pressed”.

Electricity that tells you something like this is called a signal. If you press twice and we draw the push on the pin as a line, it goes up, comes down, goes up and comes down again. Each of these short ups is called a pulse.

It works the other way too. On an output pin the chip itself puts 5 volts or 0 volts, and then a lamp or a buzzer that is joined to it goes on or off.
- e.g. When you press a lift button, the chip gets a signal on one pin, and then it lights the ring around the button through another.
- e.g. Many newer chips use 3.3 volts for “yes” because it saves power.
### A sensor turns something in the world into a signal · *defined*
**Definition:** A sensor is a part whose electricity changes when something in the world changes, such as light, heat, a push or a magnet.

A button tells the chip about your finger. But a street lamp has to know that it's getting dark, and a fridge has to know that it's getting warm. Nobody presses anything there. So we need a part that changes its electricity by itself when the light or the heat changes, and that's a sensor.

Take a light sensor. In bright light a lot of current goes through it, and current is electricity that's flowing. In the dark hardly any goes through. The chip measures this and makes it into a number. On the blue learning board the number goes from 0 to 1,023, because the chip splits the 5 volts into that many small steps. So at noon it may read 900 and at dusk 60. These two are only examples, but the chip always gets a number like this, and we call it a reading.

There's a sensor for nearly everything. A heat sensor lets more or less current through when it gets hotter. A switch in the door frame is pushed by the door, and the chip knows it's shut. A cycle has a small magnet on a spoke, and each time it goes past a little switch, the switch closes for a moment and gives a pulse.

Does the chip see the sunset then? No, it gets 60 where it got 900 before. Everything it knows about the world is numbers and yes or no, and if there's no sensor for something, then for the chip it isn't there at all. And what about us? We get our world through our eyes and ears and skin. A bee sees ultraviolet on a flower and you don't, because you have no sensor for it.
- e.g. A tap that opens by itself sends out light we can't see, called infra-red, and notices when it bounces back from your hand.
- e.g. A lift has a sensor under its floor that changes its signal with the weight. It's called a load cell.
- **Electronics engineers:** For us a sensor is a part whose electricity depends on something in the world, and the chip reads it as a number. Sensors for light, heat, push, sound and magnets are made in huge numbers and cost very little.
- **Biologists who study how living beings sense:** Living cells do something similar. A bacterium has sensors on her surface for sugar, and with their help she swims towards it. Your body has sensors for touch, heat, balance, pain and much more, so the five senses we learn about in school are only the best known ones.
### How a washing machine finds out how much water is in the drum · *defined*
**Definition:** Rising water squeezes the air trapped in a thin tube. A sensor on top of the tube feels the squeeze and gives the chip a number.

There's no little eye looking into the drum. So how does the machine know that there's enough water? Try this in a bucket. Hold an empty glass upside down and push it straight down into the water. You can feel it pushing back, and the deeper you go, the harder it pushes. The air in the glass can't get out, so the water squeezes it.

Many washing machines use just this. From the bottom of the drum a thin tube goes up, and its top end is closed by a small box. When water comes into the drum, it also goes a little way up the tube and squeezes the air above it. The more water there is, the harder the air is squeezed. The small box feels that, and it's called a pressure sensor, because pressure is how hard something pushes on each bit of a surface.

The box gives the chip a number. Let's say 0 is an empty drum and 100 is enough water. (We chose these two to make it easy, and every maker has different ones.) The list in the chip says: if the number is less than 100, keep the tap open, and if it's 100 or more, close it. A number like this 100, where the machine changes what it does, is called a threshold.

So the chip never finds out about the water itself. It gets the push of the air, made into a number, and it has to trust it.
- e.g. Some water tanks on roofs have a float instead, which rises with the water and presses a switch.
- e.g. The threshold of a street lamp is a light number. When the reading falls below it, the lamp goes on.
### A loop and an 'if' let the chip react · *defined*
**Definition:** A loop sends the program back to the start. An 'if' asks a yes-or-no question and does one thing or another.

A greeting card can play its tune and stop. But what if the street lamp's list were like that? You switch it on at noon, the chip checks once, it's light, so the lamp stays off, and that's the end of the list. In the evening nobody is checking any more.

So the last line of the list sends the chip back to the first one, and it goes round and round. This is called a loop. And inside the loop there are questions that start with 'if'. If it's dark, lamp on. If it's light, lamp off. An 'if' always has an answer that is yes or no, and the chip does a different thing for each.

With these two a list becomes something that reacts. Each time round, the washing machine's chip reads its sensors, decides with its 'if' questions and then acts. If the door is open, stop the drum. If the water number is less than 100, open the tap. If it's 100 or more, close the tap. And then it starts again from the top.

Going round once takes much less than a second. That's why it looks to us as if the machine notices at once when you pull at the door, but really it's only asking again and again, very quickly.
- e.g. A lift's loop asks: has a button been pressed, is the doorway clear, are we at a floor?
- e.g. The chip in a fridge asks if it's warmer than it should be, and if so, it switches the cooling on.
### A weak pin can switch a strong motor · *defined*
**Definition:** An output pin gives only a tiny current. It works a bigger switch, and that switch lets the big current through to a motor or a valve.

The chip has decided: turn the drum. But a drum full of wet clothes is heavy, and its motor needs a big current. A pin can give only a tiny one, enough for a small light. If you joined the motor straight to the pin, the drum wouldn't move, and the chip could burn out.

So how does it do it? Think of the switch for the ceiling fan. Your finger doesn't turn the fan. It pushes a switch, and the strong current for the fan goes through the switch and not through your finger. The chip has the same trick. Its pin is joined to a strong switch that works by electricity, and a tiny current from the pin is enough to close it. Then the big current goes through the switch to the motor.

One kind of such a switch is called a transistor, and another is a relay, which clicks when it switches (you can sometimes hear it in a washing machine). The parts that do something at the end, like motors, lamps, buzzers and the valves that open and close the water, are called actuators.

The big current in a washing machine comes from the wall socket, and it can kill you. That's why we never open a machine like this, even when it's switched off.
- e.g. In a lift the chip runs on a few volts, and the motor pulls up a cabin full of people.
- e.g. In your body a small signal in a nerve can make a big leg muscle pull.
### Five machines, and they all go round the same loop · *defined*
**Definition:** A washing machine, a traffic light, a lift, a cycle speedometer and a talking toy all sense, decide and act.

Now we can look at any machine with a chip and ask three things. What does it sense? What does it decide? What does it do about it?

The washing machine senses its door, the water and how fast the drum is turning, and it switches the tap, the motor and the pump. A traffic light often has nothing but time. It counts seconds, and when they're over, it changes the light. At some crossings it also gets a signal from a button for people on foot, or from a wire under the road that notices the metal of a car. A lift has a button for each floor, a beam of light we can't see across its doorway and a weight sensor under its floor. If the beam is broken, the door stays open. If there's too much weight, the lift doesn't move.

The speedometer on a cycle gets one pulse every time the magnet on the wheel comes past. It measures how long that took. It also knows how big the wheel is, because you told it, so it can work out how fast you're going and show it. And the talking toy has a button in its tummy, and when that's pressed it plays one of the sentences it has in its memory.

They look so different from outside, and inside each there's a chip with a list that reads, decides, acts and starts again. Which machine in your home could you put in this table?
- e.g. A rice cooker with buttons and a display senses the heat of the pot and switches to 'keep warm'.
- e.g. The simplest rice cookers, with one lever, have no chip. A special magnet in them lets go when the pot gets hot enough, and the lever jumps up.
### How is it different from the computer in a phone? · *debated*
**Definition:** A phone runs whichever program you choose. A microcontroller usually has one program, which starts when the power comes on.

A phone is a computer too, and there's a chip in it that follows instructions. So what's the difference? On a phone you can open a game, then a map, then the camera. The phone has a lot of space where all these programs are stored, and another big program that starts the one you tapped. You can add new ones and delete old ones.

A microcontroller usually has just one program. It's in its memory already, and it starts the moment the power comes on. You don't have to choose anything. It also needs very little power and it's cheap, and the cheapest ones cost less than a cup of tea. If your whole job is to watch a pot of rice, you don't need anything bigger.

But the line between the two isn't sharp. Your phone has several microcontrollers in it as well, for charging, for the touch screen or for the camera, and each has its own little job. And some new microcontrollers are so strong that they can run several programs at once.
- e.g. When your phone charges, a small chip watches the battery, so that it isn't filled too fast.
- e.g. The chip in a rice cooker with a display can do the same job for ten years.
- **Engineers who sort chips by what is on them:** A microcontroller has the processor, the memory and the pins on one chip. A microprocessor is mainly the processor, and its memory sits on other chips beside it. If we go by this, we can sort nearly every chip.
- **People who go by what you do with it:** Raspberry Pi, a British maker, sells a small board that is a full computer and runs many programs, and another one, called the Pico, with a microcontroller that runs one. For somebody who builds things, the question is which one fits the job. And when one chip can do both, the name doesn't matter much.
### The chip believes its sensors, even when they are wrong · *defined*
**Definition:** A program can only use the readings it gets. If a reading is wrong, the machine does the wrong thing and doesn't notice.

Clothes lose tiny threads in the wash, and we call that lint. Imagine some lint gets into the thin tube of the water sensor and blocks it at the bottom. Now water comes into the drum, but it can't get into the tube, so it can't squeeze the air. The sensor says 0.

What does the chip do? Its list says, if the number is less than 100, keep the tap open. The number is 0, so the tap stays open. The drum fills up, it's full, and the number is still 0. You can see the water and you'd shout stop. The chip has nothing else to go by. It's working perfectly, and so is its list. Only what it was told is wrong.

Can we help it? The person who writes the list can. They can add a line like “if the tap has been open for ten minutes and the number hasn't gone up, close the tap and show an error”. Many machines have a line like this. They can put in a second sensor of another kind, and let the machine stop if the two don't agree. Or the chip can read a sensor three times and take the one in the middle, so that a single strange reading doesn't count.

But all of this has to be thought of beforehand. If nobody thought of lint, there's no line about it, and the chip can't come up with one.
- e.g. If the magnet on a cycle wheel falls off, the speedometer shows 0 while you're pedalling as fast as you can.
- e.g. A street lamp with thick dust on its light sensor may stay on at noon.
- **Engineers who design for safety:** If people can get hurt, one sensor isn't enough. We use two that work in different ways, and if they don't agree, the machine has to stop. That's how lifts and machines in hospitals are made.
- **Engineers who design for low cost:** Every extra sensor costs money, and some families could then not buy the machine at all. So we take one good sensor, check for readings that make no sense, and show a clear error. How much is enough depends on how much harm a fault can do.
### When the list has a mistake, we call it a bug · *defined*
**Definition:** A bug is a mistake in a program, where the list doesn't say what the writer meant.

This time all the sensors are fine, and still something goes wrong. A traffic light for people on foot has this list: show green to the cars, wait 5 seconds, check the button, go back to the start. You come along, press the button for a moment in the middle of the wait, and let go. Nothing happens.

Look at the picture. While the chip is waiting, it does nothing but wait, because that's what the line says. When it finally checks, your finger is already gone. Nobody wanted this. The person who wrote the list just didn't think of someone who presses for a short time.

If you get an instruction that isn't clear, you ask. The chip never asks. It does what's written, also when it makes no sense. A mistake like this in a program is called a bug, and finding and mending it is called debugging.

Bugs happen to the best engineers. In 1996 a new European rocket, the Ariane 5, broke up about half a minute after it took off. Nobody was on board. A part of its program came from the older rocket, the Ariane 4, and in it there was a place for a number that could go up to 32,767. The new rocket flew faster sideways, so the number got too big and didn't fit, and after that the rocket's computers got nonsense and steered it wrongly. The program had worked for years, and it had never been tested with the path of the new rocket. That's why people now test a program with as many strange cases as they can think of.
- e.g. A greeting card whose list forgot the line 'stop' would play its tune until the battery is empty.
- e.g. Wait one second, check, and do that five times: that's one way to mend the traffic light's list.
### The machine acts now, but somebody decided long ago · *debated*
**Definition:** What we call a machine's decision is a rule that a person chose when they wrote the list.

You get into a lift with eight other people. It beeps and doesn't move. Did the lift decide that you're too many? It had a number from its weight sensor and a line that says: if the weight is more than the limit, don't move. Somebody thought about this on some afternoon years ago. They asked how much the ropes should carry and how safe is safe enough, and then they wrote the line.

So there were two moments. At the first one a person thought and chose. At the second one, today, the chip only does it, very quickly and the same way for everybody. It never gets tired, and that's good. But it also can't say, “these are small children, let's look again”. If the rule is unfair, it does the unfair thing every time.

Who should choose such rules then? The company that makes the machine knows it best. The government can say what's safe enough for everybody. And the family who bought it has to live with it. What would you want your washing machine to refuse? And would you want to be able to change that?

There's another question that people have argued about for a long time. If a chip senses and decides and acts, is it thinking, a little bit? There are some answers below, and they don't agree with each other.
- e.g. How long a traffic light stays green was chosen by somebody who counted the cars on that road.
- e.g. A talking toy can say only the sentences that were put into it.
- **John Searle, philosopher (1980):** Searle asked us to imagine somebody in a room who knows no Chinese but has a book of rules for answering Chinese letters with Chinese signs. From outside the answers look right, and yet the person understands nothing. So for Searle, following a list isn't understanding. Many others disagree with him.
- **Norbert Wiener, mathematician (1948):** Wiener looked at how machines and animals steer themselves. They notice how far off they are, correct it a little, and look again. He found the same pattern in both and thought we should study it as one thing. His word for it, cybernetics, comes from the Greek word for somebody who steers a ship.
- **DeepKids:** Thinking is something very basic, made of sensors, signals and switches, and a brain is one way to do it. Then the loop in a chip is a very small case of the same thing. But a bacterium's loop was shaped by her ancestors and she can change a little as she lives, and the chip's loop was written by somebody else. Whether a chip feels anything at all, nobody knows.
### The board stops working. Mend it or buy a new one? · *debated*
**Definition:** The right to repair is the idea that people who own a thing should be able to have it mended, with parts and information they can get. E-waste is old electronic things that are thrown away.

Sooner or later something in a machine breaks. If it's a belt or a pump, a repairer can often put in a new one. If it's the board with the chip, it's harder. Perhaps only one small part on it has failed, but without a plan of the board the repairer can't tell which. And even with a new chip, they'd still need the list inside it, and only the maker has that.

So the shop may say, buy a new machine. Sometimes that makes sense, because a newer one may use less water and power. But the old one has a good drum, a good motor and a lot of metal in it, and now it's e-waste, which is what we call old electronic things that are thrown away. In 2022 people all over the world threw away about 62 million tonnes of it, and less than a quarter was properly collected and recycled.

The rest doesn't disappear. In India many people earn their living by taking old electronics apart for the copper and other metals, often with bare hands and in bad smoke, because nobody gives them anything safer.

That's why many people ask for a right to repair. They say that if you own a thing, you should be able to get the parts and the information to mend it. India's government opened a website for this in 2022. Some makers say a badly mended machine can be dangerous, and that they can't keep parts for every old model. What would be a fair rule?
- e.g. A repairer at a market stall may take a good part from one dead board to save another.
- e.g. A talking toy has a board too, so it doesn't belong in the kitchen bin. Many cities have collection points for e-waste.
- **People who campaign for repair:** We paid for the machine, so it's ours. Give us the parts and the plans, and it can run for many more years.
- **Makers of machines:** We're blamed if a mended machine hurts somebody. And parts for a model that's fifteen years old need a big store that somebody has to pay for.
### How a cycle speedometer works out your speed · *defined*
**Definition:** The chip measures the time between two pulses. The distance of one turn divided by this time is the speed.

How can a small box on the handlebar know how fast you are? It can't see the road. It gets a pulse every time the magnet on the spoke passes the switch on the fork, which is the part that holds the front wheel. One pulse means that the wheel has turned once.

And when the wheel turns once, how far do you go? Just as far as the wheel is long around its edge, because the edge rolls along the road. For one cycle that may be 1.6 metres. You measure it once, with a string or a tape, and type it into the speedometer when you put it on.

Now the chip only needs the time. Say there are 0.4 seconds between two pulses. So you went 1.6 metres in 0.4 seconds. How far is that in a whole second? 0.4 fits into 1 two and a half times, so it's 1.6 times 2.5, and that's 4 metres in every second. In an hour there are 3,600 seconds, so you'd go 14,400 metres, or 14.4 kilometres.

If you put the same speedometer on a smaller cycle and don't tell it, it still thinks every turn is 1.6 metres, and then it shows a speed that's too high.
- e.g. 4 pulses in 2 seconds with a wheel of 1.5 metres: 4 turns are 6 metres, and in one second that's 3 metres.
- e.g. You can do all of this yourself with a tin and a string, in 'Be the cycle computer'.
### A chip that sleeps most of the time · *defined*
**Definition:** In sleep mode a chip does nothing and uses very little power, until a button or its own timer wakes it.

The batteries in a TV remote can last for a year or more. The chip in it is ready all day and all night, so why don't they run out?

Because it's asleep nearly all the time. We say sleep, but it means that the chip has stopped its ticking and does no steps at all, and then it uses hardly any power. When you press a key, a pin gets a push, and that wakes it up. It sends its signal to the TV, and then it stops again.

A smoke alarm can't wait for somebody to press a key. So a small timer wakes it every few seconds, it looks if there's smoke, and it sleeps again. How often should it wake up? If it's often, it notices smoke sooner and uses more power. If it's less often, the battery lasts longer. Somebody has to choose, and for a smoke alarm you wouldn't want to wait long.

Being woken by a pin is useful for another thing too. A chip that's busy can be interrupted in the same way, even in the middle of a wait. It stops, looks at the button, and then goes on. So a short press doesn't get lost.
- e.g. A wall clock's chip wakes up once a second to move the hand, and one AA battery can last a year.
- e.g. If the batteries of a remote leak, a grown-up should take them out, because the white stuff burns the skin.
### Lists for machines are much older than chips · *defined*
**Definition:** People wrote lists of steps for machines long before there was electricity in the house.

Could a machine follow a list before there were any chips? Yes, and one of them made cloth. In 1804 Joseph Marie Jacquard in France built a loom, a machine for weaving, that read cards with holes in them. Every card was one row of the cloth. Where there was a hole, a thread was lifted, and where there was none, it stayed down. If you wanted another pattern, you changed the cards and not the loom.

Much earlier, in 1206 CE, Ismail al-Jazari wrote a book about machines he had built in what is Turkey today. One was a boat with musicians that were moved by water. Inside was a drum with pegs, and when it turned, the pegs pushed levers that played. Some people who study it think that the pegs could be moved to change the tune.

In 1843 Ada Lovelace in England wrote about a big calculating machine that Charles Babbage had planned but never finished. In her notes she wrote down, step by step, how it could work out a certain row of numbers.

And when one of the first electronic computers, the ENIAC, was built in the USA in the 1940s, six women worked out how to program it: Kay McNulty, Betty Jennings, Betty Snyder, Marlyn Wescoff, Fran Bilas and Ruth Lichterman. When it was shown to the public, hardly anyone mentioned them, and it took about forty years till people asked who they were. Later Margaret Hamilton led the team that wrote programs for the flights to the Moon.
- e.g. In a music box the pins on a small drum are the list. If you move a pin, the tune changes.
- e.g. A kolam is drawn in a fixed order of dots and lines. That's a list of steps too, but a person follows it.
- **Historians who give Ada Lovelace the credit:** Her notes describe exactly how a machine could work through a long task. She also wrote that such a machine might one day work with more than numbers, for example with music. Hardly anyone else saw that then.
- **Historians who think her part is made too big:** Charles Babbage had already written programs for his machine before her notes came out, and the two of them worked on the notes together. So we can't say that she alone was the first. But nobody doubts that her notes are remarkable.
### How a whole computer came to fit on one chip · *defined*
**Definition:** The first processor on one chip was sold in 1971. In 1974 came the TMS1000, one of the first chips with a whole small computer on it.

Sixty years ago a computer was as big as a room. So if you had said, let's put one into a toaster, people would have laughed. What changed?

Engineers learnt to make switches so small that thousands of them fitted on one piece of silicon. In 1971 the company Intel sold the 4004, a whole processor on one chip. Federico Faggin, Ted Hoff, Stan Mazor and Masatoshi Shima had worked on it. But it still needed other chips around it for the memory and for the pins.

In the same year Gary Boone and Michael Cochran at Texas Instruments designed a calculator with everything on a single chip. From that came the TMS1000, which was announced in 1974. It was cheap, and soon it was in calculators and toys. In 1980 Intel brought out the 8051, and chips built like that are still made.

For a long time only engineers could use such chips, because the tools were expensive and hard to learn. Then Hernando Barragán from Colombia, who was studying in Italy, made a board and a simple way to write programs for it, for artists and students. He called it Wiring. In 2005 Massimo Banzi, David Cuartielles and others made the Arduino, which was built on his work and was cheaper. The blue learning board in this lesson is one of those.
- e.g. Many students in India write their first program for a real chip on an Arduino.
- e.g. The 8051 is still taught in many Indian engineering colleges.
- **Engineers who name Boone and Cochran:** They designed the calculator on one chip that led to the TMS1000, and in 1978 they got a United States patent for a calculator of this kind. Other companies were working on similar things at the same time, so it wasn't only them.
- **Hernando Barragán and people who know the Wiring project:** The Arduino team took over a lot from Wiring, and in the usual story his name is missing. He has written about this himself, and now more people mention him.
### Chips and India · *defined*
**Definition:** People in India have worked with the materials of chips since the 1890s, and today they design processors that anyone can study.

Long before there were chips, Jagadish Chandra Bose in Calcutta was looking for a way to notice radio waves, which we can't see or hear. In the 1890s he found that a grey, shiny crystal called galena could do it. When the waves reached it, the current through it changed. So it was a kind of sensor, and in 1904 he got a United States patent for it.

Galena is a semiconductor, which is a material that lets electricity through only a little, and how much depends on things like heat and light or on what's mixed into it. The silicon in every chip is a semiconductor too.

Every processor understands only a fixed set of small instructions, like “add” or “go to”. Most of these sets belong to a company, and you have to pay to build a chip that uses them. But there's one called RISC-V (you say “risk five”) that anyone may use. At the Indian Institute of Technology Madras, in Chennai, a team led by V. Kamakoti designs processors with it, called Shakti, and they publish their designs so that anyone can read them.

Many engineers in Bengaluru, Hyderabad and other cities also design chips for companies from all over the world. Making the chips is another thing. That needs very expensive factories, and most of them are in other countries. India has started to build some.
- e.g. Because the Shakti designs are open, a student can read how a processor is built.
- e.g. Bose's crystal was one of the first uses of a semiconductor in a radio detector.

## Mostly agreed
- A speedometer can work out the speed from the time between two pulses, if it knows how big the wheel is. *How we know:* A cycle wheel that is 1.6 metres around moves 1.6 metres in each turn. If the chip measures 0.4 seconds between two passes of the magnet, the cycle went 1.6 metres in 0.4 seconds, and that's 4 metres every second, or 14.4 kilometres an hour. With a bigger wheel the same pulses mean a higher speed. That's why you have to type in the wheel size when you put the speedometer on.
- Many small machines are asleep nearly all the time and wake up only when something happens. *How we know:* We can measure the current. In a TV remote it's almost nothing until you press a key, and that's why its batteries last so long. A smoke alarm wakes up every few seconds to check and then rests again.
- A chip that is busy waiting can miss something that happens in that time. *How we know:* You can see it in the Literal Machine Test. If the list says 'wait 5' and the button goes up and down during the wait, nobody looks at it. It helps to check more often. Real chips can also let a pin interrupt them in the middle of a wait.

## How we found out
**Federico Faggin, Ted Hoff, Stan Mazor, Masatoshi Shima, Gary Boone, Michael Cochran, Hernando Barragan, Massimo Banzi, 1971 to 2005.** In the 1960s a computer was a machine that filled a room and cost more than a house. Nobody would have put one into a toaster or a toy.

Then engineers learnt to put thousands of tiny switches on one piece of silicon. In 1971 there was a whole processor on one chip, and in 1974 a chip with the processor, the memory and the pins all together, the TMS1000. Chips like this soon cost less than the switches and dials they replaced, so they went into calculators, toys, cars and washing machines.

But it was still hard to write a list for one. You needed expensive tools and a lot of training. Around 2003 a student called Hernando Barragán made a board and a simple way to program it, so that artists could use it too. He called it Wiring. The Arduino, which came in 2005, was built on his work, and today children use it at school.  
*What people believed before:* People thought that a computer had to be big and expensive, and that only experts could use it. That was easy to believe, because every computer they had ever seen was like that. They couldn't guess how small and cheap the switches would get.

## Challenging perspectives
- **Putting a chip in everything makes life better.** (Many makers of smart appliances, and many users who like them; *debated*)  
  For: With a chip a lift can stop when it's too full, a washing machine can use only as much water as it needs, and the rice doesn't burn. It does these things the same way every time, and most of us wouldn't be so careful by hand.  
  Against: Things with a chip are harder to mend, and one dead board can mean that the whole machine is thrown away. Some stop working when their maker stops looking after them. And some collect information about the people who use them without telling them.
- **The program in a machine should be open, so that owners and repairers can read it and change it.** (Supporters of open-source hardware, such as the Arduino project, and many repair campaigners; *debated*)  
  For: If many people can read a program, somebody will find the mistakes. A repairer can keep the machine going when the maker has stopped. And students learn a lot from reading it.  
  Against: If somebody changes the program of a car, a lift or a machine in a hospital, it may hurt people, and the maker may be blamed. Some makers also say that others would copy their work without having paid for it.
- **A machine that follows a rule treats everyone the same, so it is fairer than a person.** (Some engineers who design public systems; *debated*)  
  For: A timer has no friends and no enemies. And if a rule is written down, everybody can look at it and argue about it.  
  Against: The people who wrote the rule may have forgotten somebody. At some crossings a wire under the road notices waiting cars by their metal, and a cycle may have too little of it. Then the person on the cycle waits and waits at an empty crossing. The rule is the same for all, and still it's worse for some.

## Roots
A small chip senses, follows a list and acts. What does that tell us about ourselves, and about the world?

**Deep truth.** In the Literal Machine Test the Runner did exactly what each line said and didn't need to know why. The crossing light still worked, because the writer had thought of the people crossing. All the thinking was done before the light ever changed. So when something seems to decide by itself, we can ask who decided earlier, and when.  
*Habit it breaks:* We say that a machine 'decides', as if it chose something at that moment. Then we forget that a person chose it earlier, when they wrote the list, and that we could ask this person why.  
*Evidence:* The first list failed when the button went up during a wait, because the writer hadn't thought of that. The second list worked, and the Runner was no cleverer than before. Only the list had changed.

- *who am i:* If you touch a hot pan, your hand is away before you've decided anything. So there are lists in you too, which you never wrote. But you can also learn, and doubt, and change some of your own rules. How much of you is the list, and how much is the one who writes it?
- *what is life:* A bacterium senses sugar and swims towards it. A chip senses that it's dark and switches on a lamp. Both sense and act. The bacterium's way came from her ancestors, and she can change a little while she lives. The chip's way was written by somebody else. Is there a little bit of thinking in both? We don't know.
- *what is this world:* Silicon comes from sand, and sand was once rock in a mountain. People arranged it so that it can sense and act. So the stuff in a stone and in a chip is nearly the same, and what's different is how it's arranged. And the chip's world is only what its sensors give it. So is a bee's, and so is ours.

A lift won't move because somebody, years ago, imagined a lift that was too full. In a chip, an old decision meets a new day. And in us? We also meet every new day with things that were shaped before, by our ancestors, by our families and by what we've lived through. We didn't write most of that list, but we can look at it. Some traditions say that behind every list and every writer there is one consciousness, and that the two were never really separate. Many scientists don't agree with this last step, and you'll find their view below.

- **Chandogya Upanishad, chapter 6:** A teacher tells his son that by knowing one lump of clay, we know everything made of clay. The pots and plates have different names and shapes, but the clay is one. (The chips in a washing machine, a toy and a lift do different jobs, and all of them are silicon that was arranged in different ways. The text isn't about chips, of course. It's about how so many different things can come from one.)
- **Bhagavad Gita, chapter 3:** No being, not even for a moment, is without action, because the forces of nature set every being acting. (Everything that lives senses and acts all the time, even when you sleep. A chip acts because of a list that a person wrote, and we act out of a body that took a very long time to become what it is.)
- **Zhuangzi, chapter 3, the story of Cook Ding:** A cook cuts up an ox so smoothly that his knife never grows dull. He follows the natural gaps in the meat, and where he meets a hard place, he slows down and looks carefully. (He has done it so often that the steps have become a part of him. But when something is different, he notices it, and he stops and looks. A chip can't do that, unless somebody wrote a line for it.)
- Science (settled): Noticing how far off you are and correcting it is called feedback. It works the same way in a fridge that keeps its cold and in your body, which keeps its warmth. Norbert Wiener studied both as one idea in 1948.
- Science (open): Nobody knows yet whether following a list can ever become understanding, or whether a chip could feel anything.
- Other view, The Charvaka thinkers of ancient India, and physicalists today: A chip, a bacterium and a brain are all made of matter, and in matter every cause has its effect. It's useful to compare how they sense and act, but that doesn't show that there's something behind matter that joins them. Awareness is what some arrangements of matter do. Whether a chip could be arranged like that is for brain science to find out.
- Practice, Be the list for one minute (3 min): Stand up together. Walk to the door as if you were a chip, and say every step before you do it: lift the left foot, move it forward, put it down. Then ask each other what your bodies did that nobody had said.
- Ask: The Runner did every line without knowing why. Do you sometimes do things without knowing why? Who wrote that list for you?
- Ask: A chip's world is only the numbers from its sensors. What is your world made of, and who chose your senses?
- Ask: The cook slowed down when something was different. What is it in you that lets you stop and look again?

## Deep and big questions
- *deep:* When a washing machine adds more water, who made that decision: the machine, or the person who wrote its list? (hint: Think about when the decision was made and when it was carried out. Was that the same moment?)
- *big:* A bacterium swims towards sugar. A chip switches on a lamp when it gets dark. Are these two the same kind of thing, or is there a difference that matters? (hint: Who shaped the rule that each of them follows? And can the rule change while they're at it?)
- *deep:* A chip knows only what its sensors tell it. Does a number from a light sensor count as seeing? (hint: A bee sees ultraviolet and you don't. What would each of you say about what a light sensor sees?)
- *big:* If you buy a machine, who should decide what it may do: the maker, you, or the government? (hint: Think of a lift that won't move when it's too full, and of a toy that stops because its maker has switched off a computer somewhere.)
- *deep:* Can a list of instructions ever cover every case that could happen? (hint: Remember the button that was pressed in the middle of a wait. What would you have to know beforehand to think of everything?)
- *big:* A chip can cost less than a cup of tea, but it's made from metals and sand that were dug out of the Earth. Who really pays when it's thrown away after a year? (hint: Follow a broken toy from your home to the place where it ends up, and name everybody on the way.)
- *deep:* A program stays in a chip when the power is off. Is the program in the metal and silicon, or in the pattern? Where does it go if the chip is melted? (hint: Think of a song written on paper. Is the song the paper, the ink, or the order of the notes?)
- *big:* If every cycle, lift, toy and kettle had a tiny computer, and none of them could be mended, would that be a good world? (hint: Name one job that a chip does better than a person. Then name one thing that gets lost when it does.)

## Story: The Machine That Believed the Tube
*A made-up story set in Chennai. The people and the building are imagined. What is real: how many washing machines sense their water level from air pressure in a thin tube, that a chip acts on whatever its sensors report, and that Ritchie Street in Chennai is a large electronics market where many shops also repair devices.*

On the third floor of a building in Chennai, Saroja aunty's washing machine had stopped halfway through a wash. The little screen showed a code, E3, and the machine wouldn't spin and wouldn't open its door.

Pavithra, who was in Class 5 and lived next door, pressed every button, and nothing happened. Her friend Imran looked through the round window. 'There's no water in there,' he said. 'Only wet clothes. So what is it waiting for? It has a computer in it, and the computer has gone mad.'

'Machines don't go mad,' said a voice from the stairs. It was Rukmini akka, who ran a repair stall on Ritchie Street and was visiting her sister in the building. She had a small canvas bag with her. She looked at the code. 'What do you think E3 means?'

Imran said it meant that the machine was broken. Pavithra thought the machine was telling them something, because somebody must have put that code there. 'Somebody did,' said Rukmini. 'Years ago someone sat down and wrote a list for this machine. One line in it says: if the pump has been running for ten minutes and the water number hasn't gone down, stop and show E3. So it isn't confused. It's following that line exactly.'

'But the water has gone down,' said Imran. 'It's all gone!'

'You can see that. The machine can't,' said Rukmini. 'It thinks the drum is still full, and we have to find out why.' She switched off the machine at the wall, pulled out the plug and waited. 'Never do this yourselves,' she told the children. 'The electricity in there can kill you.' Then she took off a small panel at the side. Inside was a thin clear tube, going from the bottom of the drum up to a little round box.

'This is how it knows how much water there is,' she said. 'When the drum fills, water goes up into the tube and squeezes the air at the top. The little box feels how hard the air is squeezed and gives the chip a number. The chip never sees any water. It gets only that number.' She held the tube to the light. Near the bottom there was lint, pressed into a tight grey knot that filled the tube.

'The lint is like a cork in a bottle,' said Pavithra. 'The air is still squeezed in there, and it can't get out.'

'Yes, and so the box goes on saying full, full, full, though the water went long ago. If the lint had got in there before the water came, it would have said empty, and the machine might have gone on filling. The chip believes the number, because it has nothing else. It has no window to look through like Imran.' Rukmini took a thin wire from her bag and pulled out the lint. She put everything back and switched the machine on. E3 was gone, and the drum began to spin.

Saroja aunty came out, drying her hands. She had already asked at the shop. 'They said the board is spoilt,' she told Rukmini. 'A new board would cost almost half as much as the whole machine, so they said I should buy a new one. They said the new ones use less water.'

'Some do,' said Rukmini. 'And that matters when the tanks run low in summer. But making a new machine takes metal and water and electricity too, and this good one would have been thrown away because of a ball of lint. Which is better for the city? It depends on how many years each of them will run. I'm not sure there's one answer.'

'My cousin says the machine thinks,' said Imran. 'Does it?'

Rukmini sat down on the step. 'I don't know, and the people who study such things don't agree either. What I do know is that this chip gets only a handful of numbers. The door, the water, how fast the drum turns. If they're right, it looks very clever. If one of them is wrong, it does the wrong thing and is quite sure about it. And it can't ask anyone.'

'That's like us,' said Pavithra slowly. 'Our eyes and ears are sensors too. Everything we know comes through them.'

'A bit like us,' said Rukmini. 'But you can doubt. You can feel that something is wrong here, and go and look. The person who wrote that E3 line did the doubting for the chip, years before. They couldn't think of every fault, but they did think that the number might not go down one day. That's why the machine stopped and told us, and didn't just go on pumping.'

Pavithra looked at the machine, which was humming now. She thought of the bees she had read about, who see colours on flowers that people can't see. Every creature has different sensors, so every creature gets a different world. 'Then which one is the real one?' she asked. 'The chip's, or ours, or the bee's?'

Rukmini picked up her bag and laughed. 'I don't have a code for that,' she said.

**For the parent:** The chip knows only the numbers that its sensors give it, and it follows a list that somebody wrote long before. If a number is wrong, the chip is wrong too. Whether it then stops or goes on depends on whether the writer thought of it.

- Ask: Imran could see that the drum was empty, and the chip couldn't. What do you know only because of your eyes? And what might be there that none of your senses can notice?
- Ask: A new machine saves water, and the old one saves metal and work. How would you decide?

## Games
### g1 · Pair Hunt: a card game of jobs and sensors (25 min)
- **rules:** Shuffle the 24 cards and deal 5 to each player. Put the rest face down in a pile. Lay your cards in front of you with JOB or SENSOR facing up, and stand an open book in front of them so that the others can't see them. Don't look at the backs, because the answers are there.; When it's your turn, choose one of your cards, read it aloud and ask one player for the card that fits. If it's a job, ask for a sensor that can do it. If it's a sensor, ask for a job. If you already have two cards that fit, you needn't ask anyone.; The player you asked gives you the card that they think fits. If they have none, they say 'Go and look', and you take one card from the pile. Then it's the next player's turn. If the pile is empty, you take nothing.; When you have two cards that you think fit, say why in one sentence. Then turn both over. If they have the same letter, put the pair down and you get 1 point, and 1 more if your reason is like the one on the back of the job card. Then it's your turn again. If the letters are different, give the card back, and it's the next player's turn.; If another player thinks that a different sensor could do the job too, they can say how. If everybody agrees, they get 1 point. The pair stays as it is. For some jobs more than one sensor really would work.; If you have no cards left when it's your turn, take 2 from the pile. If the pile is empty, you miss your turn.; The game is over when all 12 pairs are on the table. The player with the most points wins, and if two have the same, both win.
- **Printable cards: 24 job and sensor cards (front and back):** JOB: Know when a washing machine drum has filled to the right level. (back: Pair A. Rising water squeezes the air in the tube, and the sensor feels the squeeze.); JOB: Know that a washing machine door is shut. (back: Pair B. When the door closes, it pushes the switch, and the chip gets a signal.); JOB: Count how many times a cycle wheel has turned. (back: Pair C. Each pass of the magnet gives one pulse, and each pulse is one turn.); JOB: Know that a car is waiting at a red light. (back: Pair D. A car is a large piece of metal, and it changes how the loop behaves.); JOB: Know that someone wants to cross the road. (back: Pair E. A press joins a switch, and the chip sees the signal.); JOB: Stop a lift door from closing on a hand. (back: Pair F. A hand in the doorway breaks the beam, and the chip sees the break.); JOB: Know that a lift is carrying too much weight. (back: Pair G. A load cell changes its signal in proportion to the weight on it.); JOB: Switch a street lamp on when it gets dark. (back: Pair H. Its electrical behaviour changes with the amount of light.); JOB: Know that a fridge has become warmer than it should be. (back: Pair I. Its signal changes with heat, so the chip can compare it with a limit.); JOB: Start a toy when someone claps. (back: Pair J. Sound makes a signal, and a loud clap makes a big one.) [picture]; JOB: Know that a toy has been tipped over. (back: Pair K. Its signal changes when its angle changes.); JOB: Open a tap when a hand is held near it. (back: Pair L. A hand reflects invisible light back to the sensor, and nothing does when the hand is gone.); SENSOR: Air pressure sensor on a thin tube from the drum (back: Pair A, the sensor half.); SENSOR: A small push switch that the door presses (back: Pair B, the sensor half.); SENSOR: A magnet on a spoke that passes a switch on the fork (back: Pair C, the sensor half.); SENSOR: A loop of wire buried in the road that notices metal above it (back: Pair D, the sensor half.); SENSOR: A push button on a post (back: Pair E, the sensor half.) [picture]; SENSOR: An invisible light beam across the doorway (back: Pair F, the sensor half.) [picture]; SENSOR: A load cell under the floor (back: Pair G, the sensor half.) [picture]; SENSOR: A light-sensitive part on top of the lamp (back: Pair H, the sensor half.); SENSOR: A heat sensor inside the fridge (back: Pair I, the sensor half.) [picture]; SENSOR: A tiny microphone (back: Pair J, the sensor half.) [picture]; SENSOR: A tilt sensor (back: Pair K, the sensor half.) [picture]; SENSOR: An infra-red sensor that looks for light bounced back from the hand (back: Pair L, the sensor half.)
- **Printable score sheet: Score sheet, to copy by hand: one row for each player, with a column for pairs and a column for reasons:** Player name; Pairs laid down (1 point each); Good reasons (1 point each); Fair arguments (1 point each); Total
- **g1s1 (5 min)**  
  *Parent does:* Cut out the 24 cards, read the rules together, shuffle, deal five each and put the rest in a pile. Everyone lays their cards behind a standing open book, fronts up, without looking at the backs.  
  *Parent says:* Each job needs a sensor that can notice the right thing. We collect pairs.  
  *Know this first:* A machine like a lift or a washing machine has a tiny computer in it, and that computer can't see or hear. So it needs sensors. Each sensor notices one kind of thing: light, heat, sound, a push, a magnet, weight. So for every job you have to ask what has to be noticed here.  
  *Child mode:* Cut out the 24 cards and read the rules together. Each card is a job or a sensor, and you want to collect pairs that fit. Shuffle the cards, deal five to each player and put the rest face down in a pile. Lay your cards behind an open book that stands on the table, and don't look at the backs.
  - Note: If you can't print the cards, write them by hand on index cards. For a child under 8 a grown-up should do the cutting.
- **g1s2 (15 min)**  
  *Parent does:* Play by the rules. Before a pair is turned over, the player says why the sensor fits the job. Anyone may argue for another sensor.  
  *Parent says:* What does this sensor notice? Is that what the job needs?  
  *Child mode:* Take turns. Read one of your cards aloud and ask somebody for the card that fits. When you have a pair, say why this sensor can do this job before you turn the cards over. If you think another sensor could do it too, say how.
  - Ask: Why does this sensor fit this job? (good: Because it notices just the thing that the job needs to know.)
  - Note: Give time for the reasons. 'The lamp only needs to know how much light there is' is a very good one.
- **g1s3 (5 min)**  
  *Parent does:* Add up the points when all 12 pairs are down. Talk about the hardest job, and about something in your day that no machine notices yet.  
  *Parent says:* What would a farmer want a sensor to notice in her field?  
  *Child mode:* When all 12 pairs are on the table, add up the points. Which job was the hardest? And is there something in your day that no machine notices yet? What sensor would it need?
  - Note: There's no right answer here. A sensor for wet soil, for birds or for somebody at the door are all good ideas.

## Experiments
### e1 · The Literal Machine Test: can somebody who only obeys a list run a crossing light? (40 min)
- **question:** Can a short list of instructions run a crossing light, if the one who follows it does exactly what each line says and nothing more?
- **predict:** Before the first run, look at your list and guess where it will fail, and why you think so. Then, before each test, guess whether it will work.
- **fair test:** Keep the same writer, the same Runner and the same list for all three cases. Only the moment when the button goes up is different. Do each case twice, because one time could be luck.
- **record:** Fill in the table for every test. Then write one sentence about what your list had forgotten and how you mended it. What this test can show is where a list goes wrong when somebody only obeys it. It can't show whether a chip ever does more than obey. What would you test next?
- **results table:** Test | When the button is pressed | My guess: works or fails | What the Runner did | Did it match what I meant?
- **s1 (5 min)**  
  *Parent does:* Lay out the three coloured squares and the button card. Write the four allowed instructions on a card: SHOW a colour, WAIT a number of slow claps, GO TO a line number, IF the button card is up GO TO a line number. Decide who is the writer and who is the Runner.  
  *Parent says:* Our Runner is a chip now. It reads one line, does it, and reads the next one. It never guesses what you meant.  
  *Know this first:* There's a tiny computer in a traffic light, a chip. It does what a list tells it, one line after another, and it never does anything that isn't on the list. Each line is called an instruction. In this test a person is the chip, and we call them the Runner. The other one is the writer, who thinks up the list.

A real chip knows only a few kinds of instructions, so we use only four. SHOW means pick up the square of that colour and hold it up, so the cars can see it, until the next SHOW. WAIT means clap slowly, once a second, and do nothing else. GO TO means jump to another line of the list and go on from there. And IF means look at the button card now. If it's up, jump to the line that's written there. If it isn't, just go on to the next line.  
  *Child mode:* Put the three colours in a row, and the button card beside them. Write the four instructions on a card, so that both of you can see them: 1. SHOW a colour. 2. WAIT a number of slow claps. 3. GO TO a line. 4. IF the button card is up, GO TO a line. Then decide who is the writer and who is the Runner. The writer keeps the button card. The card is 'up' when the writer holds it up so that the word PRESSED shows, and it's down when it lies on the table.
  - Ask: Why may the Runner do only what's written? (good: Because a chip does only what the list says.; Because then we can see what the list really says, and not what we meant.)
  - Note: If your child is the writer, you're the Runner. If a child is alone, they can cover the list with a hand, read one line at a time and do only that line.
- **s2 (10 min)**  
  *Parent does:* The writer writes the first list for a crossing light, with numbered lines. The cars have green for 5 claps, and then the list looks at the button. If the button card is up, show yellow for 2 claps and red for 5 claps, then go back to green. If it isn't up, stay green. Then the writer says where the list might fail and writes that guess down.  
  *Parent says:* Where do you think your list might go wrong, and why?  
  *Know this first:* What should a crossing light do? The cars drive, so they have green. When somebody wants to cross, they press the button. Then the cars get yellow, which means stop if you can, and then red, and now the person can cross. After a while the cars get green again. The colours here are always for the cars.

How long should the waits be? We take small numbers, so that it doesn't get boring: 5 claps for green, 2 for yellow and 5 for red. On a real road the waits are longer. And the cars should drive for 5 claps before the list looks at the button, so that they don't have to stop all the time.  
  *Child mode:* Look at the small list in the picture first, and run it once with your finger. Then write your own list with a number in front of each line. The cars have green, and you WAIT 5 before you look at the button. If the button card is up, show yellow and WAIT 2, then red and WAIT 5, and then go back to green. If it isn't up, the cars keep green. When you're ready, say where you think your list might fail.
  - Ask: Where might your list fail? (good: When the button goes up while the list isn't looking.; When two things happen right after each other.)
  - Note: Don't correct the list, because finding the gap is the point of the test. A usual first list is: 1 SHOW green. 2 WAIT 5. 3 IF button up GO TO 5. 4 GO TO 1. 5 SHOW yellow. 6 WAIT 2. 7 SHOW red. 8 WAIT 5. 9 GO TO 1. If your child is stuck, show them lines 1 to 3 and let them go on.
- **s3 (12 min)**  
  *Parent does:* Run the list in three cases, each one twice. Case A: the card never goes up, and you stop after two rounds. Case B: the card goes up while the light is green and stays up until the Runner has read the IF line. Case C: the card goes up in the middle of WAIT 5 for two claps and is down again before the wait ends. Guess before each test, then fill in the table.  
  *Parent says:* If the line says WAIT 5, clap five times and do nothing else, even if the button goes up. Look at the button only when a line tells you to.  
  *Know this first:* Now we test the list with three cases. In case A nobody wants to cross. In case B somebody presses the button and keeps pressing. In case C somebody presses for a short time and lets go, as most people do. We chose 2 claps for that, because it's shorter than the wait.  
  *Child mode:* The Runner follows the list with a finger, one line at a time. The writer holds the button card, and before each test they guess if it will work.

Case A: never put the card up. Stop after the Runner has gone through the list twice. Case B: put the card up while the light is green and keep it up until the Runner has read the IF line. Case C: when the Runner is in the middle of WAIT 5, put the card up for 2 claps and take it down again. Before you start, draw a table with these columns: Test, When the button is pressed, My guess: works or fails, What the Runner did, Did it match what I meant? Do each case twice and write one row each time.
  - Ask: What did the Runner do when the card went up in the middle of the wait? (good: Nothing, because no line said to look.; They missed it.)
  - Note: Cases A and B usually work. In B the card is still up when the Runner looks. Case C usually fails, because nobody looks during the wait. If your list gets stuck somewhere else, write down what happened, that's a find too. If C worked, the writer probably made the waits short, and that's a good answer.
- **s4 (8 min)**  
  *Parent does:* Find the line where the press got lost, and write a second list that looks at the button more often. Run case C again twice, and add a row to the table for each run.  
  *Parent says:* The Runner can't look while waiting. So how can the list look more often?  
  *Child mode:* Find the line where the press got lost. How could you change the list so that the Runner looks at the button more often? Write a second list and run case C again, twice. Add two rows to your table.
  - Ask: What is different in your new list? (good: It looks at the button after every clap.; The long wait is cut into short ones, with a look after each.)
  - Tried it? See why: While the Runner waits, they can't look. A chip can't either, when the line says wait. So the list itself has to look more often.
  - Note: The easiest way is to change line 2 to WAIT 1 and line 4 to GO TO 2. Then the Runner looks after every clap, and a press of 2 claps can't get lost. If the cars should have at least 5 claps of green, it gets harder, because a press seen after 1 clap must still wait 4 more claps before yellow. A child who wants to try can write five lines of WAIT 1, each with an IF after it, and give each IF its own place to jump to, which waits the claps that are left and then shows yellow. Real chips have another way too, an interrupt: a signal on a pin stops the chip in the middle of whatever it's doing, so that it looks. Our four instructions can't do that.
- **s5 (5 min)**  
  *Parent does:* Change places. The new writer thinks of one case the list has forgotten, for example the button pressed twice, or pressed while the light is red already, and writes one line that would help.  
  *Parent says:* What did the first list not think of? And who should have thought of it, the Runner or the writer?  
  *Know this first:* Your list works for three cases now. But in a real street many more things can happen.  
  *Child mode:* Change places, so that the Runner is the writer now. Look at the picture: the light is red already, and somebody presses again. What does the list do? Think of one more case that the list has forgotten, and write one line that would help.
  - Ask: Who should have thought of the missing case? (good: The writer, because the Runner only follows the list.; The person who wrote the list, long before it was used.)
  - Note: If the card goes up during red, the usual list ignores it, and that may be fine, because people are crossing already. What matters is that somebody thought about it.
  - Think: Could any list ever think of everything that might happen?

## Activities
### a1 · Draw how a washing machine thinks: a flowchart (25 min)
- **record:** Keep your flowchart. Colour everything it senses in one colour and everything it does in another. Write down your three 'what if' cases and what the machine does in each.
- **a1s1 (5 min)**  
  *Parent does:* Look at a washing machine from outside. Don't open any panel and don't touch the plug. Make two lists: what it has to know (door, water level, how fast the drum turns) and what it can do (let water in, turn the drum, pump water out, lock the door, beep).  
  *Parent says:* What does it have to know before it can start? And what can it do when it knows?  
  *Know this first:* Inside the machine there's a chip, a tiny computer that follows a list. It can't see anything, so it has sensors. A sensor is a part that tells the chip something, for example that the door is shut or how much water there is. And it can switch things on and off, like the motor that turns the drum, or the pump, which pushes the dirty water out through a pipe.  
  *Child mode:* Stand in front of the washing machine. Only look, don't open any panel and don't touch the plug, because the electricity from the wall can kill. Make two lists on your first sheet. In the first one write what the machine has to know: is the door shut, how much water is there, and what else? In the second one write what it can do: let water in, turn the drum, and what else?
  - Ask: How might it know that the door is shut? (good: There's a small switch that the door pushes.; There's a magnet in the door and a switch in the frame.)
  - Note: Only look. If you have no machine, use the picture and what your child knows. Any guess about a sensor is fine here.
- **a1s2 (12 min)**  
  *Parent does:* Draw the flowchart. START, then the diamond 'Is the door shut?' (no: show 'close door' and ask again, yes: open the water tap). Then 'Is there enough water?' (no: ask again, yes: close the tap). Then boxes for wash, pump out, rinse, spin, open the door, beep and END, with a diamond wherever the machine has to ask something.  
  *Parent says:* Every diamond is a question the chip asks again and again. Where does your chart go round in a loop?  
  *Know this first:* A wash goes like this. Water comes in until there's enough. The drum turns one way, then the other way, many times, and that's the wash. Then the dirty water is pumped out. Clean water comes in and goes out again to get rid of the soap, and that's called rinsing. At the end the drum turns so fast that the water flies out of the clothes through small holes, and we call that the spin. Then the door opens and it beeps.

A flowchart shows this with four shapes. An oval is where it starts or ends. A diamond is a question with the answer yes or no, so two arrows come out of it. A box is something the machine does. The arrows show what comes next. If an arrow goes back to something earlier, that part is done again, and this is called a loop.  
  *Child mode:* Take your second sheet and begin as in the picture: START, then the question 'Is the door shut?', then 'open the water tap'. Now go on by yourself. First ask 'Is there enough water?'. If no, the arrow goes back and asks again. If yes, close the tap. Then add boxes for wash, pump out, rinse, spin, open the door and beep, and finish with an oval that says END. Put in a diamond wherever the machine has to ask something.
  - Ask: Where does your chart go round in a loop? (good: Where it asks if there's enough water, because it goes back until the answer is yes.; In the wash, because the drum turns one way and then the other, many times.)
  - Note: Let your child draw it their own way. Real machines do it a little differently from each other. Only check that every diamond has two arrows out, one for yes and one for no.
- **a1s3 (8 min)**  
  *Parent does:* In a new colour add three 'what if' questions: no water for five minutes, the door open during the fast spin, and the clothes all on one side so that the drum shakes. For each one draw a diamond and a box for what the machine should do.  
  *Parent says:* What would you want the machine to do if the door opens in the spin?  
  *Know this first:* Your chart works when everything goes well. But what if something goes wrong? A machine can only deal with what somebody has thought of before. So the people who write its list ask 'what if' all the time.  
  *Child mode:* Take a new colour and add three 'what if' questions to your chart, each as a diamond with a box for what the machine should do. The first is done in the picture: what if no water comes for 5 minutes? The second: what if the door opens while the drum is spinning fast? The third: what if the clothes are all on one side and the drum shakes? What should it do?
  - Ask: What should it do if no water comes? (good: Close the tap and show a code, so that somebody looks at the pipe.; Wait a bit, and then stop with a message.)
  - Note: There are several good answers. Real machines lock the door during the spin, stop if something is wrong, and try to spread the clothes by turning slowly. We chose 5 minutes as an example.
  - Think: Which of the three would be easiest to forget, if you were writing the list?
### a2 · Be the cycle computer: find the speed of a rolling tin (25 min)
- **record:** For each tin write how far it goes in one turn, how many turns you counted, how many seconds it took, and the speed you worked out.
- **a2s1 (7 min)**  
  *Parent does:* Stick a small piece of masking tape on the flat end of the tin, at the edge, as the dot. Put the string once around the tin where it touches the floor, mark where it meets its end, and measure that length with a ruler. Write it down as the distance of one turn.  
  *Parent says:* After one turn the whole edge has touched the floor once. So how far has the tin gone?  
  *Know this first:* On a cycle with a speedometer there's a small magnet on a spoke of the wheel. Each time it comes past a little switch, the computer gets a signal, and we call one such signal a pulse. So it knows that the wheel has turned once. On your tin, the piece of tape is the magnet.

How far does a wheel go in one turn? Its edge rolls along the floor, and after one turn the whole edge has been on the floor once. So it goes exactly as far as it is long around the edge, and that we can measure with a string.  
  *Child mode:* Stick a small piece of tape on the flat end of the small tin, right at the edge. That's your dot. Now put the string once around the tin, where it will touch the floor, and mark the place where the string meets its own end. Lay the string straight along the ruler and measure up to the mark. Write it down. That's how far your tin goes in one turn.
  - Ask: How far does your tin go in one turn? (good: About 31 centimetres, if it's 10 centimetres across.; As far as the string that fits around it once.)
  - Note: For a tin 10 centimetres across it's about 31 centimetres, because the way around a circle is always a little more than 3 times the way across. Any tin will do, if you measure it.
- **a2s2 (10 min)**  
  *Parent does:* Stick 2 metres of tape on the floor. Start with the dot down and roll the tin slowly along the line. Count each time the dot touches the floor again, without the start, and count half a turn at the end as a half. Time the roll. Speed is turns times the length of one turn, divided by the seconds.  
  *Parent says:* What do you get for turns times the length of one turn? It should be close to the length of our line. Is it?  
  *Know this first:* Speed tells us how far something goes in one second. So we need two things, how far the tin went and how many seconds it took. Then we divide the distance by the seconds. Say your tin turns 6 times, one turn is 31 centimetres, and it takes 3 seconds (these numbers are only an example). Then it went 6 times 31, which is 186 centimetres, and 186 divided by 3 is 62. So it went 62 centimetres in every second.  
  *Child mode:* Stick a line of tape on the floor, 2 metres long. Put the tin at one end with the dot touching the floor, and roll it slowly along the line. One of you counts each time the dot touches the floor again (the start doesn't count, and half a turn at the end is a half). The other one measures the seconds. Then work it out: turns times the length of one turn, divided by the seconds.
  - Ask: Turns times the length of one turn: is it close to 200 centimetres, the length of the line? (good: Yes, nearly. We couldn't count the last bit of a turn exactly.)
  - Note: With a tin 10 centimetres across you'll count about 6 and a half turns. The speed depends on how you roll it, so there's no right answer. If the distance is far from 200 centimetres, the tin probably rolled off the line, so roll it more slowly.
- **a2s3 (8 min)**  
  *Parent does:* Measure the big tin with the string, guess how many turns it needs for the 2 metres, then roll it and count. Then time just one turn, from dot down to dot down, three times, and take the middle time. Speed is the length of one turn divided by this time.  
  *Parent says:* Will the big tin need more turns or fewer for the same line? Why?  
  *Know this first:* When you're on a cycle there's no end of the line. So the computer can't wait till you've arrived. It measures the time from one pulse to the next, which is just one turn, and works out the speed from that. Then it does it again with the next turn.  
  *Child mode:* Measure the way around the big tin with the string, as you did before. How many turns will it need for the same line? Guess first, and then roll it and count. Now be the computer: start the clock when the dot is down, and stop it when the dot is down again. Do that three times and take the time in the middle (not the longest and not the shortest). The speed is the length of one turn divided by that time.
  - Ask: Why does a cycle computer have to be told how big the wheel is? (good: Because it only gets the turns, and it can't know how far each turn goes.; With a bigger wheel you go further in one turn, so the same pulses mean a higher speed.)
  - Note: A tin 15 centimetres across goes about 47 centimetres in one turn, so it needs a bit more than 4 turns. Timing one turn by hand is rough. That's why you do it three times and take the middle one, so that one bad try doesn't count.
  - Think: When a tyre gets old it wears down, and the wheel is a little smaller. Will the speed on the display be too high or too low then?
### a3 · Four chairs: who decides what a machine may do? (20 min)
- **record:** Write one rule for each scene, and one thing the four people couldn't agree on.
- **a3s1 (5 min)**  
  *Parent does:* Write four role cards and put one on each chair. Maker: the company that made the machine. Owner: the family who bought it. Repairer: has a stall and mends such machines. Neighbour: lives beside the place where old electronics are broken up.  
  *Parent says:* All four have to do with the same machine. What do you think each of them wants?  
  *Know this first:* Many machines have a chip in them, a tiny computer that follows a list. If the chip or the board it sits on breaks, the machine stops, and only the maker has the list. When such a thing is thrown away, we call it e-waste. Many people in India live from taking it apart for the metal, often without gloves or masks, and the smoke goes to the houses around.  
  *Child mode:* Write four cards and put one on each chair. MAKER: my company made the machine. OWNER: my family paid for it. REPAIRER: I have a stall and mend such machines. NEIGHBOUR: I live beside the place where old machines are burnt and broken up.
  - Note: People like the Neighbour are hardly ever asked. Let your child decide what the Neighbour feels and says.
- **a3s2 (12 min)**  
  *Parent does:* Play both scenes, about 6 minutes each. In each scene sit on every chair for about a minute and say what that person wants and why. Scene 1: a talking toy is silent because its maker switched off the computer it needs. Scene 2: a washing machine's board has failed, the maker says buy new, the repairer says it could be mended.  
  *Parent says:* What does this person want, and what's their best reason?  
  *Know this first:* In scene 1 there's a talking toy. To answer you, it sends what you said through the internet to a big computer that belongs to the maker. Now the maker has switched that computer off, because it costs money every month, and the toy is silent, though nothing in it is broken. In scene 2 the board of a washing machine has failed. The maker says, buy a new machine. The repairer says, I could mend it if I had the plan of the board.  
  *Child mode:* Play scene 1. Sit on the first chair, read the card and say what this person wants, and why. Then go to the next chair, until you've been on all four. Take about a minute for each. If somebody is playing with you, they can answer from another chair. Then do the same with scene 2.
  - Ask: Who was the hardest to speak for? (good: The one I didn't agree with, because I had to find a good reason for them.; The Neighbour, because nobody usually asks them.)
  - Note: Don't say who is right. If your child says something without a reason, ask for the best reason this person could have.
- **a3s3 (3 min)**  
  *Parent does:* Write one rule for each scene, and one thing the four people couldn't agree on.  
  *Parent says:* Which rule would all four accept?  
  *Know this first:* A rule is fair if you'd accept it on every chair, also on the one you didn't like.  
  *Child mode:* Write one rule for the toy and one for the washing machine. Would you accept them on all four chairs? Then write down one thing that the four couldn't agree on.
  - Ask: What couldn't the four agree on? (good: How many years a maker has to keep parts.; Who should pay when the machine is thrown away.)
  - Note: Some of these questions have no answer that suits everyone. Real governments are arguing about them too.
  - Think: Who else has to do with the machine, and has no chair?

## Projects
### p1 · The tiny computer hunt: find the machines with a chip in your home (65 min, 3 days)
- **record:** Make a table with four columns: the thing, what it senses, one rule it follows, and what it does. Mark the ones you weren't sure about.
- **schedule:** day 1: Find and draw 8 things that may have a chip, with the clues. (20 min); day 2: Choose 3 and write what each senses, one rule, and what it does. (20 min); day 3: Ask about the oldest one and draw its life. (25 min)
- **p1s1 (20 min)**  
  *Parent does:* Find 8 things at home that may have a chip inside, draw each one and write its clues. Don't open anything and don't poke into a socket.  
  *Parent says:* Which things in our home remember something, or count time, or beep?  
  *Know this first:* We're looking for microcontrollers. That's a whole small computer on one chip, which is built into a machine and follows a list of instructions. You can't see it from outside, but there are clues. Something that counts time, beeps, shows numbers or remembers what you set must have something in it that follows a list. A lamp with a plain switch doesn't need one.  
  *Child mode:* Go through your home with your notebook and find 8 things that may have a chip inside. Draw each one and write down the clues: a display, buttons, a beep, a timer, a remote, or that it remembers something. Only look. Don't open anything and don't poke into a socket, because that electricity can kill.
  - Ask: Which thing surprised you most when you found it? (good: A thing that has no screen but still remembers a setting.; An old toy that talks.)
  - Note: You can't be sure from outside, so 'probably' is fine. A cheap rice cooker with one lever usually has no chip, and one with buttons and a display has. If you don't find 8, count a phone, a TV remote, a lift or a traffic light too.
- **p1s2 (20 min)**  
  *Parent does:* Choose 3 of the 8 things. For each write what it senses, one rule that starts with 'if', and what it does, as in the picture of the rice cooker.  
  *Parent says:* What does it notice? And what does it do then?  
  *Know this first:* Every machine with a chip does the same three things. It senses something, which means that a part inside tells the chip about heat or a button or the time. Then it decides with a rule that starts with 'if'. And then it does something, like switching a heater or a light.  
  *Child mode:* Choose 3 of your 8 things. For each one write a row like the one in the picture: what it senses, one rule that starts with 'if', and what it does. If you aren't sure, write your best guess and put 'guess' beside it.
  - Ask: What's one rule that your thing follows? (good: If a number gets too high, switch something off.; If somebody presses a button, do something.)
  - Note: The rule needn't be exact. 'If somebody presses a key, send a signal to the TV' is a good one.
- **p1s3 (25 min)**  
  *Parent does:* Take the oldest thing on the list. Ask a grown-up or a neighbour where it was bought, whether it was ever mended and what will happen to it at the end. Draw its life as a strip, with every person who had to do with it.  
  *Parent says:* Who made it, who sold it, who mended it, and where will it go?  
  *Know this first:* A machine has a life too. Somebody dug up the metal for it, somebody built it, somebody sold it, and perhaps somebody mended it. When nobody wants it any more, it's called e-waste, and somebody takes it apart.  
  *Child mode:* Take the oldest thing on your list. Ask a grown-up or a neighbour where it was bought, if it was ever mended, and what they think will happen to it when it stops. Then draw its life as a strip with at least four pictures, and put in every person who had to do with it.
  - Ask: Who has to do with this machine, from the beginning to the end? (good: The maker, the shop, our family, perhaps a repairer and somebody who collects scrap.; Many more people than I thought.)
  - Note: If your family has a story about something that was mended again and again, tell it now.
  - Think: Who gets to decide when a machine is too old to mend?

## Challenges
### ch1 · Write the list for a lift in a four-floor building (40 min)
- **problem:** Write the rules for a lift in a building with the floors 0, 1, 2 and 3, where 0 is the ground floor. It should remember every button that's pressed, leave nobody waiting for ever, and travel as little as it can. There's more than one good answer.
- **your turn:** What did you add to make your list fair and safe? And what if the building had twenty floors and four lifts? What would your list need then?
- **constraints:** The lift has to remember every button that's pressed, even while it's moving.; It may not move when something is in the doorway or when it's too heavy.; Test it with this: the lift is on floor 1, and people press 2, then 0, then 3.; Count the floors it travels with each way of choosing, and compare them.
- **general:** In the order pressed. That seems fair, but the lift may go up and down a lot.; Nearest first. It saves floors, but somebody far away may have to wait very long.; Sweep: go all the way in one direction and stop where people want to, then turn round. It saves floors, and everybody gets their turn.
- **creative:** A lift that remembers where most people get in at this time of the day and waits there.; A lift that keeps its door open longer when somebody comes with a wheelchair or many bags, and says the floor aloud.; A lift that goes to the ground floor in a fire, opens its door and stays there.
- **ch1s1 (8 min)**  
  *Parent does:* Draw the strip with floors 0 to 3 and put the coin on floor 1. Write at least three rules the lift must always follow, each starting with 'if', for example: if something is in the doorway, keep the door open, or if it's too heavy, don't move.  
  *Parent says:* What does the lift have to check before it moves?  
  *Know this first:* A lift is run by a chip, a tiny computer that follows a list of rules. It gets signals from the buttons, from a beam of light across the doorway that we can't see, and from a part under the floor that measures the weight. Most rules start with 'if', because the lift has to check something before it does something. And it goes through its rules again and again, many times a second.  
  *Child mode:* Draw a strip with four boxes, one above the other, and number them 0 to 3 from the bottom. Put the coin on floor 1, it's your lift. Now write at least three rules that it must always follow, each starting with 'if'. For example: if something is in the doorway, keep the door open.
  - Note: The safety rules come first in the list, and a real lift checks them all the time.
- **ch1s2 (12 min)**  
  *Parent does:* With the lift on floor 1 and the calls 2, 0, 3, try the three ways and count the floors: in the order pressed, nearest first (go up if two are equally near), and sweep (keep going one way, stop at every call, then turn round).  
  *Parent says:* Which way travels the fewest floors? And is it fair to everybody?  
  *Know this first:* Now several people have pressed a button. Where should the lift go first? There are three well-known ways. First come, first served: go in the order the buttons were pressed. Nearest first: always go to the nearest floor that somebody wants, and if two are equally near, go up. Sweep: keep going in one direction and stop at every floor that's wanted, then turn round. We count the floors, because every floor takes time and electricity.  
  *Child mode:* The lift is on floor 1, and people press 2, then 0, then 3. Move the coin in the first way, as in the picture: from 1 to 2 is 1 floor, from 2 to 0 is 2 floors, and from 0 to 3 is 3 floors, so it's 6. Now start again on floor 1 and try nearest first, and then sweep (begin by going up). Count the floors each time. Which way travels least?
  - Ask: Which way travels the fewest floors? (good: Nearest first and sweep both need 5. In the order pressed it's 6.; The two that don't go back and forth.)
  - Note: In the order pressed: 1 + 2 + 3 = 6. Nearest first: from floor 1, floors 2 and 0 are equally near, so it goes up to 2, then 3, then down to 0, and 1 + 1 + 3 = 5. Sweep does the same here, so it's also 5.
- **ch1s3 (10 min)**  
  *Parent does:* Write one new rule for each: when nobody has called for a while, for somebody who can't see the display or uses a wheelchair, and for a fire. Try the rules with the coin.  
  *Parent says:* Who might find it hard to use our lift?  
  *Know this first:* A good writer thinks of things that don't happen every day, and of people who aren't like them.  
  *Child mode:* Write one new rule for each of these. What should the lift do when nobody has called it for a while? How can it help somebody who can't see the display, or somebody in a wheelchair who needs more time? And what should it do when there's a fire? Try your rules with the coin.
  - Ask: What should an empty lift do? (good: Wait on the floor where most people get in.; Go to the ground floor and save electricity.)
  - Note: Many lifts say the floor aloud and have raised numbers that you can feel. In a fire many go to the ground floor, open the door and stay there. People should take the stairs in a fire and never the lift, because the power can fail or smoke can get in.
- **ch1s4 (10 min)**  
  *Parent does:* Write your own list and test it from floor 2 with the calls 3, 0 and 1. Count the floors, and check whether anybody could wait for ever.  
  *Parent says:* Does anyone wait for ever with your rules?  
  *Know this first:* Now mix the best ideas into your own list. There's one thing to check at the end.  
  *Child mode:* Write your own list. Then put the coin on floor 2, and let people press 3, then 0, then 1. Follow your list and count the floors. Who waited longest? And could it happen with your rules that somebody waits for ever?
  - Ask: Could somebody wait for ever with your rules? (good: Yes, if the lift always goes to somebody nearer.; No, because my lift goes all the way up and all the way down.)
  - Tried it? See why: With nearest first, somebody far away may wait a very long time, if new people near the lift keep pressing.
  - Note: From floor 2 with 3, 0, 1: in the order pressed it's 1 + 3 + 1 = 5 floors. Nearest first (up if equal) and sweep both go to 3, then 1, then 0, and that's 1 + 2 + 1 = 4.

## Worksheets
### Inputs, outputs and lists (core) (core, 15 questions)
1. (mcq) A toy's chip has a button joined to one pin and a buzzer to another. Which pin is an input?  
   Options: The one joined to the buzzer / The one joined to the button / Both of them / Neither of them  
   **Answer:** The one joined to the button. *Why:* The button tells the chip something, so that pin is an input. The chip makes the buzzer beep, so that pin is an output.
2. (fill) The list of instructions that a chip follows is called a ____.  
   **Answer:** ['program']. *Why:* A program is a list of instructions, and the chip does them in order, one after another.
3. (match) Match each part to what it does.  
   **Answer:** a push button → an input that says pressed; a buzzer → an output that makes a sound; a light sensor → an input that reads brightness; a motor → an output that moves something. *Why:* The button and the light sensor tell the chip something. The buzzer and the motor do something when the chip tells them to.
4. (mcq) Which job suits a microcontroller better than a phone's main computer?  
   Options: Editing a long video / Browsing many web pages / Running a rice cooker for ten years / Playing a new game  
   **Answer:** Running a rice cooker for ten years. *Why:* Cooking rice is one small job that never changes, so a cheap chip with one program is enough. The others need many programs and a lot of memory.
5. (truefalse) A microcontroller always has a screen and a keyboard.  
   **Answer:** False. *Why:* Most have neither. In a lift or a toy the chip has only its pins, which are joined to sensors, buttons and motors.
6. (sort) Sort each thing as an input or an output.  
   **Answer:** a push button → Input; a lamp → Output; a heat sensor → Input; a water valve → Output; a microphone → Input; a motor → Output. *Why:* Everything that tells the chip something is an input, and everything that the chip switches is an output.
7. (order) Put the four steps of a loop in order.  
   **Answer:** ['Read the sensors', "Ask the 'if' questions", 'Switch the outputs', 'Go back to the start']. *Why:* First it reads, then it decides, then it acts, and the last line sends it back to the top.
8. (mcq) In a program, what is an 'if' for?  
   Options: To make the chip run faster / To store a number / To switch the power off / To choose between two paths by asking a yes-or-no question  
   **Answer:** To choose between two paths by asking a yes-or-no question. *Why:* An 'if' asks something, and the chip does one thing when the answer is yes and another when it's no. Without it, a chip couldn't react to anything.
9. (write) Write three lines of instructions for a lamp that is on only while you hold a button down.  
   **Answer:** For example: 1. If the button is pressed, switch the lamp on. 2. If the button is not pressed, switch the lamp off. 3. Go back to line 1.. *Why:* The chip has to check the button again and again, so there has to be a loop. And it needs a line for switching the lamp off, or the lamp would stay on after you let go.
10. (draw) Draw a chip, a button and a buzzer. Show with arrows which way each signal travels.  
   **Answer:** An arrow from the button to the chip, and an arrow from the chip to the buzzer.. *Why:* The button tells the chip something, so its arrow goes in. The chip tells the buzzer what to do, so that arrow goes out.
11. (mcq) A street lamp has a light sensor. What does its chip compare the reading with?  
   Options: A threshold number / The name of the street / The time on your watch / The colour of the lamp  
   **Answer:** A threshold number. *Why:* The program has a number in it, the threshold. When the reading falls below this number, the lamp goes on.
12. (truefalse) A traffic signal that runs on a fixed timer needs no sensors at all.  
   **Answer:** True. *Why:* It only counts seconds, and it can do that by itself. It needs a sensor only if it should notice cars or people.
13. (fill) In 2005 a cheap board called the ____ made chips easy for students and artists to use.  
   **Answer:** ['Arduino']. *Why:* Massimo Banzi and others made it in 2005, and it was built on Wiring, the work of Hernando Barragán.
14. (perspective) A washing machine's board has failed. Should the family mend it or buy a new machine?  
   **Answer:** No single right answer. *Why:* Both have a good reason. It helps to ask how many more years the old one would run, and how much water the new one would save.
15. (write) What would you want to find out before you throw away an old toy with a chip in it?  
   **Answer:** A good answer lists questions such as: can it be mended, can someone use it, where do old toys go, who handles them.. *Why:* You can't decide this well without knowing who could still use it, who could mend it, and who has to take it apart at the end.
### Readings, counts and what a chip can miss (stretch) (stretch, 15 questions)
1. (mcq) A magnet passes a switch on the fork 5 times in 2 seconds. How many turns a second is that?  
   Options: 10 / 2.5 / 5 / 0.4  
   **Answer:** 2.5. *Why:* 5 turns in 2 seconds, so in one second it's half of 5, which is 2.5. If you got 10, you multiplied.
2. (count) A wheel is 2 metres round. It turns 3 times every second. What is its speed in metres per second?  
   **Answer:** 6. *Why:* In one second it turns 3 times, and each turn is 2 metres, so it's 3 times 2 metres.
3. (mcq) Which rule would help a chip find a drum that never drains?  
   Options: Turn the drum faster / Open the door / Fill the drum again / If the water number doesn't fall for 10 minutes, stop and show an error  
   **Answer:** If the water number doesn't fall for 10 minutes, stop and show an error. *Why:* If the water should be gone after ten minutes and the number hasn't changed, something is wrong, and a person should look. We chose ten minutes as an example.
4. (truefalse) If a sensor says the water is low, there really is little water.  
   **Answer:** False. *Why:* The sensor may be blocked, dirty or broken. The chip believes it anyway, and that's why a good program also checks if a reading makes sense.
5. (odd) Which one is the odd one out, and why? A push button, a tilt sensor, a lamp, a microphone.  
   **Answer:** The lamp, because it is an output. The other three are inputs.. *Why:* The chip switches the lamp. The other three tell the chip something.
6. (mcq) A chip checks a button every 5 seconds. A press lasts half a second. About how many presses are caught?  
   Options: Every one / None at all / About 1 in 10 / About half  
   **Answer:** About 1 in 10. *Why:* The chip notices a press only if it looks during that half second. Half a second fits into 5 seconds ten times, so about 1 press in 10 is caught.
7. (write) Why does splitting 'wait 5 seconds' into five waits of 1 second, each followed by a check, help?  
   **Answer:** It looks at the button five times instead of once, so a short press is far less likely to be missed.. *Why:* While it waits, the chip can't look. With five short waits it looks five times, so a press that lasts a second or more isn't missed.
8. (sort) Sort each thing as 'probably has a microcontroller' or 'probably has none'.  
   **Answer:** a rice cooker with a display → Probably has one; a steel spoon → Probably has none; a talking toy → Probably has one; a wooden bat → Probably has none; a lift → Probably has one; a plain torch with a single switch → Probably has none. *Why:* Things that show numbers, remember what you set or talk have something inside that follows a list. A spoon, a bat and a torch with one switch don't need that.
9. (mcq) A phone also holds small chips for charging and touch. What is true of each such chip?  
   Options: It does one job with its own small program / It runs the same games as the main processor / It has no memory / It needs a keyboard  
   **Answer:** It does one job with its own small program. *Why:* There are several small chips in a phone beside its main processor, and each has its own little job and its own program.
10. (perspective) Who deserves credit when a new tool is built on someone else's earlier work?  
   **Answer:** No single right answer. *Why:* Both have a point, and many people would name both. The same question comes up with the Arduino, which was built on Wiring.
11. (draw) Draw a flowchart with one question diamond for a lamp that switches on when it is dark.  
   **Answer:** A START oval and a diamond: 'Is the light reading low?' A YES arrow goes to 'Switch lamp on'. A NO arrow goes to 'Switch lamp off'. Both arrows then return to the diamond.. *Why:* The question is asked again and again, so both arrows have to go back to the diamond. If they didn't, the lamp would be set once and never change.
12. (mcq) Why is it useful that Shakti processor designs from IIT Madras are published openly?  
   Options: They run faster than any other chip / Nobody can copy them / They need no power / Students and makers can read how a processor is built  
   **Answer:** Students and makers can read how a processor is built. *Why:* When a design is published, anyone can read it, learn from it and make it better. It doesn't make the chip faster.
13. (count) A traffic signal's whole cycle takes 90 seconds. How many full cycles happen in one hour?  
   **Answer:** 40. *Why:* An hour has 60 times 60 seconds, which is 3,600. And 3,600 divided by 90 is 40.
14. (write) A toy always gives the same reply. Give one reason a maker might do this, and one drawback.  
   **Answer:** A reason: it is cheap and safe, since the maker has checked every reply. A drawback: it cannot answer a new question, and it gets dull.. *Why:* Somebody has checked every sentence of this toy, so it can't say anything bad. But it can't say anything new either.
15. (truefalse) E-waste is a problem only in rich countries.  
   **Answer:** False. *Why:* India has a great deal of it. Many people here live from taking it apart, often without any protection.
### Trusting sensors, fair rules and open questions (challenge) (challenge, 15 questions)
1. (write) A washing machine pumps water out, and its sensor says the water isn't going down. Give two reasons why the sensor may be wrong, and one way to check.  
   **Answer:** The tube may be blocked, or the sensor may be broken. To check, look through the window of the door, or compare with a second sensor.. *Why:* If you can't see the water yourself, you need something else to compare with. That's why two different sensors are safer than one.
2. (mcq) A lift has two weight sensors that disagree. What should a safe design do?  
   Options: Trust the lower reading / Trust the higher reading / Stop and show an error / Ignore both readings  
   **Answer:** Stop and show an error. *Why:* If the two don't agree, at least one is wrong, and the chip can't know which. With people in the lift it's better to stop and call somebody.
3. (perspective) A talking toy needs a computer that belongs to its maker, and the maker switches it off. Who should have to keep the toy working?  
   **Answer:** No single right answer. *Why:* The family paid for a toy that works, and the maker can't pay for the computer for ever. One fair way may be that the maker tells everyone how the toy works before switching it off.
4. (mcq) Chip A checks a sensor 10 times a second, and chip B 1000 times. Which uses more power, and why?  
   Options: A, because it waits more / B, because it does more steps each second / Both the same / Neither uses power  
   **Answer:** B, because it does more steps each second. *Why:* Every check is work for the chip and needs a little power. B checks a hundred times as often as A. It also notices a change sooner, so somebody has to choose what matters more.
5. (count) A wheel is 2 metres round. The time between two pulses is 0.5 seconds. What is the speed in metres per second?  
   **Answer:** 4. *Why:* In half a second the wheel goes 2 metres, so in a whole second it goes twice as far, and that's 4 metres.
6. (truefalse) Ada Lovelace's notes of 1843 were written for a machine that was never built in full.  
   **Answer:** True. *Why:* Charles Babbage planned the Analytical Engine, but it was never finished. Ada Lovelace wrote down how it could be programmed.
7. (draw) Draw a flowchart in which a rice cooker turns its heater low when the pot is hot enough.  
   **Answer:** An oval START and a diamond: 'Is the heat at the limit?' YES goes to 'Turn the heater low'. NO goes to 'Keep the heater on'. Both arrows go back to the diamond.. *Why:* The chip reads its heat sensor again and again. As long as the number is below the limit, the heater stays on.
8. (write) An automatic tap starts for a hand but not for a clear glass. Give one possible reason.  
   **Answer:** An infra-red sensor looks for light bounced back. A clear glass lets most light pass, so little returns.. *Why:* The tap sends out infra-red light and waits for it to bounce back. Clear glass lets most of it through, so hardly anything comes back.
9. (mcq) A repairer cleaned a blocked tube and saved a board. Which reason supports buying a new machine anyway?  
   Options: A newer machine may use less water over its life / Old machines never work again / Chips cannot be mended / Repairers are not allowed  
   **Answer:** A newer machine may use less water over its life. *Why:* If the new machine saves a lot of water every day, that's a real reason. Whether it's enough depends on how many years each machine would run.
10. (order) Put the steps of an error check in order.  
   **Answer:** ['The drum begins to drain', 'The chip starts a ten-minute count', 'The level stays the same all that time', 'The chip stops and shows an error code']. *Why:* Somebody wrote this rule before anything went wrong. The chip counts the time, compares the numbers, and stops if they don't change.
11. (mcq) Which statement about microcontrollers and phones is most accurate?  
   Options: They have nothing to do with each other / A phone has no microcontrollers / The line is blurred, since some chips do both jobs / A microcontroller is always bigger  
   **Answer:** The line is blurred, since some chips do both jobs. *Why:* A phone has many small chips inside it, and some microcontrollers are now strong enough for several programs. So people draw the line in different places.
12. (truefalse) A chip that does millions of steps a second can still miss a very short press, if its program is busy with something else.  
   **Answer:** True. *Why:* It's fast, but it does only what its list says just now. If the list doesn't look at the button at that moment, the press is missed.
13. (write) Name one person or group left out of the story of computers, and say what they did.  
   **Answer:** One answer is the six women who programmed the ENIAC. Another is Hernando Barragan, whose Wiring work the Arduino team used. A third is Margaret Hamilton, who led the Apollo software team.. *Why:* Many people worked on computers and chips, and often only one or two names are told.
14. (perspective) Should a lift's list of rules be open, so anyone can read and change it?  
   **Answer:** No single right answer. *Why:* If many people can read the list, they'll find mistakes, and a repairer can understand it. But a wrong change could hurt somebody in the lift.
15. (odd) Which is the odd one out, and why? A loop, an 'if', a bug, a pin.  
   **Answer:** A pin, because it is a part of a chip. The others belong to a program.. *Why:* A pin is a piece of metal that you can touch. The other three belong to the list.

## Videos
- **A short clear explainer on what a microcontroller is and how it differs from a computer (to be found)** (, 5 min) id `to find`: To see a microcontroller on a real board, with its pins, and hear how it differs from a phone's computer. *Check:* Nobody has watched any. Choose one that is 2 to 8 minutes, accurate, and with no scary or clickbait style.
- **A short explainer on how a washing machine, a lift or a traffic light is controlled (to be found)** (, 5 min) id `to find`: To see sensors and outputs at work inside an everyday machine. *Check:* Nobody has watched any. It must show no mains-electricity experiments a child could copy.
- **PROGRAMMING for kids: Basic concepts, Part 1** (Smile and Learn - English, 4 min) id `_j4Lj-BT00g`: To hear, in very simple words, that a program is a list of step-by-step instructions that a machine follows. *Check:* Made for primary-school children; about 4 minutes. Not watched; it does not mention microcontrollers.

## Quiz
1. (mcq) What is a microcontroller?  
   Options: A sensor that measures heat or light / A bigger copy of a phone's processor / A small computer on one chip that does one job / A list of instructions on paper  
   **Answer:** A small computer on one chip that does one job. *Why:* It has a processor, memory and pins on one chip, and it's built into a machine to do one job. A sensor only tells it something, and the list of instructions is what it follows.
2. (mcq) The chip in a rice cooker with a display runs one program from the moment it gets power. What's different in a phone?  
   Options: You choose which of many programs it runs / It runs one program all its life / It has no memory / It needs no power  
   **Answer:** You choose which of many programs it runs. *Why:* A phone has many programs stored, and you choose which one runs. The rice cooker's chip has only one. But the line isn't sharp, because there are microcontrollers inside a phone too.
3. (mcq) There's a hand in the doorway when a chip is switched on. Its whole list is: 'Check the beam. If it is broken, beep.' The hand goes away, and a minute later another hand comes. What happens?  
   Options: It beeps for both hands / It beeps for ever / It never beeps / It beeps only for the first hand, because nothing sends it back to check again  
   **Answer:** It beeps only for the first hand, because nothing sends it back to check again. *Why:* There's no loop in this list. The chip checks once, beeps for the first hand, and then the list is over. It would need a line that says go back to the start.
4. (mcq) A toy's motor needs much more current than a pin of the chip can give. How is it done?  
   Options: The motor is joined straight to the pin / The pin works a bigger switch, and the big current goes through that to the motor / The motor sends its own signal to the chip / The chip is changed for one without pins  
   **Answer:** The pin works a bigger switch, and the big current goes through that to the motor. *Why:* The pin gives only a tiny current, but that's enough to work a bigger switch, for example a transistor. The big current goes through that switch to the motor, in the same way that the fan's current goes through the switch on the wall and not through your finger.
5. (truefalse) If there's a mistake in its list, a chip notices it and corrects it.  
   **Answer:** False. *Why:* It can't, because it only does what the list says, and it does the mistake too. Only people can find it, by testing the list.
6. (mcq) A cycle computer's chip counts 4 pulses in 2 seconds. The wheel is 1.5 metres round. What speed does it work out?  
   Options: 2 metres per second / 6 metres per second / 3 metres per second / 1.5 metres per second  
   **Answer:** 3 metres per second. *Why:* 4 pulses are 4 turns, and 4 times 1.5 metres is 6 metres. That took 2 seconds, so in one second it's 3 metres. If you got 2, you divided the turns by the time and forgot how big the wheel is.
7. (mcq) The light sensor of a street lamp is covered with dust and says 'dark' at noon. What does the lamp do?  
   Options: It goes on, because the chip believes the reading / It stays off, because it's day / It breaks at once / It waits until evening  
   **Answer:** It goes on, because the chip believes the reading. *Why:* The chip has only the reading. It can't look up at the sky, so for the chip it's dark.
8. (mcq) A farmer wants a chip to start the water pump when the soil is dry and stop it when it's wet. What has to be joined to the chip's pins?  
   Options: A screen and a keyboard / A sensor that notices wet soil, and a switch for the pump / The pump as an input, and the soil sensor as an output / Two buzzers  
   **Answer:** A sensor that notices wet soil, and a switch for the pump. *Why:* The soil sensor tells the chip something, so it's an input. The chip switches the pump, so the switch for the pump is an output. The other way would mean that the pump tells the chip and the sensor does the work.
9. (mcq) Why did people once laugh at the idea of a computer in a toaster?  
   Options: Computers were huge and very expensive then / A toaster is too hot for a chip / Nobody had electricity / Bread can't be sensed  
   **Answer:** Computers were huge and very expensive then. *Why:* In the 1960s a computer filled a room and cost more than a house. When all of it fitted on one cheap chip, nobody laughed any more.
10. (mcq) A repairer says: 'Give me the parts and the information, and I'll mend it.' What is the repairer asking for?  
   Options: Open-source hardware / E-waste / Right to repair / Sleep mode  
   **Answer:** Right to repair. *Why:* The right to repair means that people can get what they need to mend a thing. E-waste is what the thing becomes if nobody can.
11. (mcq) The batteries in a TV remote last very long. Why?  
   Options: Its chip sleeps until you press a key / Its chip is very fast / Its chip has many pins / Its chip is black  
   **Answer:** Its chip sleeps until you press a key. *Why:* The chip sleeps nearly all the time and then uses hardly any power. When you press a key, it wakes up, sends its signal and sleeps again.
12. (mcq) A washing machine is unplugged for a month and then plugged in again. What happened to the program in its chip?  
   Options: It's lost and has to be written again / It waits for someone to put in a disk / It's still in the chip, and it starts when the power comes / It went on running without the plug  
   **Answer:** It's still in the chip, and it starts when the power comes. *Why:* The list is kept in memory that doesn't need power, like writing in a notebook. When the power comes back, the chip starts again from the first line.

## Applications
- A washing machine has a sensor for the water and a lock on the door, so it takes only as much water as it needs, and nobody can reach into the drum while it's spinning.
- In a big city many traffic lights change their times during the day. Some notice waiting cars with a wire under the road, so that nobody waits at an empty crossing.
- The speedometer on a cycle counts how often the wheel turns, and from that it works out how fast you are and how far you've gone.
- A lift remembers every button that was pressed and works out the order. It keeps the door open when somebody is in the doorway, and it doesn't move when it's too heavy.
- A rice cooker with a display watches the heat of the pot. When all the water is gone, the pot gets hotter very quickly, and then the chip turns the heater low.
- In a village a chip can switch on the water pump when the tank is nearly empty and switch it off when it's full, so nobody has to walk there to look and no water runs over.

## Spotted around us
- Next time you're in a lift with several people, look which floors were pressed first. Does the lift go in that order? Try to find its rule.
- At a traffic light, count the seconds of green and of red aloud. Are they the same the next time round? And in the evening, when there are more cars?
- Look at a washing machine that's running, from outside. The door won't open in the middle of the wash. How may the machine know that it mustn't open it now?
- If you see a cycle with a small display on its handlebar, look at the front wheel. Can you find the magnet on a spoke and the little box on the fork? They nearly touch. Why, do you think?
- Press the button of a talking toy a few times. Does it always say the same, or does it have several sentences? Count them.
- At a tap that opens by itself, move your hand slowly closer until the water starts. Where is the place? Then try it with a dark cloth in front of your hand.

## Open questions
- **Can a machine that follows a list ever understand what it is doing, or only appear to?** Nobody has found a test that shows whether somebody really understands or only gives the right answers. Philosophers like John Searle say that following rules is not understanding. Others say that our own brain also follows rules of some kind, and we do understand. We don't know yet.
- **Who is responsible when a rule written into a machine harms someone?** It could be the person who wrote the list, the company that sold the machine, the one who set it up or the one who used it. Courts in different countries decide differently, and the laws are still changing.
- **For how many years should a maker keep a machine mendable, with parts and information for repairers?** If it's a long time, the maker has to keep parts and people for it, and that costs money. If it's short, more machines are thrown away. India's government opened a website for the right to repair in 2022, and some countries have made rules. What a fair time is, people don't agree.
- **How can old electronic things be recycled safely and fairly?** In 2022 people threw away about 62 million tonnes of electronic things. Only about 22 out of every 100 tonnes were properly collected and recycled. In India many people live from taking old devices apart, often without any protection. How can they keep their work and stay healthy, and how do we get all the metals back? Nobody has solved that yet.
- **Should India make its own chips, or buy them from others?** A chip factory costs a huge amount of money and needs materials from many countries. Some people say India needs its own, for safety and for jobs, and it has started to build some. Others say it's wiser to design chips here and pay others to make them. People are still arguing about it.

## Questions to ask kids
- Think of a machine at home that remembers something. What does it sense, do you think, and what does it do then?
- If your school bag had one sensor, what should it notice? And what should the bag do?
- Who decides when a machine is too old to be mended?
- What should a lift do for somebody who needs more time to get in, when somebody else is in a hurry?

## Jokes
- Why did the traffic light turn red? *You would too, if you had to change in the middle of the street.*
- Why did the washing machine never finish its wash? *Its list said 'wash, rinse, repeat', and nobody had written 'stop'.*
- What kind of music does a microcontroller like best? *Anything with a good loop.*
- Why did the sensor go to school? *To get a little more sense.*
- Why did the robot toy stand outside the door all night? *Its list said 'knock until someone answers', and nobody had written what to do if no one did.*
- Why did the cycle computer feel dizzy? *It had counted too many turns.*
- What did the button say to the lift? *Stop letting people push me around!*
- Why can't you tell a sensor a secret? *It passes everything on to the chip.*

## Connected maths
- A cycle wheel is 1.6 metres around. The chip counts 5 pulses in 2 seconds, and each pulse is one turn. How fast is the cycle, in metres per second and in kilometres an hour? **4 metres per second, which is 14.4 kilometres an hour.**. 5 turns of 1.6 metres are 8 metres. That took 2 seconds, so it's 4 metres in one second. An hour has 3,600 seconds, and 4 times 3,600 is 14,400 metres, which is 14.4 kilometres. (queues `math.time.speed.L5`)
- The chip on an Arduino Uno does about 16 million small steps in a second. If you did one step every second without a break, how many days would you need for that? **About 185 days.**. A day has 24 times 60 times 60 seconds, which is 86,400. And 16,000,000 divided by 86,400 is a little more than 185. (queues `math.division.decimal-answers.L5`)
- A phone photo needs about 30 lakh (3,000,000) bytes. The number memory of an Arduino Uno's chip has about 2,000 bytes. How many of these chips would you need to hold one photo? **1,500 chips.**. 3,000,000 divided by 2,000 is 1,500. (queues `math.fractions.ratio-and-proportion.L5`)
- A lift is on floor 1, and people press 2, then 0, then 3. How many floors does it travel if it goes in that order? And how many if it goes up to 3 first and then down to 0? **6 floors in the order pressed, and 5 the other way.**. In the order pressed it goes 1 floor to 2, then 2 floors down to 0, then 3 floors up to 3, and that's 6. Going up first, it's 1 floor to 2, 1 more to 3, and then 3 down to 0, and that's 5. (queues `math.logic.algorithms.L5`)

## Song
Sense, Decide, Do (sci.electricity.L5): Topic-level song

## Links

## Things to buy
- [A pack of plain index cards or about 20 sheets of plain paper](https://www.amazon.in/s?k=index+cards+blank) (tool): For the lists, flowcharts and strips in the experiment, activities and challenge. A pack costs about Rs 30 to 60. Used in e1, a1, a3, p1, ch1. Use the back of old notebook pages, or A4 sheets cut into quarters. Any stationery shop sells them.
- [Coloured pencils, or three sheets of red, yellow and green paper](https://www.amazon.in/s?k=colour+pencils+box) (tool): To colour the crossing light squares and the flowcharts. A pencil box costs about Rs 50 to 150. Used in e1, a1, p1. Use any pens or crayons at home. Red, yellow and green can be drawn on plain paper.
- [About 2 metres of string and a ruler or a tape measure](https://www.amazon.in/s?k=measuring+tape+small) (tool): To measure the distance around a tin or jar. A tape measure costs about Rs 30 to 80. Used in a2. Use a piece of thread or a strip of paper, and a ruler from the school bag.
- [Printing of the 24 game cards on about 3 pages](https://www.amazon.in/s?k=printing+paper+a4) (print): So the game has real cards to cut out. A print shop charges about Rs 5 to 10 a page. Used in g1. Write each card by hand on an index card, with the front on one side and the back on the other.
- [A picture book about coding and thinking like a computer, such as Hello Ruby by Linda Liukas](https://www.amazon.in/s?k=hello+ruby+linda+liukas) (book): A parent can read it aloud to bring the ideas of lists and loops into a story. The price differs by edition, often around Rs 500 to 1,000. Used in p1. Borrow it from a library, or skip it. Nothing in this lesson needs a book.

## Warm-up
- Which three parts does a microcontroller have on one chip? → A processor, memory and pins.
- What do we call a part that tells a chip about heat, light or a push? → A sensor.
- Which two instructions let a chip react to what happens? → A loop and an 'if'.
- What do we call a mistake in a program? → A bug.
- A wheel is 2 metres around and turns 4 times in 2 seconds. How fast does it go? → 4 metres in every second. 4 turns are 8 metres, and that took 2 seconds.
- Name one machine in a home that probably has a chip inside. → A fully automatic washing machine, a TV remote, a talking toy, or a rice cooker with a display.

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
