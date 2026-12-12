# Forecasting the weather: satellites, balloons, computer models and why forecasts go wrong
`sci.weather.forecasting.L5`

**Summary.** A weather office says it will rain on Thursday, and Thursday is dry. Who made the mistake? In this lesson you follow a forecast from its readings to a computer that works out the sky box by box. Then you see why even a perfect machine would be wrong after about two weeks. You also see how forecasters turn that into a measure of how sure they are.

**Intro.** *Roll a marble down a tray with a few round obstacles. Now roll it again from a place only a finger-width away. Does it end up in the same spot?* Probably not, and nothing was added to the second roll. Each obstacle makes a tiny difference a little bigger. The air works in a similar way. Tomorrow's weather is worked out from today's readings, and a tiny gap in those readings can grow into a big gap in the forecast. Today you will find out where the readings come from and how a computer turns them into a forecast. You will also see why forecasters now say 'how sure' as well as 'what'.

## Learning outcomes
0. You will find out which four numbers describe the air at any place, and why forecasters take them at one moment.
1. You will be able to name the main ways the air is measured: stations, weather balloons, satellites and radar.
2. You will be able to explain how a weather model, a computer program, cuts the sky into boxes and works out the next days.
3. You will be able to say why even a perfect model goes wrong after about two weeks. Tiny differences at the start grow, and this is called chaos.
4. You will find out what an ensemble is. It is a set of many forecasts started a little differently, and it shows how sure to be.
5. You will be able to say how a chance forecast, such as 70 out of 100, is judged. We count over many days, not one day.
6. You will find out why the weather of a whole season can be forecast better than the weather of one day.

## Terms
- **Forecast**: A statement of what the weather will probably be, worked out from readings taken now. *e.g.* A phone app says rain is likely at four in the afternoon.
- **Snapshot**: A set of readings taken at many places at the same moment. *e.g.* India's weather office reads its stations at fixed hours, so Chennai and Delhi describe the same moment.
- **Weather station**: A place with instruments that read the air near the ground. *e.g.* An automatic station on a farm sends a reading every few minutes.
- **Air pressure**: How hard the air above pushes on each patch of ground. *e.g.* A falling pressure reading often comes before rain.
- **Humidity**: How much water vapour is in the air. *e.g.* A sticky afternoon in Chennai has high humidity.
- **Buoy**: A floating instrument that reads the sea and the air just above it. *e.g.* Buoys in the Indian Ocean send their readings to a satellite.
- **Weather balloon**: A big balloon filled with a light gas, which lifts a box of instruments high into the sky. *e.g.* A balloon let go from a weather office rises for about 100 minutes.
- **Radiosonde**: The small box of instruments under a weather balloon, which sends its readings to the ground by radio. *e.g.* A radiosonde that lands in a field has a label asking the finder to ring the weather office.
- **Stratosphere**: The layer of air above about 11 kilometres over Europe and about 16 over India, where the air stops getting colder as you climb. *e.g.* Weather balloons burst high in the stratosphere.
- **Satellite**: A spacecraft that goes round the Earth. *e.g.* INSAT satellites send cloud pictures of the Indian Ocean.
- **Orbit**: The path of one thing going round another. *e.g.* The Moon's orbit round the Earth takes about a month.
- **Geostationary satellite**: A satellite high above the Equator that goes round as fast as the Earth turns, so it stays over one place. *e.g.* It sends a new cloud picture of the same large part of the world every 15 to 30 minutes.
- **Polar orbit**: A path over both poles. The Earth turns beneath the satellite, so it sees every place in a day. *e.g.* A polar satellite flies much lower than a geostationary one and sees more detail.
- **Radio wave**: An invisible wave that carries signals through air and space. *e.g.* Radio waves bring a radiosonde's readings down to the ground, and a song to an FM radio.
- **Radar**: A machine that sends out radio waves and listens for the echo from raindrops. *e.g.* A radar on the coast shows where a cyclone's rain is and how heavy it is.
- **Doppler radar**: A radar that also notices a small change in the echo, which shows if raindrops move towards it or away. *e.g.* A Doppler radar can show how fast the wind blows inside a storm.
- **Weather model**: A computer program that works out how the air will change, using the laws of motion and heat. *e.g.* India runs its own models at weather centres in Pune and Noida.
- **Grid**: A pattern of equal boxes laid over a map or the sky. *e.g.* A weather model's grid has boxes about 10 kilometres wide.
- **Data assimilation**: The job that blends new readings with the model's own last forecast, to make the best starting picture. *e.g.* A faulty station's reading is trusted less when it is blended in.
- **Chaos**: When exact rules give results that a very small difference at the start can change a great deal. *e.g.* Two marbles started a finger-width apart can end far apart after three forks.
- **Butterfly effect**: The idea that a tiny change can grow into a big one later. *e.g.* A pencil balanced on its point falls whichever way the smallest push says.
- **Ensemble**: A set of forecasts made by one model, each from a slightly different start. *e.g.* Fifty runs are made, and 35 of them show rain on Thursday.
- **Probability**: A number that says how likely something is. *e.g.* A chance of 70 out of 100 means rain is likely, and not certain.
- **Reliable forecast**: A forecast whose chances come true about as often as it says, over many days. *e.g.* On days given 30 out of 100, it should rain on about 3 days in every 10.
- **Cyclone**: A huge spinning storm over warm sea, with strong wind and heavy rain. *e.g.* The coasts of Odisha and Tamil Nadu get cyclone warnings days ahead.
- **Seasonal forecast**: A forecast of whether a coming season will be wetter, drier, hotter or cooler than usual. *e.g.* India's weather office gives a first monsoon forecast in April.
- **Quantum physics**: The science of the very smallest things, where the rules give chances and not exact answers. *e.g.* Light and atoms are described by quantum physics.
- **Tropics**: The warm belt of the Earth on both sides of the Equator. *e.g.* Storms in the tropics grow from small patches of heat and moisture.

## Explanations
### Four numbers describe the air at any place · *defined*
**Definition:** The four numbers of weather are temperature, wind, humidity and air pressure.

Temperature is how hot or cold the air is. Wind is how fast the air moves, and in which direction. Humidity is how much water vapour is in the air. Water vapour is water as an invisible gas. Air pressure is how hard the air above you pushes down on the ground. Air is light, but a very tall column of it has weight. These four numbers together tell a forecaster what the air at one place is doing. Change in them, such as falling pressure or rising humidity, is often the first sign of rain.
- e.g. On a sticky afternoon in Chennai the humidity is high, and the air feels wet on your skin.
- e.g. A phone app usually shows temperature and wind, and sometimes humidity.
- e.g. When a storm is coming, the air pressure often falls for a day or two before the rain.
### A forecast starts with a snapshot of the air at one moment · *defined*
**Definition:** A weather snapshot is a set of readings of temperature, pressure, humidity and wind, taken at many places at the same moment.

Now you know the four numbers for one place. But one set of four numbers at your home is not enough. The air that will rain on you tomorrow is somewhere else today. So forecasters collect the four numbers from thousands of places, all at the same moment. The world agrees on fixed times for this, such as midnight and noon by the clock of Greenwich. Greenwich is a place in London that the world uses as its zero line for time. A map made from readings taken at one moment is like one photograph of the whole sky.
- e.g. India's weather office takes readings at fixed times each day, so a reading from Chennai and one from Delhi describe the same moment.
- e.g. Photographs of a cricket match taken a minute apart would show different fielders. Readings taken at different times would give a wrong picture of the air in the same way.
### Stations, ships and buoys measure the air and sea near the ground, and there are big gaps · *defined*
**Definition:** A weather station is a place with instruments that read the air near the ground. Ships and floating buoys do the same at sea.

Weather stations stand in towns, airports, farms and on hilltops. Automatic ones send a reading every few minutes without anyone there. Ships and buoys report from the sea. But the Earth is large. Seven-tenths of its surface is ocean, and ships follow a few busy routes. Mountains, deserts, forests and the poles have few stations. In these gaps, nobody has a reading. The air in a gap is a blank on the map, and the computer must guess it from the readings around. A gap of a few hundred kilometres over the Bay of Bengal can hide the start of a storm.
- e.g. India has a network of automatic weather stations. A cyclone forming far out in the Bay of Bengal may be far from all of them.
- e.g. Ocean buoys anchored in the Indian Ocean are looked after by Indian institutes such as the National Institute of Ocean Technology in Chennai.
- e.g. Ships passing through send readings even when they are not weather ships.
### Weather balloons measure the air high above the ground · *defined*
**Definition:** A radiosonde is a small box of instruments that a weather balloon lifts up through the sky. It measures temperature, humidity and pressure on the way and sends them to the ground by radio.

Weather happens high in the air, not only at your feet. A weather balloon is filled with a light gas and carries the box up at about 5 metres each second. As the balloon rises, the air gets thinner, and the balloon swells until it bursts, often at about 30 kilometres up. A small parachute brings the box down. The box also notes where it is, so the forecasters can tell how fast the wind carried it. Balloons go up from hundreds of places in the world, usually twice a day. Each one gives a straight line of readings from the ground to the edge of space.
- e.g. At 5 metres each second, a balloon takes about 100 minutes to climb 30 kilometres.
- e.g. Boxes that land in fields are sometimes found by farmers. The box is small, light and cheap to replace.
- e.g. Before balloons, people sent up kites carrying instruments. In 1902 CE, Léon Teisserenc de Bort in France and Richard Assmann in Germany used balloons with instruments. They found that over Europe the air stops getting colder above about 11 kilometres. Near the Equator, over India, that height is higher, at about 16 kilometres.
### Satellites look at the whole sky at once, from two kinds of orbit · *defined*
**Definition:** A weather satellite is a spacecraft that photographs clouds and measures heat from space. A geostationary satellite stays above one spot of the Equator. A polar satellite goes over the poles.

A geostationary satellite sits about 36,000 kilometres above the Equator. At that height it goes round exactly as fast as the Earth turns, so it stays over one place. It sees one side of the world all the time, and sends a new picture every 15 to 30 minutes. A polar satellite flies much lower, at about 800 kilometres, and goes over both poles. The Earth turns beneath it, so in a day it sees every place. It sees more closely, but each place only a few times a day. By day satellites see clouds with sunlight. By day and night they also sense heat. A very cold cloud top means a very tall cloud, and tall clouds bring heavy rain.
- e.g. India's INSAT satellites watch the Indian Ocean. In 2002 CE India launched its first satellite built only for weather. It was renamed Kalpana-1 in 2003 CE, after the astronaut Kalpana Chawla.
- e.g. The first weather satellite, TIROS-1 of the United States, sent its first cloud pictures in April 1960 CE.
- e.g. Satellites can follow cloud shapes from one picture to the next and work out the wind.
### Radar sees rain inside a storm, and where it is moving · *defined*
**Definition:** Weather radar sends out radio waves. Raindrops send a small part back, and the radar uses it to find where rain is and how it moves.

