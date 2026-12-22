/* Instagram posts, made from our own lessons. Each slide: t = title, p = text, pic = a lesson's picture ("unit:key"),
   at = which part of the picture to keep, look = night | red | plain paper, kind = a special slide drawn in build.js. */
const S = "sci.";
module.exports = [
  {
    id: "01-blind-spot",
    name: "Make a dot vanish",
    from: S + "how-we-know.models-and-diagrams.L3",
    slides: [
      {
        kind: "dot",
        t: "This dot will vanish.",
        p: "No trick. Your own eye will do it. Swipe, and turn your phone sideways.",
      },
      {
        kind: "spot",
        p: "<b>1.</b> Close your left eye. <b>2.</b> Stare at the cross. Do not look at the dot. <b>3.</b> Start at arm’s length. Bring the phone closer, very slowly. It goes at about 25 cm.",
      },
      {
        look: "red",
        t: "Did it go?",
        p: "You just found your blind spot. All the wires of your eye leave through one small patch at the back. That patch has nothing to catch light with.<br><br>Still there? Check that your left eye is the closed one, and go slower.",
      },
      {
        kind: "spot",
        line: 1,
        p: "Turn the phone sideways and do the same again. When the dot vanishes, what do you see in its place?",
      },
      {
        t: "Most people see a line with no gap.",
        p: "There is no light from that spot. Your brain fills it in with its best guess, and never tells you.",
      },
      { look: "night", end: 1, t: "So how much of what you see right now is a guess?", p: "Ask your child tonight." },
    ],
    caption: `This dot will vanish while you are looking at the screen. 👁️

Turn your phone sideways. (If the screen turns too, lock its rotation.) Close your left eye and stare at the cross with your right eye. Start at arm's length and bring the phone closer, very slowly. At about 25 cm, a little less than a school ruler, the dot goes.

Still there? Your eye probably jumped to the dot. Keep it on the cross.

Everyone has a blind spot in each eye. We almost never notice, because the brain fills the gap with a guess.

Try it with your child, then ask: how much of what we see is a guess?

Did the dot vanish for you? Tell us how close the phone was.

#homeschoolingindia #scienceforkids #curiouskids #learningathome #deepkids`,
  },
  {
    id: "02-rocket-on-a-bicycle",
    name: "A rocket on a bicycle",
    from: S + "sky.exploring-space.L3",
    slides: [
      { pic: S + "sky.exploring-space.L3:story.2", t: "India’s space story began on a bicycle." },
      {
        t: "The place was Thumba, a fishing village in Kerala.",
        p: "The Earth’s magnetic equator passes right over Thumba. That made this beach a special spot for studying the air high above us.",
      },
      {
        look: "red",
        t: "The first office was a church.",
        p: "The bishop and the people of the village agreed to give their land. Scientists worked inside the church. Rocket parts came down the sandy road on bicycles.",
      },
      {
        pic: S + "sky.exploring-space.L3:story.3",
        t: "21 November 1963, just after sunset.",
        p: "The first rocket went up. It left a glowing cloud high in the sky, so scientists could watch how the winds blow up there.",
      },
      {
        look: "night",
        end: 1,
        t: "What could you begin with only what you have today?",
        p: "The church is a space museum now. You can visit it.",
      },
    ],
    caption: `A church for an office. A bicycle to carry rocket parts. A beach to launch from. 🚀

On 21 November 1963, the first rocket launched from India went up from Thumba, near Thiruvananthapuram. A whole village gave up land and a church to make it happen, and they are rarely named in the story.

In our lesson, a grandmother who was ten years old that night tells it to her grandchildren. (She is made up. The history is real.)

Has your family visited the space museum at Thumba?

#indianspace #thumba #kerala #homeschoolingindia #deepkids`,
  },
  {
    id: "03-reel-black-hole",
    name: "Reel: the Sun becomes a black hole",
    from: S + "gravity",
    reel: "black-hole-swap",
    caption: `If the Sun turned into a black hole tonight, would it swallow the Earth? Guess before you watch. 🕳️

It would not. The Sun's matter would all still be there, so the pull on the Earth would be the same. We would go round just as before, in the dark, and very cold.

(The real Sun is too light ever to become a black hole.)

This is one of the 3D scenes in DeepKids. Children squeeze the Sun themselves and find out.

What did your child guess?

#blackhole #spaceforkids #scienceforkids #homeschoolingindia #deepkids`,
  },
  {
    id: "04-sugar-rush",
    name: "Sugar does not make children wild",
    from: S + "food.junk-food.L5",
    slides: [
      { pic: S + "food.junk-food.L5:expl.2", at: [0.3, 0.27, 1, 1], t: "Sugar makes children wild. True or false?" },
      {
        look: "red",
        t: "False.",
        p: "In 1995, scientists gathered 23 careful tests. In each one, nobody was told which children had sugar. It made no difference to how the children behaved.",
      },
      {
        t: "Another test was about the mothers.",
        p: "Mothers were told their sons had just had a sugary drink. The drink had no sugar in it. The mothers still said their sons were more restless.",
      },
      {
        t: "So why are parties so wild?",
        p: "Friends, noise, games and a late night. We see the cake, we see the running, and we join the two.<br><br>Sugar is still hard on teeth. That part is true.",
      },
      {
        look: "night",
        end: 1,
        t: "What else do we see only because we expect to see it?",
        p: "A good question for the dinner table.",
      },
    ],
    caption: `Most of us have said it at a birthday party: "It's all the sugar." 🎂

Careful tests say no. When nobody knew which children had sugar, no one could tell the difference.

The part about the mothers is the one that stays with us. We often see what we already expect to see. Children can learn to check for that, and so can we.

(Too much sugar is still bad for teeth, and there are other good reasons to go easy.)

Did you believe this one? Be honest.

Sources: Wolraich and others, 1995 (review of 23 trials). Hoover and Milich, 1994.

#parentingindia #sugarrush #criticalthinking #homeschoolingindia #deepkids`,
  },
  {
    id: "05-moons-under-a-tree",
    name: "Crescents under a tree",
    from: S + "sky.moon-phases.L5",
    slides: [
      { pic: S + "sky.moon-phases.L5:expl.13", t: "Why is the ground covered in tiny moons?" },
      {
        look: "red",
        t: "They are not moons. They are pictures of the Sun.",
        p: "Each small gap between the leaves throws its own picture of the Sun on the ground. During an eclipse, the Moon covers part of the Sun. So every picture has a bite taken out.",
      },
      {
        t: "It happens on ordinary days too.",
        p: "Look under a leafy tree at noon. Many of the light patches are round, even though the gaps between leaves are not. You are standing on hundreds of pictures of the Sun.",
      },
      {
        t: "Try it at home.",
        p: "Make a small hole in a card with a pin. Let sunlight fall through it on to white paper, and move the card further away.<br><br><b>Look only at the paper. Never look at the Sun.</b>",
      },
      {
        look: "night",
        end: 1,
        t: "The gap has a jagged shape. Why is the light round?",
        p: "Let your child guess first.",
      },
    ],
    caption: `Next time you stand under a tree, look down. ☀️

Those round patches of light are pictures of the Sun. During a partial eclipse, every one of them turns into a crescent.

Try the card and the pin this week. Never look straight at the Sun, during an eclipse or on any other day.

Post a photo of the light under your nearest tree and tag us.

(The first picture is a painting made with AI for our lesson.)

#eclipse #natureforkids #scienceathome #homeschoolingindia #deepkids`,
  },
  {
    id: "06-falcons-of-nagaland",
    name: "The falcons of Nagaland",
    from: S + "animal-behaviour.migration.L4",
    slides: [
      { pic: S + "animal-behaviour.migration.L4:story.0", t: "Every October, falcons fill the sky over Nagaland." },
      {
        t: "They have stopped to fill their tanks.",
        p: "Amur falcons eat flying termites until much of their body is fat. Fat is fuel. They need it to cross the sea to Africa.",
      },
      {
        look: "red",
        t: "People used to trap them in nets.",
        p: "Many falcons were killed around the Doyang reservoir. Then local people and conservationists, Bano Haralu among them, asked the villages to stop. The villages did.",
      },
      {
        pic: S + "animal-behaviour.migration.L4:story.3",
        t: "In 2013, three falcons were given tiny trackers.",
        p: "They flew from Nagaland all the way to Somalia.",
      },
      {
        look: "night",
        end: 1,
        t: "She eats in one country and flies over another. Where does she belong?",
        p: "There is no single right answer.",
      },
    ],
    caption: `They arrive thin and leave fat. That is the whole plan. 🪶

Amur falcons rest in Nagaland each October and November on their way to Africa. Not long ago, many were trapped here. Then the villages around Doyang changed their minds, and now people travel to see the birds instead.

It is one of our favourite true stories, because the people who changed it were the people who lived there.

Ask your child: does a travelling bird belong to a country?

(The pictures are paintings made with AI for our lesson.)

#amurfalcon #nagaland #birdsofindia #homeschoolingindia #deepkids`,
  },
  {
    id: "07-turmeric-hand-test",
    name: "The turmeric hand test",
    from: S + "environment.swachh-bharat.L3",
    slides: [
      { pic: S + "environment.swachh-bharat.L3:setup.e2.0", t: "“I washed my hands!” Here is how to check." },
      {
        t: "Rub on some turmeric.",
        p: "Mix a quarter teaspoon of turmeric with 3 or 4 drops of oil. Rub half on each palm, into the lines and under the nails.<br><br>Wear old clothes. Turmeric stains.",
      },
      {
        pic: S + "environment.swachh-bharat.L3:setup.e2.1",
        t: "One hand gets only water. The other gets soap.",
        p: "Wash each hand for 20 seconds. First, ask your child to guess what will happen, and why.",
      },
      {
        pic: S + "environment.swachh-bharat.L3:setup.e2.2",
        t: "Wipe each hand on its own white tissue.",
        p: "Which tissue is more yellow? Then swap hands and do it again. One try can be a fluke.",
      },
      {
        look: "night",
        end: 1,
        t: "Water slides off oil. So what is the soap doing?",
        p: "Save this for a rainy afternoon.",
      },
    ],
    caption: `Fifteen minutes, one kitchen, no nagging about hand washing. 🧼

You need: turmeric, a few drops of oil, soap, two white tissues and a clock. Keep turmeric away from eyes, and wear old clothes.

Ask for a guess and a reason before you start. That is the most important step.

Why soap works: one end of a soap molecule holds on to oil, and the other end holds on to water. So the oil gets carried away.

Save this one, and send us a photo of your two tissues.

#kitchenscience #scienceexperiments #handwashing #homeschoolingindia #deepkids`,
  },
  {
    id: "08-five-questions",
    name: "Five questions with no answer key",
    from: "five lessons",
    slides: [
      { look: "red", t: "Five questions with no answer at the back of the book.", p: "Ask one at dinner tonight." },
      {
        pic: S + "order-chaos.cause-and-effect.L2:roots.0",
        t: "You touched only the first domino. Did you knock down the last one?",
      },
      { pic: S + "animals.animal-minds.L3:roots.0", t: "Can a crow feel sad? How could we find out?" },
      { pic: S + "weather.clouds-and-rain.L2:expl.0", t: "Is a cloud one thing, or millions of things?" },
      {
        pic: S + "seeds-and-life-cycles.pollination.L5:roots.0",
        t: "Is a pea pod one fruit, or five young plants in one case?",
      },
      { pic: S + "community.sending-messages.L1:story.0", t: "Is a message that nobody receives still a message?" },
      {
        look: "night",
        end: 1,
        t: "Which one would your child argue about the longest?",
        p: "Tell us in the comments.",
      },
    ],
    caption: `No marks. No right answer. Just a good argument over dinner. 🍛

Each of these comes from one of our lessons, and children as young as six take them on.

A small tip: after your child answers, do not say "correct". Say "What makes you think so?" and wait.

Which question did you pick, and what did your child say? We would love to read the answers.

#bigquestions #philosophyforkids #parentingindia #homeschoolingindia #deepkids`,
  },
  {
    id: "09-gravity-in-space",
    name: "There is gravity in space",
    from: S + "sky.exploring-space.L3",
    slides: [
      { look: "night", pic: S + "sky.exploring-space.L3:term.6", t: "“There is no gravity in space.” Is that true?" },
      {
        look: "red",
        t: "No. There is plenty.",
        p: "At the height of the space station, the Earth still pulls about nine tenths as hard as it does on you right now.",
      },
      {
        look: "night",
        pic: S + "sky.exploring-space.L3:term.11",
        at: [0, 0, 1, 0.8],
        credit: "Skylab, a space station of the 1970s. NASA",
        t: "So why do astronauts float?",
        p: "They are falling. The station is falling too, right beside them. So nothing presses on their feet.",
      },
      {
        t: "Then why don’t they crash?",
        p: "The station also moves sideways, very fast. As it falls, the round Earth curves away beneath it. So it keeps falling, and keeps missing.",
      },
      {
        look: "night",
        end: 1,
        t: "The Moon has been falling round us too. How long could a fall last?",
        p: "Try explaining it to someone at home.",
      },
    ],
    caption: `Many of us learnt this one the wrong way round. 🛰️

Astronauts do not float because gravity is missing. They float because they and their station are falling round the Earth together.

You can feel a tiny bit of it at home. In the moment when you are in the air during a jump, nothing presses on your feet.

Did you know this already, or did a child just teach you?

Pictures: NASA.

#gravity #spaceforkids #commonmistakes #homeschoolingindia #deepkids`,
  },
  {
    id: "10-plants-behave",
    name: "Plants sense and decide",
    from: S + "plants.plant-senses.L4",
    slides: [
      { pic: S + "plants.plant-senses.L4:story.3", t: "Touch her, and she folds in about a second." },
      {
        t: "The <nobr>touch-me-not</nobr> sends an electric signal.",
        p: "Water rushes out of the cells in a tiny joint, and the leaf drops. The signal travels along the stalk to the next leaves.",
      },
      {
        kind: "count",
        t: "The Venus flytrap waits for a second touch.",
        p: "One touch could be a raindrop. A second one within about half a minute is probably a fly. Then the trap shuts.",
      },
      {
        pic: S + "plants.plant-senses.L4:expl.15",
        t: "Jagadish Chandra Bose measured it, over 100 years ago.",
        p: "He built his own instruments in Kolkata. Many experts turned his results away. Today we know plants do carry electric signals.",
      },
      {
        look: "night",
        end: 1,
        t: "The flytrap acts on the second touch, not the first. Is that counting, or remembering?",
        p: "Scientists still argue about this.",
      },
    ],
    caption: `For two thousand years, many books said that plants only grow. 🌿

They also sense light, touch, gravity, water, salt, injury and more. And they act on what they sense.

Jagadish Chandra Bose showed plants answering with electric signals from about 1900. Some of his claims are still debated. His main finding is now accepted.

Is there a touch-me-not growing near you? Touch one leaf gently and count how far the folding travels.

(The pictures are paintings made with AI for our lesson.)

#touchmenot #jcbose #plantsofindia #homeschoolingindia #deepkids`,
  },
  {
    id: "11-reel-sunflower",
    name: "Reel: how a sunflower packs seeds",
    from: S + "patterns-symmetry",
    reel: "sunflower-packing",
    caption: `Turn a little, add a seed. Turn again, add a seed. 🌻

If the turn is 90 degrees, the seeds make four lines and most of the space is wasted. At about 137.5 degrees, there are no gaps at all. That is close to the turn sunflowers use.

Nobody hands the sunflower a protractor. Each new seed grows where there is the most room.

Find a sunflower, a pine cone or a pineapple and count the spirals. You will often get 8, 13, 21 or 34.

#fibonacci #mathsinnature #sunflower #homeschoolingindia #deepkids`,
  },
  {
    id: "12-inside-one-lesson",
    name: "What is inside one lesson",
    from: S + "plants.plant-senses.L4",
    slides: [
      {
        pic: S + "plants.plant-senses.L4:roots.0",
        t: "What is inside one DeepKids lesson?",
        p: "Let’s open the one about how plants sense the world.",
      },
      { kind: "facts" },
      {
        pic: S + "plants.plant-senses.L4:story.0",
        t: "It has a story to read aloud.",
        p: "And then questions about it that have no single answer.",
      },
      {
        look: "red",
        t: "It says what people got wrong.",
        p: "It also says what scientists still argue about, and what nobody knows yet.",
      },
      {
        look: "night",
        end: 1,
        t: "Made for children aged 6 to 10, and the grown-ups learning beside them.",
        p: "Try the first week free at app.deepkids.in",
      },
    ],
    caption: `One lesson. A story, things to try, games, and questions that keep going after you close the app. 🌱

We do not say "you will learn that when you are older". If a child can ask it, we can talk about it in words they know.

DeepKids is a homeschool app for families in India with children aged 6 to 10. The first week is free: app.deepkids.in (link in bio).

What is your child curious about this week? Tell us, and we will show you a lesson on it.

#homeschoolingindia #homeschoolindia #unschooling #learningathome #deepkids`,
  },
];