A satellite sees the top of a cloud. A radar sees the rain inside and below it. The radar turns slowly, sends a short burst of radio waves, and listens. The longer the echo takes to return, the farther the rain. The stronger the echo, the heavier the rain. Doppler radars also notice a small change in the returning wave. It is like an ambulance siren, which sounds higher as it comes towards you and lower as it goes away. In the same way, the change shows whether raindrops move towards the radar or away. So the radar can show how fast the air is moving inside a storm. A radar reaches only a few hundred kilometres, so many radars are placed in a ring.
- e.g. India has a chain of Doppler radars along its coasts and in its cities. They watch cyclones come ashore.
- e.g. A thunderstorm over a city can build in under an hour. Radar can show its heavy core before it arrives.
- e.g. A radar cannot see rain beyond hills in the way, so the hills hide some places.
### A weather model cuts the air into boxes and works out each box a few minutes ahead, again and again · *defined*
**Definition:** A weather model is a computer program. It divides the air into a grid of boxes. Then it uses the laws of motion and heat to work out how each box changes over a few minutes.

Imagine the whole sky as a huge stack of boxes. A model's boxes are about 10 kilometres wide, and there are about a hundred layers on top of each other. That makes hundreds of millions of boxes. Each box starts with the readings of the snapshot. The program then asks, for each box: how does the wind push the air in? How does the Sun heat the air? How much water turns into cloud? Then it moves the whole sky ahead by a few minutes. It does this again and again, thousands of times, until it reaches tomorrow and the days after. This takes some of the fastest computers in the world.
- e.g. India runs its own models at the Indian Institute of Tropical Meteorology in Pune. It also runs them at the National Centre for Medium Range Weather Forecasting in Noida.
- e.g. A forecast for 10 days ahead means thousands of short jumps ahead. A small mistake at the start is carried through all of them.
- e.g. The laws used are ones a school child meets. Air pushed by pressure moves, hot air rises, and water vapour turns to drops when it cools.
### A weather forecast was first worked out by hand, and it came out wrong · *defined*
**Definition:** Numerical weather prediction means working out the weather ahead by calculation from the laws of physics.

Could anyone work out tomorrow's weather by sums alone? About a hundred years ago, one scientist tried it by hand. In 1904 CE the Norwegian scientist Vilhelm Bjerknes said that forecasting was a problem of physics: know the air now, and calculate it forward. In 1922 CE the English scientist Lewis Fry Richardson published a try. He worked out, by hand, how the air over Europe would change in 6 hours. It took him weeks. His answer was far off. It said the pressure would rise sharply, and in fact it hardly changed. The mistake did not come from his method. It came from the readings he began with, which did not fit together. His idea was right, and the first working computer forecast came in 1950 CE.
- e.g. Richardson also pictured a hall with 64,000 people, each working out one box, so the sums could keep up with the weather.
- e.g. Richardson had worked as a driver with an ambulance unit in France in the First World War. He did much of the sums in rest periods, and some of his papers were lost for a time.
- e.g. The first computer forecast in 1950 CE used a machine called ENIAC. Klara Dan von Neumann was one of the people who set up its instructions.
- e.g. A modern supercomputer does Richardson's whole forecast in less than a second.
### A model needs its starting numbers made to fit together before it can run · *defined*
**Definition:** Data assimilation is the job that blends new readings with the model's own last forecast, to give the best starting picture of the air.

Readings come from different places, at slightly different times, from different instruments. Some are a little wrong. Gaps are guessed. If all this is put straight into a model, the boxes do not fit each other. Wind blowing into a box with no way out makes nonsense. That was Richardson's trouble. So forecasters do one more job before each forecast. They take the model's own forecast for this time, which has no gaps. They nudge it towards the new readings, and weigh each reading by how much they trust it. The result is the best picture of the air now, and it is a blend, never a pure measurement. A very large part of a forecaster's work is in this step.
- e.g. A large weather centre receives hundreds of millions of readings a day and uses tens of millions of them, most from satellites. Each is weighed by how far to trust it.
- e.g. A reading from a station that has been faulty for a week is trusted less.
- e.g. The step is a little like fitting a map together from many people's different descriptions of one street.
### Tiny differences at the start grow into big differences later · *defined*
**Definition:** Chaos in weather means that two starts which differ by a very small amount can lead to forecasts that, after some days, look nothing alike.

Why can even a perfect model not see far ahead? Because tiny differences at the start grow. In 1961 CE the American scientist Edward Lorenz ran a simple weather model on his computer. To save time he restarted a run from the middle. He typed in a number rounded from 0.506127 to 0.506. The difference was less than one part in a thousand. For a short while the two runs matched. Then they drifted apart, and after a few months of model time they looked like two different weathers. In 1963 CE he wrote up the idea with a very small model of three equations. His helper, the programmer Ellen Fetter, ran many of the sums.
- e.g. Imagine a mistake that doubles every day. A 1 degree mistake becomes 2, 4, 8 and 16 degrees in four days. This is only an example, because in real air the growth is different in different places.
- e.g. In 1972 CE Lorenz gave a talk at a meeting of American scientists. The title of the talk, which a colleague suggested, asked: does the flap of a butterfly's wings in Brazil set off a tornado in Texas? It made the 'butterfly effect' a famous phrase.
- e.g. The model has no chance in it at all. The same start always gives the same forecast.
- e.g. A pencil balanced on its point falls to the left or right, and the smallest push decides which.
- **Edward Lorenz, from 1961 and 1963 CE:** The weather follows exact rules, yet no one can use the rules to see far ahead, because no start can be known perfectly.
- **Pierre-Simon Laplace, in 1814 CE:** He wrote that a mind which knew every position and force would see the whole future. Chaos shows that nobody could ever know a start well enough to use this.
### Chaos is not chance, and it limits some things sooner than others · *defined*
**Definition:** A system is chaotic when its rules are exact but small differences at the start grow quickly. This is different from a system with real chance in it.

It is easy to hear 'chaos' and think 'anything can happen'. That is wrong. A chaotic system follows its rules exactly. The problem is that a tiny error grows, and nobody can measure the start perfectly. Different parts of the weather grow errors at different speeds. A single thunderstorm lasts an hour or two, and its place cannot be forecast more than a few hours ahead. A cyclone lasts days, and its path can be forecast for about a week. The wide pattern of a whole season changes slowly, so it can be forecast as an average for months. So 'how far ahead can we see?' has no single answer. It depends on the size of the thing.
- e.g. A forecaster can say a cyclone will cross Odisha in 3 days. Nobody can say which street in Bhubaneswar will get a shower in 3 days.
- e.g. Tomorrow's high temperature is easier to forecast than whether a given hour has rain.
- e.g. For the exact detail of daily weather, scientists think the limit is about two weeks, even with perfect instruments.
### Forecasters run the model many times with tiny changes, to see how sure to be · *defined*
**Definition:** An ensemble is a set of forecasts, all made by one model, each from a slightly different start. If the forecasts agree, forecasters are surer. If they spread out, they are less sure.

Since no start is exact, forecasters make not one forecast but about 50. Each run begins from the best picture, with tiny changes of the size of the measuring errors. Then they look at the bunch. When all 50 runs send a cyclone to the same coast, the forecast is trusted. When the runs fan out, some to Odisha and some to Bangladesh, forecasters say so, and the warning area is wide. A forecast of rain with a chance of 70 out of 100 usually means that about 35 of 50 runs showed rain. So the answer 'it depends' has become a number. The spread is as useful as the forecast itself.
- e.g. Cyclone track maps show a 'cone'. It is wider far from today, because the runs spread out.
- e.g. Cyclone Fani in 2019 CE was forecast days before she crossed the Odisha coast, and over a million people were moved to shelters.
- e.g. Forecasters cannot remove chaos. The ensemble uses it, because the spread of the runs shows how sure to be.
### A model is wrong for three different reasons · *defined*
**Definition:** A forecast can be wrong because the start was wrong, because the model is too rough, or because errors grow. These are three separate causes.

Cause one: the start. Gaps and faulty readings mean the snapshot is never exact. Cause two: the model. Its boxes are 10 kilometres wide. A thunderstorm cloud is only a few kilometres wide, and a hill range such as the Western Ghats is a narrow ridge. The model cannot see them well, so it uses rough rules to guess. Cause three: chaos. Even a perfect model with a perfect start would be wrong in the end, because nobody can measure to every last decimal. Better satellites and balloons help cause one. Faster computers and smaller boxes help cause two. Nothing in sight removes cause three.
- e.g. A model with 10 kilometre boxes may show light rain over all of a city, when the real rain falls only on one side.
- e.g. When a forecast fails, people may blame the forecaster. Often the cause is one of these three, and not carelessness.
- e.g. India's forecasters find the tropics harder, since storms there grow from small patches of heat and moisture.
### A forecast is judged by many days, not by one · *defined*
**Definition:** A probability forecast is reliable when, among all the days that got the same chance, the event happened about that share of times.

Suppose a forecaster says 30 out of 100 for rain on a day, and it stays dry. Was the forecast wrong? No single day can tell. To judge, collect all the days she said 30 out of 100. If it rained on about 3 of every 10 of them, she was reliable. If it rained on 8 of 10, her numbers were too low, and if on none, too high. A forecaster who said 0 or 100 every time would be wrong sometimes and could never be fully right in a trustworthy way. The honest forecaster says how sure they are, and then is scored over a long run. This is how weather offices check their models, month after month.
- e.g. Ten days each with a 20 out of 100 chance should have about 2 rainy days. Zero or 5 rainy days would be a warning that the forecast is off.
- e.g. A coin flipped ten times does not give exactly 5 heads. Ten days do not settle a forecast either.
- e.g. A forecast of 'it will rain' for a whole season is nearly useless. A forecast of how likely rain is on each day is worth far more.
### The sea keeps its heat for months, so some things can be forecast months ahead · *defined*
**Definition:** A seasonal forecast says whether a coming season is likely to be wetter, drier, hotter or cooler than usual. It does not say what a single day will do.

The detail of the air is lost in about two weeks. The ocean keeps its heat for months. A large body of water holds its heat for months, and warm or cool patches change the weather above for a season. So forecasters cannot say whether it rains on 14 July. They can say whether the monsoon of that year is likely to be stronger or weaker. They watch the Pacific and Indian oceans, and their numbers are given as chances. These forecasts are less sure than tomorrow's, and they sometimes fail. India's weather office gives its first monsoon forecast in April. So the limit on the day-to-day weather and the better forecasts for a season come from the same fact, that different things change at different speeds.
- e.g. A forecast that the monsoon will be 'normal' tells a farmer less than a forecast for the next two weeks.
- e.g. Ocean heat is why forecasters watch El Niño, a warm patch of the Pacific that can change the monsoon.
- e.g. Farmers in Tamil Nadu use the agricultural weather services that send district forecasts by phone.
### Computer programs that learn from old weather are now forecasting too · *debated*
**Definition:** An AI weather model is a computer program that finds patterns in decades of past weather. It uses them to forecast, without working out the laws of physics step by step.

Since 2022 CE, several research teams have built programs trained on about 40 years of past weather maps. Training means showing the program the maps again and again, until it learns which patterns come before which weather. Examples include Pangu-Weather, FourCastNet and GraphCast. Once trained, they make a 10-day forecast in about a minute on one machine, where the physics models need a supercomputer for hours. In tests, some beat the old models on many measures. But these programs have no physics inside them. Some forecasters worry that they may fail in rare events such as a record cyclone, because the program has not seen anything like it. So weather offices test them carefully, and some now run them next to the old models.
- e.g. A physics model and an AI model may be used together, and when they agree the forecast is trusted more.
- e.g. An AI model learns from the physics models' own past results, so it depends on them.
- e.g. Nobody yet knows how an AI model handles a storm unlike any in its training.
- **Teams that built GraphCast, Pangu-Weather and similar programs:** The programs match or beat the best physics models on many tests, and they run far faster and cheaper.
- **Forecasters and physicists who urge care:** A program that has learned only from the past may fail in new situations, such as a warming climate with unseen extremes. It also cannot explain why it forecasts what it does.
- **Weather offices that run both kinds:** The best way may be a mix, using physics where laws are known and learning where the physics is rough.
### Is two weeks a wall that no instrument can break? · *debated*
**Definition:** Scientists agree that errors grow. They do not agree on exactly how far ahead the details of daily weather can ever be seen.

Lorenz estimated about two weeks as the limit of daily weather. Many forecasters accept this as a rough wall. Good models now give useful guidance for about 7 to 10 days, and every ten years this has gained about a day. Some researchers hope that clever methods will push the limit a little further. They point to slow, wide patterns in the tropics. The pulses that bring the active and break spells of the monsoon can be forecast for several weeks. Others say that smaller storms will always lose their predictability fast, whatever the instruments. Both say the same thing about the first week: there is still much room to improve.
- e.g. Today's forecasts reach about a week. The wall is at about two weeks, so there are still several days to win.
- e.g. A forecast of the weekly average rain for the next four weeks is already being issued in India.
- e.g. Better instruments cannot remove chaos, they can only push the start of the problem a little later.
- **Edward Lorenz and many later forecasters:** A fixed limit of about two weeks follows from how fast small errors grow in the air.
- **Researchers of slow tropical patterns, including those who study the monsoon's active and break spells:** Some large, slow patterns can be forecast several weeks ahead, so the limit depends on what is forecast.
- **Physicists who study chaos:** Even if the limit moves a little, every method that depends on a measured start will hit a wall.

## Mostly agreed
- Weather forecasts for 5 days ahead today are about as good as forecasts for 1 day ahead were in about 1980. *How we know:* The European Centre for Medium-Range Weather Forecasts and other offices keep scores of their forecasts every day for decades. The accuracy of the 5-day forecast has risen steadily.
- Weather balloons rise to about 30 kilometres. They show that the air stops getting colder above a certain height, about 11 kilometres over Europe and about 16 over India. *How we know:* Instruments sent up since 1902 CE have found the same layered pattern over every part of the world.
- Warnings of cyclones, based on satellite and model tracks, saved many lives in Odisha in 2019. *How we know:* More than a million people were moved to shelters before Cyclone Fani crossed the coast. About 64 people died, against more than 10,000 in the super cyclone of 1999.

## How we found out
**Léon Teisserenc de Bort, Richard Assmann, Pavel Molchanov, and the team of the first weather satellite, TIROS-1, About 1900 CE to 1960 CE.** By 1890 CE people could tell the air gets colder as you climb a mountain. Many thought it kept getting colder all the way up, to the edge of the sky. It fitted what they felt on every hill. But nobody had been high enough to test it. Kites and balloons with a person in them could not go far, and some of the people died from cold and thin air. Around 1900 CE, Léon Teisserenc de Bort in France and Richard Assmann in Germany sent up light balloons. They carried a small recording instrument and no passenger. The balloons rose far higher than any person, then burst and fell, and the instruments were picked up and read. Teisserenc de Bort sent up hundreds. In 1902 CE both men reported that above about 11 kilometres, over Europe, the air stopped getting colder. It stayed the same, or even warmed. The shock was great, and so was the way it was found: by a cheap thing that went where no person could. In 1930 CE the Russian scientist Pavel Molchanov sent up a balloon with a radio, so the readings came down at once. In 1960 CE the first weather satellite looked down from above.  
*What people believed before:* That the air gets colder with height all the way up, because it does on every mountain a person can climb.

## Challenging perspectives
- **A butterfly's wings could really set off a tornado weeks later.** (A popular reading of Edward Lorenz's talk of 1972 CE; *debated*)  
  For: A tiny change in the air does grow in a model, and Lorenz's computer runs showed it.  
  Against: Lorenz asked it as a question. Real air has so many other tiny changes that no one flap can be picked out as the cause. Most scientists use the butterfly as a picture of sensitivity, not as a cause.
- **The Moon and planets can forecast the weather months ahead.** (Traditional almanacs in many cultures, and some modern writers; *rejected*)  
  For: The Moon does move the tides, and some people have kept long diaries that seem to match.  
  Against: Careful tests of long diaries and almanacs against measured weather have not found success beyond chance for daily weather. Weather offices do not use them.
- **Quantum chance makes the weather truly random, so a perfect forecast is impossible even in principle.** (Some physicists; *minority*)  
  For: At the smallest scale, physics gives only chances, and these may add to the tiny differences chaos grows.  
  Against: Chaos is already enough to stop long forecasts, with no need for quantum chance. Most weather scientists treat air as following exact rules.

## Roots
We have followed a forecast from its readings to its limits. Now we ask what knowing and not knowing the future tells us about ourselves and the world.

**Deep truth.** In the Forks Test, two marbles started a finger-width apart usually end in the same bin, or a bin next to it, after one block. After three blocks they usually end in different bins. If your tray does not do this, an honest 'no' is still a result. Nothing was added to either roll, and the small gap simply grew at each fork. So a forecast that goes wrong need not come from a wrong rule or a careless forecaster. The weather can follow exact rules and still be impossible to see far ahead.  
*Habit it breaks:* We think that if something follows exact rules, then we ought to be able to predict it, and that a wrong prediction means a mistake. The test separates 'exact' from 'predictable'.  
*Evidence:* The marble followed the same tray and the same rules every time, and the ends usually spread out as the forks increased.

- *who am i:* You make small forecasts all day: where a ball will land, whether the bus will come. Many neuroscientists think the brain works by guessing ahead and then correcting itself. You do not need to be sure to act well, and you can learn from the days when you were wrong.
- *what is life:* Living beings read the signs of coming weather too. Many plants flower as the days lengthen, and many birds begin to nest. They do not know the future. They act on clues that are usually right, and this is what a forecast does.
- *what is this world:* The world follows rules, and yet it is full of surprise, because tiny differences grow. Small differences join every part of the air to every other part. So no part can be fully understood alone.

The sky above you holds the small differences of the whole world. A forecast is made by joining readings from stations, ships, balloons and satellites into one picture. Where the picture is blurry, the forecast fades. The weather is not a separate thing in each place. It is one moving whole, and any piece we cut out of it loses its meaning. Consciousness is the ground from which all this arises, and the forecaster, the instrument and the sky are one ground meeting itself. Many scientists do not accept this last step, and their view is given below.

- **Rig Veda 10.129, the Nasadiya Sukta:** The hymn asks how the world began. It ends by saying that perhaps the one who watches from the highest place knows, or perhaps even that one does not. (The hymn is comfortable with an honest 'we do not know'. A forecast does the same when it says seventy in a hundred and not 'yes'.)
- **Udana 6.4, the story of the blind men and the elephant, in the Pali Canon:** Some blind men touch different parts of an elephant, and each says the elephant is like a pot, a rope or a wall. They quarrel because each holds only one part. (Each run of the model is one possible weather. Taken together the fifty runs show the shape of what may come, and no one run is the truth.)
- **Tao Te Ching, chapter 64:** A tree that fills a person's arms grows from a tiny shoot, and a journey of a thousand miles starts beneath one's feet. (Small beginnings become large endings. The marbles and the weather show this with numbers.)
- Science (settled): Small errors in the start of a weather model grow, and so forecasts of daily detail lose skill after about two weeks.
- Science (open): Whether the world is exact, or has real chance deep in its smallest parts, is not decided.
- Other view, Pierre-Simon Laplace, in 1814 CE, and many physicists since: Laplace held that a mind which knew every position and force would know all of the future. Chaos shows that nobody can know the start well enough. Laplace's view says that the exactness is still there, so it is our knowing that is limited, not the world. Other physicists think quantum chance puts real randomness in the world itself.
- Practice, Say how sure you are (3 min): Sit by a window with your child. Look at the sky together. Ask your child to say what the weather will be in an hour. Then ask for a number out of 10 for how sure they are. Write both down. In an hour look again. Do not mark it right or wrong. Only ask: was my number a good one? Do this a few days in a row.
- Ask: If the weather follows exact rules, is it still free to surprise us? What would 'free' mean here?
- Ask: Is it better to be told a number you can use, or to be told nothing until the sky is certain?
- Ask: How is a forecast like a story told by many people who each saw one part?

## Deep and big questions
- *deep:* If the weather follows exact rules, is tomorrow already decided? And if nobody can ever know it, does it matter? (hint: Separate 'decided' from 'knowable', and ask what each word needs.)
- *deep:* She said rain was likely, 70 out of 100, and the day stayed dry. Was she wrong, or truthful about a day that happened to be dry? (hint: Think about what you would have to count to find out, and how many days.)
- *deep:* Every forecast uses a gap-filled guess for the places nobody measures. Is a forecast a discovery or a story we build from clues? (hint: Think of what a detective does with missing evidence, and how a forecast is checked afterwards.)
- *big:* A computer program trained on forty years of old weather may forecast well without knowing any physics. Does it understand the weather, or only copy it? (hint: Ask what you would test to tell the difference, and whether the same question can be asked of a person.)
- *big:* Richardson imagined 64,000 people each working out one patch of sky. Is the sky itself a very large calculation, and the computer only a smaller copy of it? (hint: Compare what the sky does with what the computer does, and ask what is the same and what is not.)
- *big:* Farmers read clouds and birds. Computers read satellites. When they disagree about tomorrow, whose knowledge counts, and how could we find out? (hint: Think of how to keep score fairly across many days.)
- *deep:* Small things lose predictability first. Does that mean a large pattern is more real than the small things inside it? (hint: Think of a cyclone and the single raindrops in it, and ask which one you can name, follow and forecast.)
- *big:* If people knew the weather of the next month, how would life in a city or on a farm change, and would everyone be better off? (hint: Think of who would use the knowledge first, and who would be left out.)

## Story: The Box in the Millet Field
*A made-up story set in inland Tamil Nadu. Deepa, Ponnuthai and Dr. Revathi are imagined. What is real: weather balloons carry instrument boxes that can land in fields, and forecasters run a model about 50 times with tiny changes. What it is like to be a field or a cloud is not known to anyone.*

The box landed in the millet field on a bright Tuesday morning, and Deepa, who was nine, found it before the birds did. It was light as a dried gourd, with a torn red balloon on a string and a small white parachute caught in the stalks.

'Do not open it,' said Ponnuthai, who farmed the next plot. She turned the box over. A label in Tamil and English said that this was a weather instrument, and gave a number to call.

Deepa called. A woman answered from the weather office in Chennai. Her name was Dr. Revathi. 'Where did it land?' she asked, and laughed when Deepa said the millet field. 'It went up from our station two days ago, and the wind carried it far to the west. It climbed about thirty kilometres, past the highest clouds. It sent us the temperature, the damp and the wind all the way up. Then the balloon burst, and your field caught it.'

Deepa held the phone so that Ponnuthai could hear too. 'Thirty kilometres?' said Ponnuthai. 'My bullocks have not gone that far in their lives. Does the box know when it will rain?'

'The box does not know,' said Dr. Revathi. 'But we give its numbers to a computer, along with thousands of others, from stations, ships and satellites. The computer cuts the sky above India into boxes, and works out what each box does in the next few minutes. Then it does it again, thousands of times.'

'Then you can tell me if the rain will come on Thursday,' said Ponnuthai. 'I want to put in the groundnut seed.'

There was a short silence on the line. 'I cannot say yes or no,' said Dr. Revathi. 'Here is what I can do. I run the computer fifty times. Each time I change the starting numbers by a tiny amount, smaller than any instrument can tell. This morning thirty-five of the fifty runs give rain on Thursday and fifteen do not. So I say seventy in a hundred.'

Ponnuthai thought about that. 'So fifteen of your fifty skies stay dry.'

'And I cannot tell which sky is ours,' said Dr. Revathi. 'If the start were perfect, the fifty runs would agree. But there are gaps in what we measure, and a small gap grows. Last month the runs were all in agreement for a week, and I could tell the people of Rameswaram a cyclone was coming. This month they are split.'

Deepa looked at the box in her hands. 'Then this box helps the fifty runs to come closer.'

'Every box helps,' said Dr. Revathi. 'Yours will not change the answer for Thursday. But with more boxes, and more satellites, a forecast that once could see three days ahead can see five. In some weeks, it will see seven.'

Ponnuthai said she would sow half her seed on Wednesday and keep half back, and she told the plan to Deepa as if it were a bargain. Deepa wrote it down. If the seventy came true, the half would have enough water. If the thirty came true, the other half would be safe.

On Thursday morning Deepa went out to the millet field before school. The sky was grey, and there was a low line of cloud to the west, and no rain yet. By afternoon the first drops fell on the dust, and the smell of wet soil rose from the fields. Ponnuthai, standing in her doorway, held out a palm to the rain and said nothing.

That night Deepa looked at her page. Dr. Revathi had said seventy in a hundred. It had rained, and Deepa could not tell from one day if she had spoken the truth. 'You would need to ask about a hundred days like it,' Dr. Revathi said when Deepa called back, 'and count the rainy ones. If about seventy of them were wet, then I told you the truth every time, including the days that stayed dry.'

Deepa put the torn red balloon on her wall, beside the wall calendar. She started a column on it for the forecast's number, and one for what really happened, and a third, for the days she would add, one by one, until there were a hundred.

**For the parent:** A forecast is not a promise about one day. It is an honest statement of how sure the best clues allow, and it can only be judged over many days. The sky follows exact rules, and our clues are never exact enough to follow it forever.

- Ask: Ponnuthai sowed half her seed and kept half back. What does that tell you about how to use a number like seventy in a hundred?
- Ask: Dr. Revathi could not say which of the fifty skies was the real one. Does that make her forecast less useful, or more honest?
- Ask: How would you count the days to find out if a forecaster is telling the truth?

## Games
### g1 · Make the Call: a forecast card game with 12 cards (25 min)
- **rules:** Shuffle the 12 cards. Put them in one pile with the situation side up.; Players take turns to be the guesser. The player on the guesser's left is the reader. In a game for two, the other player is the reader.; The reader turns the top card, reads the situation aloud and keeps the back hidden.; The guesser says the call and gives a reason. They may talk it over for 10 seconds.; The reader reads the back. A good call earns 1 point. A good reason, which matches the idea on the back, earns 1 point.; If the call is wrong, the guesser still earns the point for a reason that matches the idea. Then the card goes to the discard pile.; The game ends when all 12 cards are used. With 2, 3 or 4 players, each player is the guesser 6, 4 or 3 times.; The player with the most points wins. A tie is a shared win. Then talk about which card was hardest.
- **Printable cards: 12 forecast cards (front is the situation, back is the call and the reason):** Why do forecasters use many runs with tiny changes, and not just one? (back: No start is exact. The spread of the runs shows how sure to be.); Of 50 runs, 47 send a cyclone to Odisha and 3 send it far north. What do you do with the 3? (back: Mention them. The forecast is still sure, but a small chance of another track should be told.); Name the three causes of a wrong forecast. (back: The start, with gaps and faulty readings. The model, with boxes that are too wide. And errors that grow, which is chaos.); A forecaster said 50 out of 100 for rain on 40 days. It rained on 38 of them. Was she reliable? (back: No. About 20 wet days were expected, and 38 is far more. Her chances were too low.); A forecaster always says 100 out of 100 for rain. It rains on 60 of 100 days. Is she reliable? (back: No. A chance of 100 out of 100 must come true every time. She was wrong on 40 days.); A cyclone forms far out in the Bay of Bengal, 500 kilometres from any land station. Which tools can still see it? (back: Satellites, and ships and buoys at sea. A land station is too far away.); The model must guess the air over a wide stretch of open ocean, where nobody took readings. What kind of trouble is that? (back: Trouble with the start, the first of the three causes. More buoys and satellites help.); The readings are perfect, the model is perfect, and the forecast for 20 days ahead still fails. Why? (back: Errors grow, and nobody can measure every last decimal. This is chaos, the third cause.); A farmer asks if it will rain at noon on 14 July, months ahead. Should the forecaster say yes or no? (back: Neither. Only a chance is honest, and the detail of one day is lost far ahead.); Why can better satellites not remove the two-week limit? (back: They improve the start, but errors still grow. Nothing removes that third cause.); Which can be forecast further ahead: a cyclone crossing Odisha, or rain on your street at 3 pm? (back: The cyclone, up to about a week. Big, slow things stay forecastable longer than small, quick ones.); A program trained on forty years of weather maps makes a ten-day forecast in a minute. What do careful forecasters worry about? (back: That it may fail for a storm unlike any it has seen. Weather offices test it next to the physics models.)
- **Printable score sheet: Score sheet, to copy by hand: one column for each player and 12 rows, one for each card:** For each card, write a tick for a good call and a tick for a good reason.; At the end, add up each column. The player with the most points wins. A tie is a shared win.
- **g1s1 (5 min)**  
  *Parent does:* Cut out the 12 cards from the printed sheet and shuffle them. Make sure each card has the situation on the front and the answer on the back.  
  *Parent says:* Each card is a forecasting situation. We make the call and give the reason. Which kind of forecast do you think is hardest to make?  
  *Child mode:* Cut out the cards. Shuffle them. Read the rules.
  - Note: Cutting is for the grown-up if the child is under 8. Keep the cards in an envelope for next time.
- **g1s2 (15 min)**  
  *Parent does:* Play the game. After each card, spend 10 seconds on the reason: was the problem the start, the model, or growing errors?  
  *Parent says:* Listen to the situation. What call would you make? Which of the three causes is it about?  
  *Child mode:* Listen to the card. Make the call. Give a reason.
  - Ask: Which two cards were about the same cause? (good: The gap over the ocean and the missing station both come from the start.; The perfect model and the two close runs are both about growing errors.)
- **g1s3 (5 min)**  
  *Parent does:* Count the points. Pick the hardest card and explain it to someone who has not played.  
  *Parent says:* Which card was hardest? Can you explain it now?  
  *Child mode:* Count the points. Explain one hard card.
  - Think: Which card would you add for a place that you know?

## Experiments
### e1 · The Forks Test: do two marbles that start a finger-width apart end in the same place? (45 min)
- **question:** A marble is rolled down a tilted tray from a start mark. With one round block in the way, and then with three, how many different places does the marble end in? How far apart do two starts only a finger-width apart end up?
- **predict:** Guess first. With one block, will two starts a finger-width apart end in the same place or far apart? What about with three blocks? Say why you think so.
- **fair test:** Use the same marble, the same tray, the same tilt, the same start marks and the same release height every time. Only the number of blocks changes, from one to three. Roll from each start 10 times, because one roll can be a fluke.
- **safety:** A marble or a clay ball is a small part. Keep them from children under 5, and pick up any that roll on to the floor.
- **record:** Number the 8 bins from 1 on the left. After every roll, write the bin number in the table. Then count how many different bins each set of 10 rolls reached. Draw the tray from above, with the blocks, the two start marks and a dot for every roll.
- **results table:** Blocks in the way | Start mark | Bin number of each of the 10 rolls | How many different bins | Most common bin
- **s1 (8 min)**  
  *Parent does:* Prop one short end of the tray on books, so it tilts about 3 centimetres. Tape a line near the top. Mark start A and start B on it, 1.5 centimetres apart. Tape 8 bins along the bottom edge and number them from the left.  
  *Parent says:* We will roll a marble from two starts that are only a finger-width apart. Do you think the marble will end in the same place from both?  
  *Child mode:* Prop up the tray. Mark A and B a finger-width apart. Tape and number 8 bins.
  - Note: A finger-width is about 1.5 centimetres. Test the tilt with one roll. The marble should reach the bottom in about 1 to 2 seconds. If it is slower, add a book. Keep marbles away from children under 5, who may put them in their mouths. Pick up any marble that rolls off the table.
- **s2 (4 min)**  
  *Parent does:* Ask for a guess and a reason before any roll. Ask your child to draw the tray from above. Ask them to sketch where the marbles from A and B will end, with one block and then with three.  
  *Parent says:* With one block in the way, will A and B end in the same place? What about with three blocks? Why do you think so?  
  *Child mode:* Draw the tray from above. Draw where you think each marble will end.
  - Ask: What do you think a block does to a marble? (good: It pushes the marble left or right.; Hitting the block a little to one side sends the marble to that side.)
  - Note: Many children guess that a tiny gap at the start stays tiny. Do not correct it. The tray will answer.
- **s3 (10 min)**  
  *Parent does:* Stick one block below the marks, so that A and B are both a little to the left of its middle. Hold the marble on mark A with one finger, lift the finger without a push, and let it roll. Write the bin number. Do this 10 times, then 10 times from B.  
  *Parent says:* Watch where the marble goes after the block. Write the bin number each time. Do the ten rolls from A first, and then ten from B.  
  *Child mode:* Roll from A ten times. Write each bin number. Then roll from B ten times.
  - Ask: From the same start, did the marble always end in the same bin? (good: Not always, but it stayed in one or two bins.; The bins were close together.)
  - Note: With one block, the 10 rolls from one start usually end in 1 or 2 bins. A and B end in the same bin or in bins next to each other. If the marble goes everywhere, move the start marks further left of the block's middle.
- **s4 (4 min)**  
  *Parent does:* Count how many different bins each start reached. Write it in the table. Then add two more blocks. Put one block exactly where the marble usually arrives after the first block. Put the other 3 centimetres to its side and a little lower.  
  *Parent says:* Count the different bins for A and for B. Now we add two more forks. Where do you think the marble will go?  
  *Child mode:* Count the bins. Add two more blocks lower down.
  - Note: The second block should sit in the marble's usual path, so that small differences decide whether it goes left or right. The tray should be rolled once or twice to find the place.
- **s5 (12 min)**  
  *Parent does:* Roll 10 times from A and 10 times from B, with all three blocks in place. Write each bin number in the table. Keep the tilt, the marble and the release the same as before.  
  *Parent says:* Same marble, same tilt, same starts. Only the number of blocks has changed. Where does the marble end this time?  
  *Child mode:* Roll ten times from A and ten from B. Write each bin number.
  - Ask: Are the ends more spread out or less spread out than with one block? (good: More spread out.; The marbles from one start reached more bins.)
  - Note: With three blocks, rolls from one start usually reach 3 to 5 bins, and A and B often end in different bins. This is the usual result and not a promise. If you see no change, move the blocks closer together, tilt the tray more, and try again. Write down what you really saw.
- **s6 (7 min)**  
  *Parent does:* Count the different bins for each set of 10 rolls. Write how far apart the most common bins of A and B are. Compare one block with three. Ask your child to write what they thought, what they saw and why.  
  *Parent says:* Nothing was added to the second roll. So why did the ends spread out when we added blocks?  
  *Child mode:* Compare one block with three. Write what you thought, what you saw and why.
  - Note: The finding is that a tiny gap can grow at each fork. This is a model of why a forecast is hard far ahead. It is a tray, and the real air is far more complicated. Not every tray will show this clearly. An honest 'no' is still a result, and it is worth asking what was different.
  - Think: If you had six blocks, what do you think would happen? How could you find out?

## Activities
### a1 · The gap guess: can you fill a hole in the weather map? (25 min)
- **record:** A table with the city, the temperature you guessed, the real temperature and the difference. Then a sentence saying which guess was best, which was worst and why.
- **a1s1 (8 min)**  
  *Parent does:* Open the weather page. Choose nine cities along a rough line, such as Kanyakumari, Madurai, Coimbatore, Ooty and Mysuru. Copy each city's temperature. Make sure one is a hill town and one is on the coast.  
  *Parent says:* A weather map is made from readings at places. What happens to the places with no reading?  
  *Child mode:* Copy nine cities and their temperatures in a list.
  - Note: Any nine cities will do. A hill town such as Ooty or Kodaikanal, and a coastal city such as Chennai or Kochi, make the lesson clearer. Use the same moment for every city, since they come from one page.
- **a1s2 (9 min)**  
  *Parent does:* Cover one city's number with the card. Add the two neighbours' numbers and halve the total. That is your guess. Write it down. Then lift the card and write the real number and the difference. Do this for three cities, including the hill town and the coastal city.  
  *Parent says:* Guess the hidden number from the two cities beside it. How close do you think you will be? Is the guess better or worse for a hill town?  
  *Child mode:* Hide a number. Add the two neighbours and halve it. Write your guess.
  - Ask: Which guess was nearest, and which was furthest? (good: A city in the middle of a flat area was nearest.; The hill town was furthest, because height makes it cooler than its neighbours.)
- **a1s3 (8 min)**  
  *Parent does:* Look at the three differences. Ask your child why one guess was far out. Then ask what a forecaster does when there is no station for hundreds of kilometres.  
  *Parent says:* When a guess is far out, what was different about that place? What could a forecaster add to guess better?  
  *Child mode:* Look at your three differences. Say why one guess was far out.
  - Note: The simple average does worst where the land changes fast, such as hills and coasts. Forecasters use more than the neighbours: satellites, ships and the model's own earlier forecast, as the lesson says.
  - Think: What other readings could help guess a place in the middle of the sea?
### a2 · Fit the boxes: what can a ten-kilometre box see? (25 min)
- **record:** Write the width of one box on your map in centimetres, and the number of boxes over your district. List five things smaller than a box, and three that are bigger.
- **a2s1 (6 min)**  
  *Parent does:* Find the scale bar on the map. Measure it with the ruler, and work out how many centimetres on your map stand for 10 kilometres. Write the box width.  
  *Parent says:* A weather model cuts the air into boxes 10 kilometres wide. How wide will one box be on this map?  
  *Child mode:* Measure the scale bar. Work out how wide a 10 kilometre box is on the map.
  - Note: For example, if 2 centimetres on the map stand for 20 kilometres, then 1 centimetre stands for 10 kilometres. A phone map's scale bar changes when you zoom, so take a screenshot and measure that one.
- **a2s2 (10 min)**  
  *Parent does:* Lay the clear sheet over the map. Draw a grid of boxes of that width. Count how many boxes cover your district. Write the number.  
  *Parent says:* How many boxes does the model have for the whole of our district? Is that many or few?  
  *Child mode:* Draw the grid. Count the boxes over your district.
  - Ask: Is the whole district a few boxes or many? (good: Only a few boxes.; The model sees the district as a handful of numbers.)
- **a2s3 (6 min)**  
  *Parent does:* Mark five things smaller than a box on the map. Try a thunderstorm 3 kilometres wide, a lake, a hill, a school and a narrow ridge. Then mark three bigger things, such as the district and a cyclone. Say which the model can see well.  
  *Parent says:* Which of these can a model with 10 kilometre boxes see well, and which will it only guess?  
  *Child mode:* Mark small things and big things. Say which the model sees well.
  - Note: Things smaller than a box are guessed with rough rules. This is cause two of a wrong forecast in the lesson.
- **a2s4 (3 min)**  
  *Parent does:* Now halve the box width to 5 kilometres and redraw one corner. Count how many small boxes fill one big box. Ask why forecasters would want this and what it costs.  
  *Parent says:* If each box becomes half as wide, how many new boxes fit inside one old box? What would the computer need?  
  *Child mode:* Halve the width. Count the small boxes inside one big box.
  - Note: The answer is 4, since the box is 2 times as long and 2 times as wide. Smaller boxes also need shorter jumps, so the work grows by more than 4 times.
  - Think: Four times the boxes, plus more steps in time. Why does that need a faster computer?

## Projects
### p1 · The sureness diary: eleven days of forecasts with a number (65 min, 11 days)
- **safety:** Never look at the Sun. Look at the clouds and the blue sky. Stay well back from the edge of a balcony or terrace.
- **record:** A table with one row for each day: forecast, number out of 10, what happened, right or wrong. At the end, count the right ones among days with a number of 7 or more, and among days with 4 or less.
- **schedule:** day 1: Rule the notebook. Make forecast 1 for tomorrow at 5 in the afternoon. (10 min); day 2: Look at the 5 pm sky and mark yesterday's forecast right or wrong. Then make a new forecast with a number. (5 min); day 3: Look at the 5 pm sky and mark yesterday's forecast right or wrong. Then make a new forecast with a number. (5 min); day 4: Look at the 5 pm sky and mark yesterday's forecast right or wrong. Then make a new forecast with a number. (5 min); day 5: Look at the 5 pm sky and mark yesterday's forecast right or wrong. Then make a new forecast with a number. (5 min); day 6: Look at the 5 pm sky and mark yesterday's forecast right or wrong. Then make a new forecast with a number. (5 min); day 7: Look at the 5 pm sky and mark yesterday's forecast right or wrong. Then make a new forecast with a number. (5 min); day 8: Look at the 5 pm sky and mark yesterday's forecast right or wrong. Then make a new forecast with a number. (5 min); day 9: Look at the 5 pm sky and mark yesterday's forecast right or wrong. Then make a new forecast with a number. (5 min); day 10: Look at the 5 pm sky and mark yesterday's forecast right or wrong. Then make a new forecast with a number. (5 min); day 11: Mark forecast 10, then compare your sure days with your unsure days. (10 min)
- **p1s1 (10 min)**  
  *Parent does:* Day 1. Rule the notebook. Choose one question that has a clear answer at 5 in the afternoon, for example: will there be more cloud than blue sky? Look at today's sky. Forecast tomorrow's sky and write a number from 1 to 10 for how sure you are.  
  *Parent says:* We will make a forecast each evening, and say how sure we are. Before we start, what makes you more sure on some days?  
  *Child mode:* Rule the notebook. Forecast tomorrow's sky. Write how sure you are out of 10.
  - Note: Any question with a clear yes or no works, such as more cloud than blue, or a breeze strong enough to move a leaf. Use the same question every day. If you cannot see the sky from the home, use the weather at a balcony or window you can reach.
- **p1s2 (5 min)**  
  *Parent does:* Day 2. At 5 in the afternoon, look at the sky and mark yesterday's forecast right or wrong. Then forecast tomorrow's sky and write a number from 1 to 10.  
  *Parent says:* Was yesterday's forecast right? Was your number high or low? What do you notice today that helps for tomorrow?  
  *Child mode:* Check yesterday. Mark right or wrong. Make a new forecast with a number.
  - Note: Do not mark a low number as bad. A number of 3 means 'I am not sure', and it is a fair thing to write.
- **p1s3 (10 min)**  
  *Parent does:* Days 3 and 4. Do the same as on day 2. Check yesterday's forecast, then forecast tomorrow with a number.  
  *Parent says:* Is there a pattern in the days when you were sure?  
  *Child mode:* Check yesterday. Forecast tomorrow. Write the number.
  - Ask: Do the days you were surer about seem to be right more often? (good: Perhaps, but only a few days so far.; I need more days to tell.)
- **p1s4 (30 min)**  
  *Parent does:* Days 5 to 10. Do the same each evening. On day 10, forecast the sky for the next afternoon, which is the last forecast.  
  *Parent says:* Keep going. Ten forecasts is the minimum to compare. More would be better.  
  *Child mode:* Keep checking and forecasting each evening.
  - Note: If a day is missed, write 'missed' and carry on. A few gaps do not spoil the result. If your child enjoys it, keep going to 30 days, since ten days is still too few to judge well.
- **p1s5 (10 min)**  
  *Parent does:* Day 11. Mark forecast 10. Then sort your ten forecasts into days with a number of 7 or more, and days with 4 or less. Count how many were right in each group. Ask your child what they notice.  
  *Parent says:* If your numbers were honest, the surer days should be right more often. Were they?  
  *Child mode:* Sort your days into sure and unsure. Count how many were right in each group.
  - Note: With only ten days the groups are small, perhaps 3 to 5 days each, so chance plays a big part. Say so. The lesson idea is that a forecast is judged over many days, and this is a first small try.
  - Think: Why would a forecaster need many more than ten days to know if her numbers are reliable?

## Challenges
### ch1 · A rain gauge you can trust: read a light shower of 2 millimetres (40 min)
- **problem:** Build a rain gauge from things at home. Make it show a 2 millimetre shower as a depth you can read to the nearest millimetre on a ruler. There is more than one good way.
- **safety:** A grown-up cuts the bottle. Test indoors, on a towel over a tray, and never outdoors in a storm.
- **your turn:** Invent your own way of showing a light shower clearly, and test it with the same 10 millilitres. Say what you changed, what you measured and what could still go wrong.
- **constraints:** Use only things you can find at home. No electricity.; Test every design with the same 'shower', poured slowly from a tumbler held 20 centimetres above the opening.; The shower is the volume that makes 2 millimetres of rain on the opening: about 10 millilitres for an opening 8 centimetres wide.; Stand the gauge on a towel, indoors, and pour over a tray. Do not test it in a storm.
- **general:** Use a straight-sided bottle with a ruler taped to it. Water caught in a straight-sided container has the same depth as the rain that fell.; Choose a narrower container, so the same water makes a deeper layer.; Read the ruler at the level of the water, and use the flat middle of the surface.
- **creative:** Put a wide funnel over a narrow tube, so that a 2 millimetre shower shows as a depth about 16 times greater. Then divide the reading by 16.; Colour the water with a drop of food colour so that the top of the water is easier to see against the ruler.; Weigh a gauge with a stone in the bottom, so wind does not tip it. Then a taller design is possible.; Fix a floating card marker on the water that rises with the rain and points to a scale.
- **ch1s1 (10 min) · grown-up needed**  
  *Parent does:* A grown-up cuts the top off a straight-sided bottle with scissors. Stand it in a tray on a towel. Tape a ruler to the outside with 0 at the bottom. Measure 10 millilitres in the jug and pour it slowly from 20 centimetres up. Read the depth.  
  *Parent says:* How deep is 10 millilitres of water in this bottle? Is a 2 millimetre shower easy to read?  
  *Child mode:* Make a plain gauge. Pour 10 millilitres. Read the depth on the ruler.
  - Note: For a bottle 8 centimetres wide, 10 millilitres makes a depth of 2 millimetres, since the area is about 50 square centimetres. A ruler is hard to read to better than 1 millimetre, so this is a rough reading. This is the problem to solve.
- **ch1s2 (15 min)**  
  *Parent does:* Try the usual fixes one at a time. Use a straighter and narrower bottle. Move the ruler closer to the bottom. Tilt your head to read at the water's level. Pour the same 10 millilitres each time and write the reading.  
  *Parent says:* Which fix gives the clearest reading? Why does the water look higher when you read it at its own level?  
  *Child mode:* Try each fix. Pour 10 millilitres each time. Write the reading.
  - Ask: Which fix helped most? (good: Reading at the level of the water.; A narrower bottle shows a deeper layer for the same water.)
- **ch1s3 (12 min)**  
  *Parent does:* Now try a creative fix. Put a wide funnel over a narrow tube, about 2 centimetres wide. Pour 10 millilitres into the funnel and read the depth in the tube. Divide the reading by 16 to find the rain depth. Compare it with the true 2 millimetres.  
  *Parent says:* The funnel gathers rain from a wide opening and pours it into a narrow tube. What do you think happens to the depth?  
  *Child mode:* Pour 10 millilitres into the funnel. Read the tube. Divide by 16.
  - Note: A funnel 8 centimetres wide over a tube 2 centimetres wide magnifies the depth 16 times, since (8 divided by 2) squared is 16. So a 2 millimetre shower shows as about 32 millimetres in the tube. If your funnel or tube is a different width, work out your own number the same way.
- **ch1s4 (3 min)**  
  *Parent does:* Pick your best design and write why it worked. Then invent one more idea of your own and test it with the same shower.  
  *Parent says:* Which design would you trust, and why? What could still make its reading wrong?  
  *Child mode:* Choose your best gauge. Say why. Try one idea of your own.
  - Think: A gauge in a real field must stay put in wind. How would you change your design for that?

## Worksheets
### Readings, models and starts (core) (core, 15 questions)
1. (mcq) Which readings does a radiosonde send down as it rises?  
   Options: Only the temperature at the ground / Pictures of the clouds / The rain in a village gauge / Temperature, humidity and pressure at every height  
   **Answer:** Temperature, humidity and pressure at every height. *Why:* The box of instruments under the balloon measures the air as it climbs, and also notes where it is, which shows the wind.
2. (truefalse) Most of the Earth's surface is sea, so there are big gaps in the map where nobody takes readings.  
   **Answer:** True. *Why:* True. Ships and buoys are few compared with the size of the oceans, so the model has to guess in the gaps.
3. (match) Match each tool with what it sees.  
   **Answer:** weather station → the air near the ground in one place; weather balloon → a line of readings from the ground upward; geostationary satellite → one side of the world, again and again; radar → rain inside a storm and where it moves. *Why:* Each tool sees a different part of the air. A forecast joins them all.
4. (fill) A weather model cuts the air into ____ and works out how each one changes a few minutes ahead.  
   **Answer:** ['boxes', 'a grid of boxes', 'grid boxes']. *Why:* The boxes are about 10 kilometres wide, and there are many layers of them.
5. (order) Put these steps of making a forecast in order.  
   **Answer:** ['Readings are collected at one moment', 'Readings are blended into a best starting picture', 'The model moves every box a few minutes ahead', 'The step is repeated thousands of times', 'Forecasters read the result']. *Why:* The start comes first. The stepping repeats until the day asked for, and then people read it.
6. (mcq) A forecast for 8 days ahead needs thousands of short jumps. What happens to a tiny error at the start?  
   Options: It vanishes after the first step / It is carried through every step / It only matters on the first day / It is fixed by the computer  
   **Answer:** It is carried through every step. *Why:* Each step starts from the one before, so any error at the start is carried with it all the way.
7. (count) A model has boxes 10 kilometres wide. How many boxes fit in a line along 500 kilometres?  
   **Answer:** 50. *Why:* 500 divided by 10 is 50.
8. (write) In your own words, say why even a perfect computer cannot forecast a month of daily weather.  
   **Answer:** A good answer says that nobody can measure the start exactly. A tiny error grows with every jump until the forecast is nothing like the real weather. It may mention chaos and about two weeks.. *Why:* The rules are exact, but the start can never be exact. Errors grow and the detail is lost after about two weeks.
9. (draw) Draw ten forecast tracks for a cyclone: some that agree, some that fan out. Label the surer warning.  
   **Answer:** Two drawings. In the first, ten lines run together to one coast, and are labelled surer. In the second, the lines spread to several coasts, and are labelled less sure.. *Why:* Agreement between runs means small errors did not matter much. A fan means they did, so the forecast is less sure.
10. (mcq) Which set of 10 runs gives forecasters the most confidence?  
   Options: All ten put the rain on the same day / Five put it on Monday and five on Friday / Each run says a different month / Nine say no rain and one says rain  
   **Answer:** All ten put the rain on the same day. *Why:* When runs from slightly different starts all agree, the answer is steady. Many different answers mean the start matters a lot.
11. (truefalse) A forecaster who says 'rain, 100 out of 100' on every day can never be called reliable unless it rains every day.  
   **Answer:** True. *Why:* True. A reliable forecaster's chances come true as often as she says. A forecast of 100 out of 100 must be right every time to be reliable.
12. (mcq) A farmer in Madurai wants to plan which crop to sow for the season. Which forecast helps most?  
   Options: The exact hour of tomorrow's first shower / A cloud picture from last week / A seasonal outlook for the monsoon / A report of a storm in another country  
   **Answer:** A seasonal outlook for the monsoon. *Why:* Seasonal outlooks give the chance of a wetter or drier season. They are less sure than tomorrow's forecast, but they match the farmer's question.
13. (odd) Which is the odd one out, and why? Weather station, buoy, radiosonde, ensemble.  
   **Answer:** Ensemble. The other three are instruments that take readings. An ensemble is a set of model runs.. *Why:* The first three measure the air or sea. An ensemble is made on a computer from the readings.
14. (perspective) A farmer's forecast failed. Was it the forecaster's mistake?  
   **Answer:** Answers vary. A strong answer prefers the forecaster's view, because a chance forecast is judged over many similar days. It says it would count the rainy days among all the 70 out of 100 days.. *Why:* Both views are honest, but a single dry day cannot show that a 70 out of 100 forecast was wrong.
15. (write) Make up a forecast with a number for tomorrow where you live. Say how you would check it after 20 days.  
   **Answer:** A forecast with a clear yes or no and a chance, such as '6 in 10 that the afternoon is cloudy'. A check collects the days given the same chance and counts how often it happened.. *Why:* Checking over many days, and not one, is how a chance forecast is judged.
### Chaos, ensembles and scores (stretch) (stretch, 15 questions)
1. (mcq) Which sentence about chaos is right?  
   Options: Chaos means anything can happen / Chaos means the rules are broken / Exact rules can give results that are hard to forecast / Chaos only happens on stormy days  
   **Answer:** Exact rules can give results that are hard to forecast. *Why:* A chaotic system follows exact rules. Tiny differences at the start grow, so the far result cannot be seen.
2. (truefalse) A pencil balanced on its point falls left or right according to the smallest push, so its fall is hard to forecast.  
   **Answer:** True. *Why:* True. The rules of motion are exact, but the tiny push at the start decides the result.
3. (count) An error of 1 degree doubles every day. How many degrees is it after 5 days?  
   **Answer:** 32. *Why:* 1, 2, 4, 8, 16, 32. That is 1 times 2 five times, which is 32.
4. (fill) A single thunderstorm lasts an hour or two, so its place can only be forecast a few ____ ahead.  
   **Answer:** ['hours']. *Why:* Small, quick things lose their predictability first.
5. (match) Match each thing with how far ahead its detail can be forecast.  
   **Answer:** a single thunderstorm → a few hours; the path of a cyclone → about a week; a whole season's average → months. *Why:* The bigger and slower the thing, the further ahead we can see it.
6. (mcq) In 50 runs, 35 show rain. What chance would the forecaster most likely quote?  
   Options: 70 out of 100 / 35 out of 100 / 50 out of 100 / 85 out of 100  
   **Answer:** 70 out of 100. *Why:* 35 out of 50 is 35 divided by 50, which is 0.7, or 70 out of 100.
7. (sort) Sort each report as sure or less sure.  
   **Answer:** All 50 runs send the cyclone to one coast → Sure; The runs split between two coasts → Less sure; 25 of 50 runs show rain → Less sure; 49 of 50 runs show no rain → Sure. *Why:* Runs that agree show a steady answer. Runs that split show that the start matters.
8. (mcq) A forecaster gave 30 out of 100 on 20 days, and it rained on 6 days. What does it show?  
   Options: She gave chances that were too low / Her chances look reliable, since 30 per cent of 20 is 6 / She gave chances that were too high / She must have forecast wrongly  
   **Answer:** Her chances look reliable, since 30 per cent of 20 is 6. *Why:* 30 per cent of 20 days is 6 days. The result matches her chance, so her numbers look reliable.
9. (mcq) Five days each had a 20 out of 100 rain chance. It rained on none. What does that show?  
   Options: Her chances were certainly too high / Her chances were certainly too low / Forecasts can never be checked / Too few days: this happens a third of the time  
   **Answer:** Too few days: this happens a third of the time. *Why:* The chance of 5 dry days, each at 80 out of 100, is 0.8 multiplied 5 times, about 0.33. That is not rare.
10. (order) Put these in order from forecast furthest ahead to forecast least far ahead.  
   **Answer:** ['Whether this season is wetter than usual', 'Whether a cyclone crosses the coast next week', 'Whether rain falls on your street at 3 pm in ten days']. *Why:* Slow, large patterns last longest. Small quick showers are lost in hours or days.
11. (write) Explain why a forecaster can say a lot about a whole season, but little about one day in it.  
   **Answer:** A good answer says that different things change at different speeds. The ocean holds heat for months, so its patterns can be followed. The detail of single days is lost in about two weeks, because small errors grow.. *Why:* The same fact explains both limits: slow things stay predictable and quick things do not.
12. (draw) Draw a grid of boxes over a map, and show one box passing its numbers on to the box beside it.  
   **Answer:** A map with a grid of squares and an arrow from one square to the next. The first square holds numbers for temperature, pressure, humidity and wind.. *Why:* In a model, each box works out its change using the numbers of its neighbours, then the whole sky is moved a few minutes on.
13. (perspective) Is tomorrow's weather already decided?  
   **Answer:** Answers vary. No view is marked right. A strong answer separates 'decided' from 'knowable'. It says what could be tested, such as whether runs from exactly the same start always give the same forecast.. *Why:* This is a question about what 'decided' means. Both views fit the known facts about exact rules and unmeasurable starts.
14. (mcq) A model with 10 kilometre boxes forecasts a narrow ridge of hills badly. Why?  
   Options: The ridge is narrower than a box, so it is smoothed out / The ridge is too high for the model / Hills do not affect the weather / The computer is too fast  
   **Answer:** The ridge is narrower than a box, so it is smoothed out. *Why:* A feature smaller than a box is lost inside one number. This is the second cause of a wrong forecast.
15. (truefalse) A forecast for the whole monsoon season is less sure than tomorrow's forecast, and it still helps farmers.  
   **Answer:** True. *Why:* True. It gives a chance of a wetter or drier season, which is useful for planning even though it cannot say what any one day will do.
### Faulty scores and open questions (challenge) (challenge, 15 questions)
1. (mcq) Ten days each had a '10 out of 100' rain chance. It rained on 4 days. What is the best reading?  
   Options: The chances were exactly right / Probably too low: 4 wet days is rare / Ten days can never tell us anything / She must have been told the answer  
   **Answer:** Probably too low: 4 wet days is rare. *Why:* At 10 out of 100, about 1 wet day in 10 is expected. Four or more happens about 1 time in 80 (about 1.3 per cent), so the chances were probably too low.
2. (truefalse) If computers become fast enough, daily weather could be forecast a year ahead.  
   **Answer:** False. *Why:* False. The limit comes from errors growing, and a faster computer does not remove that.
3. (count) An error starts at 0.25 degrees and doubles every day. After how many days is it first more than 4 degrees?  
   **Answer:** 5. *Why:* 0.25, 0.5, 1, 2, 4, then 8 on day 5. It equals 4 on day 4 and passes 4 on day 5.
4. (mcq) Why do forecasters change each ensemble run by amounts as small as the measuring errors?  
   Options: To confuse the computer / To make the runs agree / To save time / To see how much those unavoidable errors could matter  
   **Answer:** To see how much those unavoidable errors could matter. *Why:* No start is exact. By changing it a little in each run, forecasters see how far the answer could go.
5. (write) A cyclone map shows a cone that gets wider further from today. What does the widening show?  
   **Answer:** The runs spread out the further ahead they go, because small errors grow. So the forecaster is less sure about the place of the cyclone far ahead.. *Why:* A wider cone is an honest picture of growing uncertainty, not of a bigger storm.
6. (mcq) Which cause of wrong forecasts would stay even with a perfect model and perfect computers?  
   Options: Errors growing from the tiny uncertainty at the start / Gaps over the ocean / Boxes that are too wide / Faulty instruments  
   **Answer:** Errors growing from the tiny uncertainty at the start. *Why:* Better instruments and bigger computers can reduce the first two causes. Nothing removes the third: nobody can measure the start exactly.
7. (match) Match each problem with the fix that suits it.  
   **Answer:** gaps over the open sea → more buoys and satellites; boxes too wide to see a thunderstorm → smaller boxes and faster computers; no start can be exact → ensemble runs and chances. *Why:* Each cause has its own remedy. The last cause cannot be removed, so forecasters live with it by giving chances.
8. (fill) Among all the days given a 70 out of 100 chance, rain should fall on about ____ in every 100.  
   **Answer:** ['70', 'seventy']. *Why:* That is what reliable means: the chance matches how often it happens.
9. (sort) Sort each statement as solid or still debated.  
   **Answer:** Small errors grow in the air → Solid; Two weeks is a hard wall for daily weather → Still debated; Ensembles show how sure to be → Solid; Programs trained on old maps will replace physics models → Still debated. *Why:* The growth of errors is measured and agreed. How far ahead the wall lies, and what learning programs can do, are still being studied.
10. (write) Give one reason a farmer might prefer a seasonal outlook even though it is less sure than tomorrow's forecast.  
   **Answer:** A farmer plans the crop and seed months ahead, so a chance of a wetter or drier season matches the decision. A day-by-day forecast cannot be made that far ahead.. *Why:* A forecast is useful when it fits the question being asked, even if it is less sure.
11. (draw) Draw a graph: quoted chance across, how often it happened up. Draw the line for a reliable forecaster.  
   **Answer:** A graph whose axes both run from 0 to 100, with a straight line from the bottom left corner to the top right corner.. *Why:* For a reliable forecaster, the 30 out of 100 days are wet about 30 times, and the 80 out of 100 days about 80 times. So the points lie on a diagonal.
12. (perspective) A program learned from forty years of weather maps. Should a weather office trust it in a record cyclone?  
   **Answer:** Answers vary. No view is marked right. A strong answer suggests scoring both kinds over many storms, including rare ones, and running them side by side.. *Why:* Both views are real, and the question is still open. Evidence over many cases is the only fair way.
13. (mcq) A weather office halves the width of its boxes, from 10 to 5 kilometres. How many boxes does one layer then need?  
   Options: Twice as many / The same number / Four times as many / Half as many  
   **Answer:** Four times as many. *Why:* Each box is twice as long and twice as wide, so four small boxes fit in one old box. The work grows even more, since time steps also shrink.
14. (odd) Which is the odd one out, and why? Chaos, butterfly effect, ensemble, rolling a fair die.  
   **Answer:** Rolling a fair die. The other three belong to exact rules where a tiny start difference grows. A fair die has real chance.. *Why:* Chaos is about exact rules that cannot be followed far, and is different from real chance.
15. (truefalse) A model with no chance in it, started twice from exactly the same numbers, gives the same forecast twice.  
   **Answer:** True. *Why:* True. The rules are exact, so the same start always gives the same result. Only a different start gives a different forecast.

## Videos
- **Preparing and Launching a Weather Balloon** (National Weather Service, 2 min) id `dLpyTodmfg8`: To see how a weather balloon carries instruments up into the air to measure the weather. *Check:* Found by search: "Preparing and Launching a Weather Balloon" by National Weather Service, 2 minutes, 12 seconds. Judged by title, channel and length; the description was not read.
- **Weather 101: Forecasting And Supercomputers** (CBS TEXAS, 2 min) id `SsJmhSHPe40`: To see that forecasts come from large computers using data from many places. *Check:* Found by search: "Weather 101: Forecasting And Supercomputers" by CBS TEXAS, 2 minutes, 8 seconds. Judged by title, channel and length; the description was not read.
- **How are Cyclones formed | Hurricanes and Cyclones** (Curious DNA, 6 min) id `FxF8fPdtGao`: To see how warm sea water builds a cyclone, the storm that forecasts warn about. *Check:* Found by search: "How are Cyclones formed | Hurricanes and Cyclones" by Curious DNA, 5 minutes, 37 seconds. Judged by title, channel and length; the description was not read.

## Quiz
1. (mcq) A forecaster needs the wind and temperature 20 kilometres above a city. Which tool reads that high up?  
   Options: A weather station on the roof of the weather office / A buoy anchored in a nearby sea / A weather balloon carrying a radiosonde / A rain gauge in a village  
   **Answer:** A weather balloon carrying a radiosonde. *Why:* A balloon lifts instruments through the sky and sends readings by radio. A station, a buoy and a rain gauge sit near the ground or sea.
2. (mcq) A cyclone is forming far out at sea, where no ship sails. Which tool shows the whole cloud from above?  
   Options: A weather satellite / A land weather station / A rain gauge in a village / A farmer's wind vane  
   **Answer:** A weather satellite. *Why:* A satellite looks down on the whole sea at once. Land stations and gauges only read the place where they stand.
3. (mcq) Why do forecasters want all the readings taken at the same moment?  
   Options: Instruments only work at midnight and noon / Readings from one hour are always more correct / A model cannot use more than one number / Air moves, so readings from different times give a mixed-up picture  
   **Answer:** Air moves, so readings from different times give a mixed-up picture. *Why:* A snapshot is like one photograph. Readings taken at different times show the air in different places and would not fit together.
4. (mcq) A model has boxes 10 kilometres wide. A thunderstorm cloud is 3 kilometres wide. What follows?  
   Options: The model draws the cloud exactly / It cannot see the cloud well, so it uses rough rules / The model ignores all clouds / The forecast is perfect for that day  
   **Answer:** It cannot see the cloud well, so it uses rough rules. *Why:* A feature smaller than a box is hidden inside one number. The model has to guess what such clouds do, which is one cause of a wrong forecast.
5. (mcq) Why does a model need thousands of short jumps to forecast ten days ahead?  
   Options: Each step is a different weather office / Computers can only count to a few minutes / Ten days is too short for a model / Each step covers a few minutes, and the next starts from it  
   **Answer:** Each step covers a few minutes, and the next starts from it. *Why:* The laws of motion and heat are used to move every box ahead a few minutes. The result of each step becomes the start of the next.
6. (mcq) Why are new readings blended with the model's own last forecast, and not put in raw?  
   Options: Raw readings have gaps and errors, so the boxes would not fit / The model prefers its own numbers to real ones / Raw readings are always too high / It saves paper  
   **Answer:** Raw readings have gaps and errors, so the boxes would not fit. *Why:* Wind blowing into a box with no way out makes nonsense. Blending gives a start that fits together and is trusted by how good each reading is.
7. (mcq) Two runs of a model with no chance in it start a tiny rounding apart. A week on, they differ. Why?  
   Options: Real chance decided the weather / The computer made a mistake in one run / The rules are exact, and a small difference grows step by step / Rounding always gives wrong answers  
   **Answer:** The rules are exact, and a small difference grows step by step. *Why:* This is chaos. The same start would give the same forecast every time, but a tiny difference at the start can grow into a big one.
8. (mcq) Better satellites and balloons are added. Which cause of wrong forecasts do they help most?  
   Options: Growing errors, which they remove completely / The start: gaps and faulty readings / Smaller boxes in the model / The speed of the computer  
   **Answer:** The start: gaps and faulty readings. *Why:* More and better readings improve the starting picture. They cannot remove the growth of errors, and they do not change the boxes.
9. (truefalse) If the weather follows exact rules, a perfect computer could forecast the daily weather a year ahead.  
   **Answer:** False. *Why:* False. Nobody can measure the start to every last decimal, and tiny errors grow. So even a perfect model fails after about two weeks.
10. (mcq) Out of 40 runs of one model, 36 send a cyclone to the same coast. What can the forecaster say?  
   Options: The 4 runs are the true ones / She must wait until all 40 agree / She should warn the other coast instead / She can warn that coast with good confidence  
   **Answer:** She can warn that coast with good confidence. *Why:* Most runs agree, so small errors did not change the track much. A few runs elsewhere still show some doubt, so she keeps watching.
11. (mcq) Runs fan out, half towards Odisha and half towards Andhra Pradesh. What is the honest message?  
   Options: Choose the coast with the nicer weather / Wait for one run to prove right / Either coast could be hit, so warn both and update often / The forecast is useless  
   **Answer:** Either coast could be hit, so warn both and update often. *Why:* The spread is information. It tells people how unsure the best forecast is, so they can prepare in both places.
12. (mcq) A forecaster gave '20 out of 100' for rain on 50 days. It rained on 10 of them. What does this suggest?  
   Options: Her chances were too high / Reliable: 20 out of 100 of 50 days is 10 / One day tells us nothing, so no judgement is possible / Her chances were too low  
   **Answer:** Reliable: 20 out of 100 of 50 days is 10. *Why:* 20 per cent of 50 is 10, and 10 days were wet. A reliable forecaster is judged over many days of the same chance.
13. (mcq) A forecaster said '90 out of 100' for rain. It stayed dry. Was she surely wrong?  
   Options: Yes, because dry means wrong / No, because forecasts are never checked / Yes, because she should have said 100 / No. One day cannot tell. Check all her 90 out of 100 days  
   **Answer:** No. One day cannot tell. Check all her 90 out of 100 days. *Why:* A forecast of 90 out of 100 is expected to be dry about 1 day in 10. Only many such days show whether her numbers are honest.
14. (mcq) Which is easiest to forecast months ahead?  
   Options: Whether this year's monsoon will be wetter than usual / Which street gets a shower on 14 July / The exact minute a storm starts next month / Whether a particular cloud forms at noon  
   **Answer:** Whether this year's monsoon will be wetter than usual. *Why:* Big, slow patterns such as a whole season can be forecast as an average. Small, quick things lose their detail within hours or days.
15. (mcq) Why can the ocean help forecasters look months ahead?  
   Options: It never changes at all / It forecasts for the air / It holds heat for months, so it changes slowly / Its waves are faster than air  
   **Answer:** It holds heat for months, so it changes slowly. *Why:* Warm or cool patches in the sea last for months and change the weather above them, so they carry a kind of memory.
16. (mcq) Humidity is one of the four numbers that describe the air. What does it tell you?  
   Options: How hard the air above pushes on the ground / How much water vapour is in the air / How fast the air is moving / How hot or cold the air is  
   **Answer:** How much water vapour is in the air. *Why:* Humidity is the amount of water vapour, the invisible gas form of water, in the air. Pressure, wind and temperature are the other three numbers.

## Applications
- The coasts of Odisha, Andhra Pradesh and Tamil Nadu get cyclone warnings days ahead. The forecast cone and the runs that make it are what a district official reads when deciding whether to move people to shelters.
- A fisher in a coastal village hears a wave and wind warning by phone or loudspeaker and decides whether to sail. A forecast with a chance on it helps the boat owner weigh a lost day against a risk at sea.
- A farmer in Tamil Nadu gets a district forecast for the next five days by phone and chooses the day to sow, spray or harvest. A five-day forecast is surer than a ten-day one, so the farmer plans small steps first.
- An airline uses forecasts of the wind high up to choose a route and save fuel. A plane flying east can pick a path with a tailwind, and one flying west avoids the strongest headwind.
- A cricket ground's crew decides when to bring out the covers by watching radar rain echoes for the next hour. A radar can show a heavy shower before it arrives, and a short-range forecast is surer than one for next week.
- A power company forecasts the next day's heat to know how many fans and coolers will be running. It also forecasts how much sun will fall on solar panels. A forecast that is a little wrong is still much better than none.

## Spotted around us
- Open a weather app and look at tomorrow's rain. Find the number with a percentage and say what 'out of 100' means. Notice how the chance changes between morning and evening.
- Watch the evening sky from a window. Notice whether the clouds are moving and which way. Say what you would forecast for the next hour.
- Look at a newspaper's weather map. Find a city where no temperature is printed. Notice how the map leaves gaps.
- On a news report about a cyclone, look for a map with a cone. Notice that the cone gets wider far from today.
- On a clear night, look at the sky and try to count how many of the lights are planes. Satellites, planes and stars look different. Notice how a moving light crosses the sky without blinking. Do this from a terrace or window with a grown-up.
- Look at a flag or ribbon tied to a tall pole or chimney. Notice the wind direction at the top and compare it with the wind at your own height.

## Open questions
- **How far ahead can the details of the weather be forecast, even with perfect instruments?** Lorenz estimated about two weeks. The limit depends on the kind of weather, and new methods may move it for some things. Nobody has proved where it lies.
- **Can a computer program trained only on past weather forecast a kind of storm it has never met?** AI weather models are new and have been tested on only a few years of real events. How they behave in new extremes is not yet known.
- **Is the weather exact in the smallest parts, or does it have real chance?** Physics describes the smallest things in terms of chances. It is not agreed whether that chance changes weather in any way that chaos does not already explain.
- **How can forecasts for the tropics, where storms grow from small patches of heat, be made as good as those for cooler lands?** Tropical storms depend on small cloud processes that models cannot see in 10 kilometre boxes. Smaller boxes need computers that do not yet exist at the needed speed.

## Questions to ask kids
- What would you forecast for the sky at 5 this evening, and how sure are you out of 10?
- If the forecast says 70 out of 100 for rain, would you carry an umbrella? What would make you change your mind?
- Who do you know who reads the sky or the wind to plan their day? What do they look for?
- If you could know the weather three weeks ahead, who would want to know it first, and why?

## Jokes
- Why did the forecaster carry both a sunhat and an umbrella? *She said 50 out of 100, and she believes in both.*
- What is a forecaster's favourite number? *Seventy. It is a sure maybe.*
- Why did the weather balloon go to school? *To get a higher education.*
- What do you call a forecast of 100 out of 100 rain in Cherrapunji? *A good guess.*
- Why did the forecaster take a ladder to work? *She wanted to check the high pressure.*
- How does a forecaster pay for her coffee? *With a chance of change.*
- Who did the weather office blame for the surprise shower in Madurai? *Nobody. Too many butterflies were flapping to pick just one.*
- What does a forecaster answer when you ask about the weather next month? *Ask me again in two weeks.*
- What do you call fifty model runs that all agree on rain? *A downpour of agreement.*

## Connected maths
- A forecast error of 0.5 degrees doubles every day. After how many whole days is it more than 10 degrees? **5 days. The error goes 0.5, 1, 2, 4, 8, then 16.**. After 1 day it is 1, after 2 days 2, after 3 days 4, after 4 days 8, and after 5 days 16. So 16 is the first value over 10, and it comes after 5 days. (queues `math.multiplication.scaling.L4`)
- A model has boxes 10 kilometres wide. The Earth's surface is about 510 million square kilometres. How many boxes cover one layer, and how many across 100 layers? **5.1 million boxes in one layer, and 510 million across 100 layers.**. One box covers 10 times 10, which is 100 square kilometres. So 510 million square kilometres hold 5.1 million boxes. Times 100 layers is 510 million. (queues `math.number-sense.place-value.L5`)
- A weather balloon climbs at 5 metres each second. How many minutes does it take to reach 30 kilometres? **100 minutes.**. 30 kilometres is 30,000 metres. 30,000 divided by 5 is 6,000 seconds. 6,000 divided by 60 is 100 minutes. (queues `math.fractions.ratio-and-proportion.L5`)
- A rain gauge opening is 8 centimetres wide. How many millilitres make a 2 millimetre shower on it? Use 3.14 for pi. **About 10 millilitres.**. The radius is 4 centimetres. The area is 3.14 times 4 times 4, about 50 square centimetres. The depth is 0.2 centimetres. So the volume is 50 times 0.2, about 10 millilitres. (queues `math.area-perimeter.area.L5`)

## Song
Which Way Does the Wind Go? (sci.weather.L5): Topic-level song

## Links

## Things to buy
- [Marbles, a small bag of 10](https://www.amazon.in/s?k=marbles+glass+10) (material): For the marble in the Forks Test. A bag costs about ₹20 to ₹60 at a toy shop. Used in e1. Instead, roll a ball of clay until smooth and dry it for a day, or use a round steel bearing ball. Keep marbles away from children under 5.
- [Modelling clay or reusable adhesive putty](https://www.amazon.in/s?k=modelling+clay+set) (material): To stick the round blocks to the tray. Costs about ₹30 to ₹80. Used in e1. Instead, use a small ball of atta dough, or a little masking tape rolled into a ring.
- [Masking tape, one roll](https://www.amazon.in/s?k=masking+tape+roll) (material): To mark the start line and the bins on the tray. A roll costs about ₹30 to ₹60. Used in e1. Instead, use strips of paper held with a little glue or rubber bands, or draw the lines on a sheet laid under the tray.
- [A small measuring jug or dosing cup marked in millilitres](https://www.amazon.in/s?k=measuring+cup+ml+small) (material): To measure the 10 millilitre shower in the rain gauge challenge. Costs about ₹50 to ₹150. Used in ch1. Instead, use a medicine cup from a syrup bottle, or a spoon (a teaspoon is about 5 millilitres, a tablespoon about 15).
- [A small plastic funnel](https://www.amazon.in/s?k=small+plastic+funnel) (material): For the funnel gauge in the rain gauge challenge. Costs about ₹20 to ₹50. Used in ch1. Instead, cut the top off a plastic bottle and turn it upside down in the bottle neck. A grown-up should do the cutting.
- [Printing the game cards (about 2 pages, ₹3 to ₹10 a page at any print shop)]() (print): Game g1 needs 12 cards and a score sheet. The backs hold the answers, so print them two-sided or write them by hand. Used in g1. Instead, copy the situations by hand on 12 slips of paper and write the call on the back of each.

## Warm-up
- Name the four numbers that describe the air at one place. → Temperature, air pressure, humidity and wind.
- What does a weather balloon carry up? → A small box of instruments called a radiosonde.
- Which satellite stays over one place: the geostationary or the polar one? → The geostationary one, high above the Equator.
- What does a weather radar send out and listen for? → Radio waves, and the echo from raindrops.
- What is a grid of boxes in a weather model? → A pattern of equal boxes laid over the sky, each with its own numbers.
- What is an ensemble? → A set of forecasts made by one model from slightly different starts.
- About how far ahead can the detail of daily weather be forecast, even with perfect tools? → About two weeks, as a rough limit.

## Plan
- Start options: e1, story, big_questions, cards, g1, a1
- Default order: intro → e1 → summary → terms → explanations → story → a1 → a2 → g1 → how_we_found_out → agreed → challenging → ch1 → big_questions → open_questions → roots → quiz → p1 → ws-core → ws-stretch → ws-challenge
- Core: e1, a1, g1

## Sources
- DeepKids founder's rules on depth, many views, living beings and oneness (restated 9 December 2026).
- Founder's notes and the Combined lessons on this topic.
- Lorenz, E. N. (1963). Deterministic nonperiodic flow. Journal of the Atmospheric Sciences 20, 130 to 141.
- Richardson, L. F. (1922). Weather Prediction by Numerical Process. Cambridge University Press.
- Charney, J., Fjörtoft, R. and von Neumann, J. (1950). Numerical integration of the barotropic vorticity equation. Tellus 2, 237 to 254.
- Bauer, P., Thorpe, A. and Brunet, G. (2015). The quiet revolution of numerical weather prediction. Nature 525, 47 to 55.
- Lam, R. and others (2023). Learning skillful medium-range global weather forecasting (GraphCast). Science 382, 1416 to 1421.
- India Meteorological Department and the Indian Institute of Tropical Meteorology, public descriptions of their observing networks and models.
