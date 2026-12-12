# Forecasting the weather: satellites, balloons, computer models and why forecasts go wrong
`sci.weather.forecasting.L5`

**Summary.** A weather office says rain is likely on Thursday, and Thursday stays dry. Did someone make a mistake? In this lesson you follow a forecast from four numbers about the air to a computer that works out the sky box by box. You find out why even a perfect computer could not see the day-to-day weather beyond about two weeks. Then you learn how forecasters turn that limit into a number that says how sure they are.

**Intro.** *Roll a marble down a tilted tray with a few round blocks in the way. Now roll it again from a spot only a finger-width away. Does it end up in the same place?* Often it does not, and nothing was added to the second roll. Each block made the small gap between the two paths a little bigger. The air behaves in a similar way. Tomorrow's weather is worked out from today's readings of the air, and no reading is ever perfectly exact. A tiny error in the readings can grow into a big error in the forecast. Today you will find out which readings a forecast needs and where they come from. You will see how a computer turns them into a forecast. You will also see why a careful forecaster says how sure she is, as well as what she expects.

## Learning outcomes
0. You will be able to name the four numbers that describe the air at a place, and say what humidity and air pressure are.
1. You will be able to say how stations, weather balloons, satellites and radar measure the air, and where the gaps are.
2. You will be able to explain how a weather model cuts the sky into boxes and works out the next days.
3. You will be able to explain why even a perfect model goes wrong after about two weeks, and why chaos is not the same as chance.
4. You will find out what an ensemble is, and how the spread of its runs becomes a chance such as 70 out of 100.
5. You will be able to judge a chance forecast fairly, by counting over many days.
6. You will find out why a whole season can be forecast months ahead when a single day cannot.
7. You will be able to say what the green, yellow, orange and red warnings mean, and compare instrument forecasts with the reading of signs.

## Terms
- **Weather**: What the air is doing at a place at one time. *e.g.* Hot, dry and breezy in Jaisalmer this afternoon.
- **Temperature**: How hot or cold the air is, measured in degrees Celsius. *e.g.* A thermometer in the shade reads 34 degrees in Madurai.
- **Wind**: Air that is moving, described by its speed and the direction it comes from. *e.g.* A sea breeze in Chennai comes from the east, so it is an easterly wind.
- **Anemometer**: A pole with spinning cups that turn faster as the wind gets stronger. *e.g.* An anemometer on a school roof spins fast before a storm.
- **Water vapour**: Water as a gas, which you cannot see. *e.g.* Wet clothes on a line dry because their water goes into the air as vapour.
- **Humidity**: How much water vapour the air holds, as a share out of 100 of the most it could hold. *e.g.* A sticky afternoon in Kochi has humidity above 80 out of 100.
- **Air pressure**: How hard the air presses on a surface, because of the weight of all the air above. *e.g.* A falling pressure reading often comes before rain.
- **Barometer**: An instrument that measures air pressure. *e.g.* A falling barometer often means cloud and rain are coming.
- **Hectopascal**: The unit in which air pressure is measured. At sea level the air reads about 1,013. *e.g.* A cyclone's centre can read below 950 hectopascals.
- **Swell**: The long, slow waves that roll across the sea. *e.g.* Fishing families on the Coromandel coast read the swell before they launch a boat.
- **Panchangam**: A yearly almanac of dates, which in many places also prints a rain forecast for the year. *e.g.* Weather offices do not use a panchangam's rain forecast, because nobody has shown, by keeping score, that it beats chance.
- **Forecast**: A statement of what the weather will probably be, worked out from readings taken now. *e.g.* A phone app says rain is likely at four in the afternoon.
- **Snapshot**: A set of readings taken at many places at the same moment. *e.g.* India's weather office reads its stations at fixed hours, so Chennai and Delhi describe the same moment.
- **Weather station**: A place with instruments that read the air near the ground. *e.g.* An automatic station on a farm sends a reading every few minutes.
- **Buoy**: A floating instrument that reads the sea and the air just above it. *e.g.* Buoys in the Indian Ocean send their readings to a satellite.
- **Weather balloon**: A big balloon filled with a light gas, which lifts a box of instruments high into the sky. *e.g.* A balloon let go from a weather office rises for about 100 minutes.
- **Radiosonde**: The small box of instruments under a weather balloon, which sends its readings to the ground by radio. *e.g.* A radiosonde that lands in a field has a label asking the finder to ring the weather office.
- **Satellite**: A spacecraft that goes round the Earth. *e.g.* INSAT satellites send cloud pictures of the Indian Ocean.
- **Geostationary satellite**: A satellite high above the Equator that goes round as fast as the Earth turns, so it stays over one place. *e.g.* It sends a new cloud picture of the same large part of the world every 15 to 30 minutes.
- **Polar satellite**: A satellite that flies low over both poles, so the Earth turns beneath it and it sees every place. *e.g.* A polar satellite sees more detail than a geostationary one, but only a few times a day.
- **Radio wave**: An invisible wave that carries signals through air and space. *e.g.* Radio waves bring a radiosonde's readings down to the ground, and a song to an FM radio.
- **Radar**: A machine that sends out radio waves and listens for the echo from raindrops. *e.g.* A radar on the coast shows where a cyclone's rain is and how heavy it is.
- **Echo**: A wave that bounces back from what it hits. *e.g.* Raindrops send a little of a radar's radio waves back as an echo.
- **Doppler radar**: A radar that also notices a small change in the echo, which shows if raindrops move towards it or away. *e.g.* A Doppler radar can show how fast the wind blows inside a storm.
- **Weather model**: A computer program that works out how the air will change, using the laws of motion and heat. *e.g.* India runs its own models at weather centres in Pune and Noida.
- **Grid**: A pattern of equal boxes laid over a map or the sky. *e.g.* A weather model's grid has boxes about 10 kilometres wide.
- **Data assimilation**: The job that blends new readings with the model's own last forecast, to make the best starting picture. *e.g.* A faulty station's reading is trusted less when it is blended in.
- **Chaos**: When exact rules give results that a very small difference at the start can change a great deal. *e.g.* Two marbles started a finger-width apart can end far apart after three forks.
- **Butterfly effect**: The idea that a tiny change can grow into a big one later. *e.g.* A pencil balanced on its point falls whichever way the smallest push says.
- **Ensemble**: A set of forecasts made by one model, each from a slightly different start. *e.g.* Fifty runs are made, and 35 of them show rain on Thursday.
- **Reliable forecast**: A forecast whose chances come true about as often as it says, over many days. *e.g.* On days given 30 out of 100, it should rain on about 3 days in every 10.
- **Cyclone**: A huge spinning storm over warm sea, with strong wind and heavy rain. *e.g.* The coasts of Odisha and Tamil Nadu get cyclone warnings days ahead.
- **Tropics**: The warm belt of the Earth on both sides of the Equator. *e.g.* Storms in the tropics grow from small patches of heat and moisture.
- **Seasonal forecast**: A forecast of whether a coming season will be wetter, drier, hotter or cooler than usual. *e.g.* India's weather office gives a first monsoon forecast in April.
- **El Niño**: A wide stretch of the Pacific Ocean turning warmer than usual, which often goes with a weaker monsoon. *e.g.* In an El Niño year, forecasters watch the monsoon closely.
- **Atom**: One of the tiny building blocks that everything is made of. *e.g.* A drop of water is made of a huge number of atoms.
- **Warning**: A forecast turned into advice, in four colours: green, yellow, orange and red. *e.g.* An orange warning for heavy rain asks a district to get ready.
- **Nowcasting**: Forecasting the next few hours straight from radar and satellite pictures. *e.g.* Nowcasting warns of a thunderstorm an hour before it arrives.
- **AI weather model**: A computer program trained on years of past weather, which forecasts from the patterns it has learned. *e.g.* An AI weather model can make a 10-day forecast in about a minute.

## Explanations
### Four numbers describe the air at one place: temperature, wind, humidity and pressure · *defined*
**Definition:** Weather is what the air is doing at a place at one time. Four measurements describe it: temperature, wind, humidity and air pressure.

Step outside and you can already tell two things about the air. You can tell how hot it is, and how hard it is blowing. Temperature is how hot or cold the air is, measured in degrees Celsius with a thermometer. Wind is moving air. A forecaster notes its speed and the direction it comes from, so a sea breeze in Chennai is an easterly wind. Two more things are harder to sense. Humidity is the amount of water hidden in the air. Air pressure is how hard the air presses on everything. These four numbers are where every forecast begins. The next two cards explain humidity and pressure, because they are the two that most often warn of rain.
- e.g. A weather line for Madurai might read: 34 degrees Celsius, wind from the south-west at 12 kilometres an hour, humidity 60 out of 100, pressure 1,008.
- e.g. A thermometer for the air is kept in the shade, about a grown-up's shoulder height above the ground. In sunlight the thermometer itself heats up and reads too high.
- e.g. A wind vane points to where the wind comes from. Spinning cups on a pole, called an anemometer, turn faster as the wind gets stronger.
### Humidity is the amount of invisible water in the air · *defined*
**Definition:** Water vapour is water as a gas, which you cannot see. Humidity is how much water vapour the air holds. Relative humidity compares that amount with the most the air could hold at its temperature.

Wet clothes on a line dry, and the water does not vanish. The water has gone into the air as water vapour, a gas you cannot see. Air always has some of this vapour, sometimes a little and sometimes a lot. Air can hold only so much. Hot air can hold more than cold air. Forecasters give humidity as a share out of 100. At 50 the air holds half of what it could. At 100 the air is full, and any more vapour turns into tiny drops. That is how fog, dew and cloud form. So high humidity means the air is close to making cloud. Rising humidity before the monsoon is one of the plainest signs that rain is near.
- e.g. In Kochi in July the humidity is often above 80 out of 100. Sweat dries slowly, so the day feels sticky.
- e.g. In Jaisalmer in May the humidity can be below 20 out of 100. Clothes dry in under an hour.
- e.g. A cold steel tumbler of buttermilk gets wet on the outside. The air touching the tumbler cools, can hold less vapour, and leaves the extra as drops.
### Air pressure is the push of all the air above you · *defined*
**Definition:** Air has weight. Air pressure is how hard the air presses on a surface, because of the weight of all the air above. It is measured with a barometer, in units called hectopascals.

Air feels like nothing, yet air has weight. Above you is a column of air many kilometres tall. At sea level that column presses on every square centimetre with about the weight of a one-kilogram bag of rice. You are not crushed, because the air inside your body pushes back equally. A barometer measures this push. At sea level it reads about 1,013 hectopascals, and the reading changes a little from day to day. Where air is rising, the pressure at the ground falls. Rising air cools and makes cloud. So a falling barometer often means cloud and rain are coming. A steady or rising barometer usually means clear weather.
- e.g. Go up a hill by bus to Ooty or Munnar and your ears may pop. There is less air above you, so the pressure is lower.
- e.g. In the centre of a strong cyclone in the Bay of Bengal the pressure can fall below 950 hectopascals.
- e.g. The Italian scientist Evangelista Torricelli made the first barometer in 1643 CE, from a glass tube of mercury.
### People forecast from signs long before instruments, and many still do · *debated*
**Definition:** Traditional forecasting reads signs in the sky, the wind, the sea and other living beings. Instrument forecasting reads numbers. Both look for change in the air.

A falling barometer is a sign. People have read signs of the same kind for thousands of years, without instruments. Fishing families on the coasts of Tamil Nadu and Kerala read the sea before they launch a boat. They look at its colour, at the long slow waves called swell, and at the direction of the wind. Farmers in many states watch the western sky, a ring round the Moon, and the days when ants carry their eggs uphill. Some signs have a clear cause. A ring round the Moon is light bent by thin, high ice cloud, which often arrives a day before rain. Other signs have never been tested by counting. A sign is worth as much as its score over many days.
- e.g. Ask an older neighbour for one weather saying, if you know someone who has one. Write it down and test it for a month.
- e.g. North Indian farmers have passed on rhyming weather sayings for centuries. Many are linked with the names Ghagh and Bhaddari.
- e.g. Many panchangams, the yearly almanacs, print a rain forecast for the year. Weather offices do not use them, because nobody has shown by keeping score that they beat chance.
- **Fishing communities of the Coromandel and Malabar coasts:** Signs in the sea and wind, learned over generations at one place, warn of a rough day a few hours ahead. Some scientists who have worked with these communities report that many of their signs are sound.
- **Weather scientists:** Signs work for a few hours to a day at one place. They cannot see a cyclone that is still 1,000 kilometres out at sea.
- **Researchers who compare the two:** The fair test is the same for both: write the forecast down first, then keep score over many days.
### A forecast starts with a snapshot: the four numbers from many places at one moment · *defined*
**Definition:** A weather snapshot is a set of readings of temperature, wind, humidity and pressure taken at many places at the same moment.

Signs and instruments at your own home tell you about the air above your home. But the air that will rain on you tomorrow is somewhere else today. Monsoon air over Kerala this morning may be over Karnataka by tomorrow. So forecasters collect the four numbers from thousands of places. All the readings are taken at the same agreed moments. These are set by the clock of Greenwich in London, which the world uses to set its time. Two of them are midnight and noon there. Midnight there is 5.30 in the morning in India. Put on a map, readings from one moment make a single picture of the whole sky. Readings from different times would be like joining photographs of a cricket match taken minutes apart.
- e.g. A reading from Chennai and a reading from Delhi at 5.30 in the morning describe the same moment, so they can go on one map.
- e.g. India's weather office, the India Meteorological Department, was set up in 1875 CE. One reason was a cyclone that struck Kolkata in 1864 CE with almost no warning.
### Stations, ships and buoys measure near the ground, and they leave big gaps · *defined*
**Definition:** A weather station is a set of instruments that reads the air near the ground. Ships and anchored floats called buoys do the same at sea.

Most readings of the snapshot come from weather stations. They stand at airports, farms, schools and hilltops. Many are automatic and send a reading every few minutes with nobody there. At sea, ships and floating buoys report. Still the Earth is large. About seven-tenths of its surface is ocean, and ships keep to a few busy routes. Mountains, deserts, forests and the poles have few stations. Where nobody measures, the map has a blank. A blank a few hundred kilometres wide over the Bay of Bengal can hide the start of a storm. Stations are also useful only if every instrument reads true, in every place, in the same way.
- e.g. Anna Mani, a physicist from Kerala, joined India's weather office in 1948 CE. Her team settled the designs of nearly a hundred kinds of weather instrument and began making them, so that India could make its own.
- e.g. Buoys anchored in the Bay of Bengal and the Arabian Sea are looked after by the National Institute of Ocean Technology in Chennai.
- e.g. Merchant ships send weather readings as they sail, though they are not weather ships.
### Weather balloons measure the air high above the ground · *defined*
**Definition:** A radiosonde is a small box of instruments carried up by a weather balloon. It measures temperature, humidity and pressure as it climbs and sends them down by radio.

Stations read the air at the ground. Rain is made much higher up. So forecasters send instruments up. A weather balloon filled with a light gas lifts a small box at about 5 metres each second. The box measures temperature, humidity and pressure all the way and radios them down. It also reports where it is, so forecasters can work out the wind that carried it. The air gets thinner with height, so the balloon swells. At about 30 kilometres up the balloon bursts, and a small parachute brings the box down. Balloons go up from several hundred places in the world, usually twice a day. Each gives one line of readings from the ground to far above the clouds.
- e.g. At 5 metres each second a balloon climbs 30 kilometres in 6,000 seconds, which is 100 minutes.
- e.g. A box sometimes lands in a field and is found by a farmer. It is small, light and carries a label saying what it is.
- e.g. Balloons showed that the air stops getting colder above a certain height. Over India that height is about 16 kilometres.
### Satellites watch the whole sky from above, from two kinds of path · *defined*
**Definition:** A weather satellite is a spacecraft that photographs clouds and measures heat rays from space. A geostationary satellite stays above one spot on the Equator. A polar satellite passes over the poles.

Balloons go up from only a few hundred places. Satellites fill much of the rest. A geostationary satellite is about 36,000 kilometres above the Equator. At that height it circles the Earth once a day, exactly as the Earth turns, so it stays over one place. It sends a new picture of half the world every 15 to 30 minutes. A polar satellite flies much lower, at about 800 kilometres, and passes over both poles. The Earth turns beneath it, so it sees every place, though only a few times a day. Satellites see cloud by sunlight, and by day and night they sense heat rays. A very cold cloud top means a very tall cloud. Tall clouds bring heavy rain.
- e.g. India's INSAT satellites watch the Indian Ocean day and night. India's first satellite built only for weather went up in 2002 CE. It was renamed Kalpana-1 in 2003 CE, after the astronaut Kalpana Chawla.
- e.g. The first weather satellite, TIROS-1 of the United States, sent cloud pictures in April 1960 CE.
- e.g. By following one cloud from picture to picture, forecasters work out the wind over the open sea.
### Radar sees the rain inside a storm, and which way it is moving · *defined*
**Definition:** A weather radar sends out radio waves. Raindrops send a little back as an echo. From the echo the radar works out where the rain is, how heavy it is and how it moves.

A satellite sees the top of a cloud. A radar sees the rain inside and below. The radar dish turns slowly, sends a short burst of radio waves, and listens. The longer the echo takes, the farther away the rain is. The stronger the echo, the heavier the rain. A Doppler radar also notices a small change in the echo. An ambulance siren sounds higher coming towards you and lower going away. In the same way, the echo changes when raindrops move towards the radar or away from it. So the radar shows the wind inside a storm. One radar reaches only a few hundred kilometres, so many are placed in a chain.
- e.g. India has a chain of Doppler radars along its coasts and in big cities such as Chennai, Kochi, Visakhapatnam and Kolkata.
- e.g. A thunderstorm over Bengaluru can build in under an hour. Radar shows its heavy core before the rain arrives.
- e.g. Hills block the radio waves, so a radar cannot see rain in the valley behind a hill.
### A weather model cuts the air into boxes and works out each box a few minutes ahead · *defined*
**Definition:** A weather model is a computer program. It divides the air into a grid of boxes. Then it uses the laws of motion and heat to work out how each box changes over a few minutes, again and again.

Now the readings are in. How do they become a forecast? A computer program called a weather model treats the sky as a huge stack of boxes. Each box is about 10 kilometres wide, and there are about a hundred layers. That makes hundreds of millions of boxes. Each box starts with its four numbers from the snapshot. For each box the program asks three things. Which way does pressure push the air? How much does the Sun heat it? How much vapour turns into cloud? Then it moves the whole sky ahead by a few minutes. It repeats this thousands of times, until it reaches tomorrow and the days after. Only some of the fastest computers in the world can keep up.
- e.g. India runs its models at the Indian Institute of Tropical Meteorology in Pune and at the National Centre for Medium Range Weather Forecasting in Noida.
- e.g. The laws used are simple ones. Air moves from high pressure towards low pressure, heated air rises, and vapour turns to drops when air cools.
- e.g. A 10-day forecast is thousands of short moves ahead, each built on the one before.
### The first forecast by calculation was done by hand, and it came out wrong · *defined*
**Definition:** Numerical weather prediction means working out future weather by calculation from the laws of physics.

The box method is older than computers, and its first try failed in a way that still matters. In 1904 CE the Norwegian scientist Vilhelm Bjerknes said forecasting was a problem of physics: measure the air now, then calculate it forward. The English scientist Lewis Fry Richardson tried it with pencil and paper. He worked out how the air over Europe would change in 6 hours. The sums took him about six weeks. His answer said the pressure would rise sharply. In fact it hardly changed. His method was sound. His starting readings did not fit one another, and the sums turned that small misfit into a huge error. He published it all, error included, in 1922 CE.
- e.g. Richardson pictured a round hall holding 64,000 people, each working out one box, so that the sums could keep up with the weather.
- e.g. He did much of the work while serving with an ambulance unit in France during the First World War.
- e.g. The first forecast by computer came in 1950 CE, on a machine called ENIAC. Klara Dan von Neumann taught the team how to write its instructions.
- e.g. A modern supercomputer does Richardson's six weeks of sums in less than a second.
### Before a model runs, the readings must be blended into one picture that fits together · *defined*
**Definition:** Data assimilation is the job of blending new readings with the model's own latest forecast, to give the best starting picture of the air.

Richardson's trouble still has to be solved before every forecast. Readings come from different instruments, at slightly different times. Some are a little wrong, and some places have none. Put straight into the boxes, they do not fit. So forecasters begin with the model's own forecast for this moment, which has a value in every box. Then they nudge it towards the new readings. Each reading is weighed by how far it can be trusted. A station that has been faulty all week counts for less. The result is the best picture of the air right now. It is a blend of measuring and calculating. No forecast in the world starts from pure measurement.
- e.g. A large weather centre receives hundreds of millions of readings a day and uses tens of millions of them. Most come from satellites.
- e.g. The job is a little like drawing one street map from many people's descriptions, trusting most the people who know the street best.
- e.g. Over the open ocean, where there are few readings, the starting picture leans more on the model's own forecast.
### Tiny differences at the start grow into big differences later · *defined*
**Definition:** In the weather, two starting pictures that differ by a very small amount lead to forecasts that, after some days, look nothing alike. Scientists call this chaos.

The starting picture is the best possible, and it is still not exact. Does a tiny error matter? In 1961 CE the American scientist Edward Lorenz found out by accident. He was running a small weather model on a computer. To save time he restarted one run from the middle and typed in 0.506 in place of 0.506127. The difference was less than one part in a thousand. At first the new run matched the old one. Then the two drifted apart. After some months of model time they showed two quite different weathers. The rules had not changed, and no chance was involved. The tiny gap had grown at every move ahead, as it did for your marble.
- e.g. Picture an error that doubles each day. An error of 1 degree becomes 2, 4, 8 and then 16 degrees in four days. Real errors grow at different speeds in different places.
- e.g. Two programmers wrote and ran Lorenz's models: Margaret Hamilton, and after her Ellen Fetter, whom his paper of 1963 CE thanks.
- e.g. A pencil balanced on its point will fall, and the smallest push decides which way.
- e.g. In 1972 CE Lorenz gave a talk whose title asked whether the flap of a butterfly's wings in Brazil could set off a tornado in Texas. A colleague suggested the title. It gave us the phrase 'butterfly effect'.
- **Pierre-Simon Laplace, a French mathematician, in 1814 CE:** A mind that knew where every speck of matter is, and every force on it, would see the whole future. Exact rules mean a future that can be worked out.
- **Edward Lorenz, from 1961 CE:** The weather does follow exact rules. Yet nobody can use them to see far ahead, because no starting picture can ever be exact.
### Chaos is not chance, and small weather is lost sooner than big weather · *defined*
**Definition:** A chaotic system follows exact rules, and small differences at the start grow quickly. That is different from chance, where the rules themselves leave the result open.

The word chaos sounds like 'anything can happen'. In science it means something narrower. The air follows its rules exactly. The same start would always give the same weather. The trouble is only that the start is never known exactly, and the error grows. Errors also grow at different speeds for weather of different sizes. A single thunderstorm lasts an hour or two, and its place can be forecast only a few hours ahead. A cyclone lasts for days, and its path can be forecast about a week ahead. The pattern of a whole season changes slowly, and its average can be forecast for months. So 'how far ahead can we see?' depends on the size of the thing.
- e.g. A forecaster can say that a cyclone will cross the Odisha coast in 3 days. Nobody can say which street in Bhubaneswar will get a shower in 3 days.
- e.g. Tomorrow's highest temperature is easier to forecast than the hour at which rain will start.
- e.g. For the day-to-day detail of weather, most scientists put the limit at about two weeks, even with perfect instruments.
### Forecasters run the model many times, and the spread of the runs shows how sure to be · *defined*
**Definition:** An ensemble is a set of forecasts from one model, each started from a slightly different picture. Where the runs agree, the forecast is trusted. Where they spread, it is not.

If the start can never be exact, one forecast alone could mislead. So forecasters make about 50. Each run starts from the best picture with tiny changes, about as big as the measuring errors. Then they look at all the runs together. This set is called an ensemble. When all 50 runs send a cyclone to the same stretch of coast, the forecast is trusted. When some runs go to Odisha and some to Bangladesh, forecasters say so and warn a wider area. The spread also gives a number. If 35 of the 50 runs show rain over your district, the chance of rain is 35 out of 50, which is 70 out of 100.
- e.g. A cyclone track map shows a 'cone' that widens with each day ahead, because the runs spread further apart.
- e.g. The European weather centre started making ensemble forecasts in 1992 CE, at first three times a week, and every day from 1994 CE.
- e.g. The ensemble does not remove chaos. It measures how much chaos matters this time.
### A chance forecast can only be judged over many days · *defined*
**Definition:** A chance forecast is reliable when, among all the days given the same chance, the event happened on about that share of the days.

Suppose the forecast says 70 out of 100 for rain, and the day stays dry. Was the forecast wrong? One day cannot tell you. A 70 also means that 30 days out of every 100 stay dry. To judge, collect every day on which the forecaster said 70. If rain fell on about 7 of every 10 of those days, the forecaster's numbers can be trusted. If rain fell on only 3 of every 10, the numbers were too high. A forecaster who always said 'certain rain' or 'certain dry' would sound surer and would be caught out more often. Weather offices score their forecasts this way month after month, and publish the scores.
- e.g. Ten days that each had a chance of 20 out of 100 should bring about 2 rainy days. None, or 5, would suggest the numbers are off.
- e.g. Ten tosses of a coin rarely give exactly 5 heads. In the same way, ten days cannot settle a forecast, and a hundred days say much more.
- e.g. A doctor, a cricket commentator and a weather forecaster can all be scored like this, if they give their chances beforehand.
### A forecast goes wrong for three separate reasons · *defined*
**Definition:** A forecast can fail because the starting picture was wrong, because the model is too rough, or because small errors grow. Only the first two can be improved.

When Thursday's rain does not come, three different things may have happened. One, the start was wrong. A gap or a faulty reading left the starting picture a little off. Two, the model is too rough. Its boxes are about 10 kilometres wide. A thundercloud is only a few kilometres wide, and the Western Ghats are a narrow wall of hills. The model cannot see such things properly, so it uses rough rules for them. Three, chaos. Even a perfect model with an excellent start drifts away from the real sky in the end. More satellites and balloons shrink the first cause. Faster computers and smaller boxes shrink the second. Nothing known removes the third.
- e.g. A model with 10-kilometre boxes may spread light rain over all of Hyderabad, when the real rain falls hard on one side of the city only.
- e.g. In 2025 CE India began running a model with boxes about 6 kilometres wide, to see small storms better.
- e.g. Forecasting is harder in the tropics, where India lies. Storms here grow from small patches of heat and moisture that the boxes miss.
### The sea changes slowly, so a whole season can be forecast though a single day cannot · *defined*
**Definition:** A seasonal forecast says whether a coming season is likely to be wetter, drier, hotter or cooler than usual over a large area. It says nothing about a single day.

The detail of the air is lost in about two weeks. The sea is different. Water takes far longer than air to heat up or cool down. A patch of the ocean that is warmer than usual stays so for months, and all that time it heats and moistens the air above it. So forecasters watch the Pacific and Indian Oceans. They cannot say whether it will rain in Thanjavur on 14 July. They can say whether the whole monsoon is likely to bring more or less rain than usual. India's weather office gives its first monsoon forecast in April and updates it at the end of May. These forecasts are given as chances, and they do sometimes fail.
- e.g. El Niño is the name for a wide stretch of the Pacific turning warmer than usual. It often goes with a weaker monsoon, though not always. The Class 5 lesson on the monsoon and the oceans follows it.
- e.g. A farmer in Karnataka choosing between ragi and a thirstier crop is helped by a season forecast. For the day of sowing she needs the forecast for the next few days.
- e.g. District farm forecasts are sent to farmers' phones twice a week in many states.
### A forecast helps only when it becomes a warning that people can act on · *defined*
**Definition:** A weather warning turns a forecast into advice. India's weather office uses four colours: green for no warning, yellow for 'be aware', orange for 'be prepared' and red for 'take action'.

A forecast kept inside a computer protects nobody. So weather offices turn forecasts into warnings in plain words and colours. Green means no warning. Yellow means watch the weather. Orange means get ready. Red means act now, as your district officials say. For the next few hours, forecasters use radar and satellite pictures directly. This is called nowcasting, and it warns of thunderstorms and lightning. For a cyclone, the warning comes days ahead, and whole districts act together. In 2019 CE, Cyclone Fani was forecast days before it crossed the Odisha coast. More than a million people moved to shelters. In 1999 CE a super cyclone had struck the same coast with far less warning, and about 10,000 people died. When Fani came, about 64 died in Odisha.
- e.g. During a red warning for very heavy rain in Chennai or Kochi, schools close and people stay away from rivers, the sea and flooded roads.
- e.g. In a thunderstorm, go indoors and stay away from trees and open ground. In an emergency in India, call 112.
- e.g. A warning also has a cost. Fishing families lose a day's catch each time boats are told to stay ashore, so a false alarm matters to them.
### Programs that learn from old weather now forecast too, and scientists are still testing them · *debated*
**Definition:** An AI weather model is a computer program trained on many years of past weather. It forecasts from the patterns it has learned, without working through the laws of physics box by box.

All the models so far calculate with the laws of physics. Since 2022 CE a second kind has appeared. Research teams showed a program about 40 years of past weather maps, again and again, until it learned which patterns follow which. Three such programs are called Pangu-Weather, FourCastNet and GraphCast. Once trained, a program makes a 10-day forecast in about a minute on one machine. A physics model needs a supercomputer for much longer. In tests, some of these programs beat the best physics models on many scores. Yet nobody can open the program and read why it forecast what it did. It has also never seen a storm stronger than those in its 40 years.
- e.g. The past weather maps used for training were themselves made by blending readings with a physics model. So the new programs depend on the old ones.
- e.g. Some weather offices now run both kinds side by side. When the two agree, the forecast is trusted more.
- e.g. Cyclone tracks are among the things the learned programs have forecast well in tests.
- **The teams that built GraphCast, Pangu-Weather and similar programs:** The programs match or beat the best physics models on many tests, and they are far faster and cheaper to run.
- **Forecasters and physicists who urge care:** A program that has learned only from the past may fail in a record-breaking storm, or in a warmer climate. It also cannot explain its forecast.
- **Weather offices that run both kinds:** The best forecast may come from a mix: physics where the laws are well known, and learning where the model's rules are rough.
### Is two weeks a wall that no instrument can break? Scientists disagree · *debated*
**Definition:** Scientists agree that errors grow. They do not agree on exactly how far ahead the day-to-day weather can ever be forecast.

Lorenz estimated that day-to-day weather cannot be forecast beyond about two weeks. Many forecasters accept that as a rough wall. Today's models are useful for about 7 to 10 days. For forty years the forecasts have gained about one day in every ten years, so there is still room before the wall. Some researchers think the wall can be pushed for some kinds of weather. They point to slow, wide patterns in the tropics. The monsoon has wet spells and dry spells, called active and break spells, and these can be forecast some weeks ahead. Others answer that this is an average over a wide area. For one town on one day, they say, the wall stays.
- e.g. A forecast for 5 days ahead today is about as good as a forecast for 1 day ahead was around 1980.
- e.g. India's weather office issues a forecast of weekly rain for each of the next four weeks. It gives averages, not days.
- e.g. Better instruments cannot stop errors growing. They can only make the first error smaller.
- **Edward Lorenz and many later forecasters:** A limit of about two weeks follows from how fast small errors grow in the air.
- **Researchers of the monsoon's active and break spells:** Some large, slow patterns can be forecast several weeks ahead. So the limit depends on what you are forecasting.
- **Physicists who study chaos:** The limit may move a little, yet every method that begins from a measured start must meet a wall somewhere.

## Mostly agreed
- The air does not keep getting colder all the way up. *How we know:* Balloons with instruments, sent up since about 1900 CE, find the same thing everywhere. The air cools with height up to about 11 kilometres over Europe and about 16 kilometres over India. Above that it stops cooling and then slowly warms.
- Forecasts have improved by about one day in every ten years. *How we know:* Weather centres score every forecast against what really happened. They have kept these scores for decades. The scores show that a 5-day forecast today is about as accurate as a 1-day forecast was around 1980.
- Most of the readings that go into a forecast now come from satellites. *How we know:* Large weather centres publish counts of the readings they use each day. Satellites supply by far the largest share. In tests where satellite readings are left out, the forecasts get clearly worse, most of all over the southern oceans.

## How we found out
**Léon Teisserenc de Bort, Richard Assmann, Pavel Molchanov, Anna Mani, and the team of the first weather satellite, TIROS-1, About 1900 CE to 1960 CE.** By about 1890 CE people knew that the air gets colder as you climb a mountain. Most thought it went on getting colder all the way up. That fitted every hill anyone had climbed. Nobody could test it higher, because people who went up in balloons fainted from the thin, freezing air, and some died. Around 1900 CE Léon Teisserenc de Bort in France and Richard Assmann in Germany tried something else. They sent up light balloons with a small recording instrument and no passenger. The balloons rose far higher than any person could, then burst. The instruments fell and were collected. Teisserenc de Bort sent up hundreds, and at first he suspected his own instruments. In 1902 CE both men reported the same result. Above about 11 kilometres over Europe, the air stops getting colder. In 1930 CE the Russian scientist Pavel Molchanov added a radio to the balloon, so the readings came down at once. In India, Anna Mani's team later began making weather instruments in India. In 1960 CE the first weather satellite looked down from above.  
*What people believed before:* That the air gets colder with height all the way up. It was believable because the air does get colder on every mountain a person can climb.

## Challenging perspectives
- **The flap of a butterfly's wings can really cause a tornado weeks later.** (A popular reading of Edward Lorenz's talk of 1972 CE; *debated*)  
  For: In a model, a change as small as a butterfly's flap does grow until the whole forecast is different. Lorenz's runs showed this.  
  Against: Lorenz put it as a question. The real air holds countless tiny stirrings at every moment, and no single one can be picked out as the cause of a storm. Most scientists use the butterfly as a picture of how sensitive the air is.
- **The Moon and the planets can forecast the weather months ahead.** (Many printed almanacs in India and other countries; *rejected*)  
  For: The Moon does raise the tides, and some families have long diaries that seem to match the almanac.  
  Against: When almanac forecasts are written down beforehand and scored against measured weather, they have not been shown to do better than chance for daily weather. Weather offices do not use them.
- **The signs that fishing and farming communities read are worth nothing beside instruments.** (Some officials and engineers; *debated*)  
  For: Signs cannot see a cyclone far out at sea, and many sayings fail when they are tested.  
  Against: Researchers have worked with fishing communities in Tamil Nadu and Kerala. Some report that the reading of wind, swell and sea colour gives sound warnings for the next few hours at that shore. Such knowledge is local and short-range, and it fills a gap the 10-kilometre boxes leave.
- **Chance at the level of atoms makes the weather truly random, so a perfect forecast is impossible even in principle.** (Some physicists; *minority*)  
  For: For the smallest things, physics gives only chances. These tiny chances could be among the small differences that chaos makes large.  
  Against: Chaos alone already stops long forecasts. Weather models treat the air as following exact rules, and they work. Whether chance among atoms adds anything has not been measured.

## Roots
We have followed a forecast from four numbers to its limit. Now we ask what knowing the future, and not knowing it, tells us about ourselves and the world.

**Deep truth.** In the Forks Test, two marbles start a finger-width apart. After one block they usually end close together. After three blocks they usually end far apart. Nothing was added, and the tray's rules never changed. So a thing can follow exact rules and still be impossible to see far ahead.  
*Habit it breaks:* We take 'follows exact rules' and 'can be predicted' to be one and the same. So we treat every wrong forecast as somebody's mistake. The test shows that the two are separate.  
*Evidence:* The marble met the same tray, the same blocks and the same slope every time. The gap between two nearly equal starts should still grow with each block the marble meets.

- *who am i:* You forecast all day long. You judge where a ball will land and whether the bus will be late. Many scientists who study the brain think it works by guessing ahead and then correcting itself. So you are already a forecaster, and you can learn to say how sure you are.
- *what is life:* Other living beings act on signs of coming weather too. Many trees flower as the days lengthen, and many birds begin to nest before the rains. Nobody knows what such sensing is like for a tree or a bird. What can be seen is that each of them acts on clues that are usually right, as a forecaster does.
- *what is this world:* The world keeps to its rules and still surprises us, because small differences grow. A reading missed over the Bay of Bengal can change the forecast for Madurai. So no patch of the air can be understood without the rest.

A forecast is made by joining readings from stations, ships, balloons and satellites into one picture. Where one part of the picture is blank, the forecast for every other part gets worse. The weather is one moving whole, and the lines we draw between 'here' and 'there' are ours. You breathe that same air, and your own breath is one of its tiny stirrings. Consciousness is the ground from which the sky, the instrument and the forecaster all arise. Many scientists do not take that last step, and their view is given below.

- **Rig Veda 10.129, the Nasadiya Sukta:** The hymn asks how the world began. Its last lines say that perhaps the one who looks on from the highest heaven knows, or perhaps even that one does not know. (The hymn is at ease with an honest 'we do not know'. A forecaster does something similar when she says seventy out of a hundred and not a plain yes.)
- **Udana 6.4 in the Pali Canon, the story of the blind men and the elephant:** Men who cannot see each touch one part of an elephant. Each says the elephant is like the part he touched, a pot or a rope or a pillar, and they quarrel. (Each run of the model is one possible sky. No single run is the truth. The fifty together show the shape of what may come.)
- **Tao Te Ching, chapter 64:** A tree too wide to put your arms round grows from a tiny shoot. A journey of a thousand li starts from where your feet stand. (Laozi was writing about how to act early, while things are small. The marbles and the weather show with numbers that small beginnings can become large endings.)
- Science (settled): Small errors in the starting picture of the air grow, so forecasts of day-to-day detail fade after about two weeks.
- Science (open): Whether the world is exact all the way down, or has real chance in its smallest parts, is not decided.
- Other view, Pierre-Simon Laplace, in 1814 CE, and many physicists since: Laplace held that the world runs by exact rules, like a clock. On this view chaos is only a limit on what we can know. The future is fixed, and nothing more needs to be said about wholeness or awareness. Other physicists disagree with him from another side, and think the smallest parts of the world hold real chance.
- Practice, Say how sure you are (3 min): Sit by a window with your child and look at the sky together. Ask your child to say what the weather will be in one hour. Then ask for a number out of 10 for how sure they are. Write both down. In an hour, look again. Do not mark it right or wrong. Ask only: was your number a good one? Do this for a few days.
- Ask: If the weather follows exact rules, can it still surprise us? What would 'surprise' mean then?
- Ask: Is it better to be given a number you can use now, or to be told nothing until the sky is certain?
- Ask: Your breath is one of the tiny stirrings in the air. Where does 'the weather' begin and where do you end?

## Deep and big questions
- *deep:* If the weather follows exact rules, is tomorrow's weather already decided today? And if nobody can ever work it out, does that make any difference? (hint: Keep the word 'decided' apart from the word 'knowable'. Ask what each one needs.)
- *deep:* The forecaster said 70 out of 100 for rain and the day stayed dry. Was she wrong, or was she truthful about a day that happened to be dry? (hint: Think about what you would have to count to find out, and how many days you would need.)
- *deep:* Every forecast starts from a picture that is partly measured and partly worked out. Is a forecast something we discover, or something we build? (hint: Think of how a detective works with missing clues, and how a forecast is checked afterwards.)
- *big:* A program trained on forty years of weather may forecast well without using any physics. Does such a program understand the weather? (hint: Ask what test could tell understanding from copying. Then ask whether the same test works for a person.)
- *big:* Richardson pictured 64,000 people each working out one patch of sky. Is the sky itself doing a kind of calculation, with the computer as a small copy? (hint: List what the sky does and what the computer does. Which parts are the same?)
- *big:* A fisher reads the swell and says the sea will turn rough. The app says calm. How would you decide whom to trust tomorrow, and next year? (hint: Think about how far ahead each can see, how wide an area each covers, and how to keep score.)
- *deep:* Small weather becomes unpredictable first and big patterns last. Does that make a cyclone more real than the raindrops inside it? (hint: Ask which of the two you can name, follow and forecast, and whether that is the same as being real.)
- *big:* A red warning keeps a fishing family ashore, and then the storm turns away. Was the warning a mistake? (hint: Think about what the forecasters knew when they gave it, and what a missed warning would have cost.)
- *big:* If everyone knew next month's weather exactly, how would life in a city or on a farm change? Would everyone gain equally? (hint: Think of who would get the knowledge first and who could act on it.)

## Story: The Box in the Millet Field
*A made-up story set in inland Tamil Nadu. Deepa, Ponnuthai and Dr. Revathi are imagined. What is real: weather balloons carry instrument boxes that can land in fields, forecasters run a model about 50 times with tiny changes, and a ring round the Moon is made by thin high cloud. Ponnuthai's own signs are imagined examples of the signs farmers read.*

The box landed in the millet field on a bright Tuesday morning. Deepa, who was nine, found it caught in the stalks. It was as light as a dried gourd. A torn red balloon hung from it on a string, and beside it lay a small white parachute.

'Do not open it,' said Ponnuthai, who farmed the next plot. She turned the box over. A label in Tamil and English said that this was a weather instrument, and gave a number to call.

Deepa called. A woman answered from the weather office in Chennai. Her name was Dr. Revathi. 'It went up from our station yesterday,' she said. 'It climbed about thirty kilometres, far above the highest clouds. All the way up it sent us the temperature, the pressure and the humidity of the air. Then the balloon burst, and the wind carried the box to your field.'

Deepa held the phone so that Ponnuthai could hear. 'Does your box know when it will rain?' asked Ponnuthai. 'I want to sow my groundnut. There was a ring round the Moon last night, and the wind has gone round to the west. I say rain by Thursday.'

'The box only measures,' said Dr. Revathi. 'We give its numbers to a computer, with numbers from thousands of stations, ships and satellites. The computer cuts the sky above India into boxes. It works out what each box does in the next few minutes, and then the next few, thousands of times over.'

'Then the computer can tell me yes or no,' said Ponnuthai.

The line was quiet for a moment. 'It cannot,' said Dr. Revathi. 'Our numbers are never exact, and a small error grows. So I run the computer fifty times. Each time I change the starting numbers by a tiny amount, smaller than our instruments can tell apart. This morning thirty-five of the fifty runs give your district rain on Thursday. Fifteen stay dry. So I say seventy out of a hundred.'

Ponnuthai thought about that. 'Fifteen of your fifty skies stay dry. And you cannot tell which sky is ours.'

'No,' said Dr. Revathi. 'Last month all fifty runs agreed for a whole week, and I could warn Rameswaram about a cyclone four days ahead. This week they are split. I would sooner tell you that than pretend.'

'My ring round the Moon does not give me a number,' said Ponnuthai. 'It says rain or it says nothing.'

'Your ring is thin ice cloud, very high up,' said Dr. Revathi. 'It often comes a day before rain. It is a good sign. Has anyone counted how often it is right?'

Nobody had. Ponnuthai laughed, a short surprised laugh.

She decided to sow half her seed on Wednesday and keep half back. Deepa wrote the plan in her notebook. If the seventy came true, the sown half would get its water. If the thirty came true, the other half would still be safe in the sack.

On Thursday morning the sky was grey, with a low line of cloud to the west, and no rain. By afternoon the first drops fell on the dust, and the smell of wet soil rose from the fields. Ponnuthai stood in her doorway and held out her palm.

That night Deepa called the weather office again. 'You said seventy and it rained. So you were right.'

'You cannot tell that from one day,' said Dr. Revathi. 'If Thursday had stayed dry, I would not have been wrong either. Collect a hundred days on which I say seventy. Count the wet ones. If about seventy are wet, my numbers are honest, and that includes the dry days.'

'And Ponnuthai's ring?' asked Deepa.

'The same test,' said Dr. Revathi. 'Write down what the sign says before the day comes. Then count.'

Deepa pinned the torn red balloon to the wall beside the calendar. She ruled four columns. One was for the weather office's number. One was for Ponnuthai's signs. One was for what the sky really did. The last was for Deepa's own guess, with a number for how sure she was. Then she filled in the first row.

**For the parent:** Deepa had thought a forecast was a promise about one day. She found that a forecast says how sure the best clues allow anyone to be, and that it can be judged only by counting over many days. The same count can test a computer, an old sign and her own guess.

- Ask: Ponnuthai sowed half her seed and kept half back. What does that tell you about how to use a number like seventy out of a hundred?
- Ask: Dr. Revathi could not say which of the fifty skies was the real one. Does saying so make her forecast less useful or more useful?
- Ask: Ponnuthai's sign gives a yes or a no, and the weather office gives a number. Which would you find easier to test, and why?

## Games
### g1 · Make the Call: a forecast card game with 12 cards (25 min)
- **rules:** Shuffle the 12 cards. Put them in one pile with the situation side up.; Players take turns to be the guesser. The player on the guesser's left is the reader. In a game for two, the other player is the reader.; The reader turns the top card, reads the situation aloud and keeps the back hidden.; The guesser says the call and gives a reason. They may talk it over for 10 seconds.; The reader reads the back. A good call earns 1 point. A good reason, which matches the idea on the back, earns 1 point.; If the call is wrong, the guesser still earns the point for a reason that matches the idea. Then the card goes to the discard pile.; The game ends when all 12 cards are used. With 2, 3 or 4 players, each player is the guesser 6, 4 or 3 times.; The player with the most points wins. A tie is a shared win. Then talk about which card was hardest.
- **Printable cards: 12 forecast cards (front is the situation, back is the call and the reason):** Why do forecasters use many runs with tiny changes, and not just one? (back: No start is exact. The spread of the runs shows how sure to be.); Of 50 runs, 47 send a cyclone to Odisha and 3 send it far north. What do you do with the 3? (back: Mention them. The forecast is still sure, but a small chance of another track should be told.); Name the three causes of a wrong forecast. (back: The start, with gaps and faulty readings. The model, with boxes that are too wide. And errors that grow, which is chaos.); A forecaster said 50 out of 100 for rain on 40 days. It rained on 38 of them. Was she reliable? (back: No. About 20 wet days were expected, and 38 is far more. Her chances were too low.); A forecaster always says 100 out of 100 for rain. It rains on 60 of 100 days. Is she reliable? (back: No. A chance of 100 out of 100 must come true every time. She was wrong on 40 days.); A cyclone forms far out in the Bay of Bengal, 500 kilometres from any land station. Which tools can still see it? (back: Satellites, and ships and buoys at sea. A land station is too far away.); The barometer in a seaside town has fallen all afternoon, and clouds are building from the west. What does that suggest? (back: Air is rising, which cools and makes cloud, so rain may be on the way. The reading is a warning sign.); The readings are perfect, the model is perfect, and the forecast for 20 days ahead still fails. Why? (back: Errors grow, and nobody can measure every last decimal. This is chaos, the third cause.); A farmer asks if it will rain at noon on 14 July, months ahead. Should the forecaster say yes or no? (back: Neither. Only a chance is honest, and the detail of one day is lost far ahead.); The weather office shows your district in orange. What does that colour ask of you? (back: Get ready, as your district officials say. Yellow means watch the weather and red means act now. In an emergency call 112.); Which can be forecast further ahead: a cyclone crossing Odisha, or rain on your street at 3 pm? (back: The cyclone, up to about a week. Big, slow things stay forecastable longer than small, quick ones.); A program trained on forty years of weather maps makes a ten-day forecast in a minute. What do careful forecasters worry about? (back: That it may fail for a storm unlike any it has seen. Weather offices test it next to the physics models.)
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
  - Ask: Which card was about growing errors? (good: The perfect model whose forecast for 20 days ahead still fails.; The card about the two-week limit.)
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
  - Ask: Is the whole district a few boxes or many? (good: Not many: a few boxes for a small district, a few dozen for a big one.; The model sees the district as a handful of numbers.)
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
  - Note: A narrower bottle shows the 10 millilitres deeper than 2 millimetres. That is fine for reading, but the rain depth is still 2 millimetres, so convert back as in the next step.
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
6. (mcq) The air holds all the water vapour it can, humidity 100 out of 100. What happens to any more vapour?  
   Options: It turns into wind / It turns into tiny drops / It stays as vapour for ever / It makes the barometer rise  
   **Answer:** It turns into tiny drops. *Why:* At 100 the air is full, and any more vapour turns into tiny drops. That is how fog, dew and cloud form.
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
13. (match) Match each warning colour with what it asks of you.  
   **Answer:** green → no warning; yellow → watch the weather; orange → get ready; red → act now, as your district officials say. *Why:* The four colours turn a forecast into advice that people can act on.
14. (perspective) A farmer's forecast failed. Was it the forecaster's mistake?  
   **Answer:** Answers vary. A strong answer prefers the forecaster's view, because a chance forecast is judged over many similar days. It says it would count the rainy days among all the 70 out of 100 days.. *Why:* Both views are honest, but a single dry day cannot show that a 70 out of 100 forecast was wrong.
15. (fill) The four numbers that describe the air are temperature, wind, humidity and ____.  
   **Answer:** ['pressure', 'air pressure']. *Why:* Air pressure is how hard the air presses on a surface, because of the weight of the air above.
### Chaos, ensembles and scores (stretch) (stretch, 15 questions)
1. (mcq) Which sentence about chaos is right?  
   Options: Chaos means anything can happen / Chaos means the rules are broken / Exact rules can give results that are hard to forecast / Chaos only happens on stormy days  
   **Answer:** Exact rules can give results that are hard to forecast. *Why:* A chaotic system follows exact rules. Tiny differences at the start grow, so the far result cannot be seen.
2. (truefalse) A falling barometer often warns that cloud and rain are coming.  
   **Answer:** True. *Why:* True. Where air is rising, the pressure at the ground falls. Rising air cools and makes cloud.
3. (count) An error of 1 degree doubles every day. How many degrees is it after 5 days?  
   **Answer:** 32. *Why:* 1, 2, 4, 8, 16, 32. That is 1 times 2 five times, which is 32.
4. (fill) A satellite sees the top of a cloud. A ____ sends radio waves and sees the rain inside it.  
   **Answer:** ['radar', 'weather radar']. *Why:* The echo from raindrops shows where the rain is and how heavy it is.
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
15. (truefalse) A weather saying that nobody has ever tested by counting is as trustworthy as a measured forecast.  
   **Answer:** False. *Why:* False. A sign is worth as much as its score over many days. The fair test is the same for signs and for instruments.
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
14. (count) Sea-level pressure is about 1,013 hectopascals. A cyclone's centre reads 950. How many hectopascals does it fall?  
   **Answer:** 63. *Why:* 1,013 minus 950 is 63.
15. (write) Boats were told to stay ashore, and the storm did not come. Give one reason the warning was fair, and one cost.  
   **Answer:** A fair warning is given before the result is known, from a chance that was real. The cost is a day's catch lost for fishing families.. *Why:* A warning has a cost, so false alarms matter. A warning is still judged over many days, and not by one.

## Videos
- **Preparing and Launching a Weather Balloon** (National Weather Service, 2 min) id `dLpyTodmfg8`: To see how a weather balloon carries instruments up into the air to measure the weather. *Check:* Found by search: "Preparing and Launching a Weather Balloon" by National Weather Service, 2 minutes, 12 seconds. Judged by title, channel and length; the description was not read.
- **Weather 101: Forecasting And Supercomputers** (CBS TEXAS, 2 min) id `SsJmhSHPe40`: To see that forecasts come from large computers using data from many places. *Check:* Found by search: "Weather 101: Forecasting And Supercomputers" by CBS TEXAS, 2 minutes, 8 seconds. Judged by title, channel and length; the description was not read.
- **How are Cyclones formed | Hurricanes and Cyclones** (Curious DNA, 6 min) id `FxF8fPdtGao`: To see how warm sea water builds a cyclone, the storm that forecasts warn about. *Check:* Found by search: "How are Cyclones formed | Hurricanes and Cyclones" by Curious DNA, 5 minutes, 37 seconds. Judged by title, channel and length; the description was not read.

## Quiz
1. (mcq) Humidity is one of the four numbers that describe the air. What does it tell you?  
   Options: How hard the air above pushes on the ground / How much water vapour is in the air / How fast the air is moving / How hot or cold the air is  
   **Answer:** How much water vapour is in the air. *Why:* Humidity is the amount of water vapour, the invisible gas form of water, in the air. Pressure, wind and temperature are the other three numbers.
2. (mcq) The barometer at a school has fallen all afternoon, and clouds are building. What does the falling reading suggest?  
   Options: The Sun will soon come out / The wind has stopped / The air has become dry / Rain is more likely, because air is rising  
   **Answer:** Rain is more likely, because air is rising. *Why:* Where air is rising, the pressure at the ground falls. Rising air cools and makes cloud, so a falling barometer often means rain.
3. (mcq) A forecaster needs the wind and temperature 20 kilometres above a city. Which tool reads that high up?  
   Options: A weather balloon carrying a radiosonde / A weather station on the roof of the weather office / A buoy anchored in a nearby sea / A rain gauge in a village  
   **Answer:** A weather balloon carrying a radiosonde. *Why:* A balloon lifts instruments through the sky and sends readings by radio. A station, a buoy and a rain gauge sit near the ground or sea.
4. (mcq) A cyclone is forming far out at sea, where no ship sails. Which tool shows the whole cloud from above?  
   Options: A land weather station / A rain gauge in a village / A weather satellite / A farmer's wind vane  
   **Answer:** A weather satellite. *Why:* A satellite looks down on the whole sea at once. Land stations and gauges only read the place where they stand.
5. (mcq) A model has boxes 10 kilometres wide. A thunderstorm cloud is 3 kilometres wide. What follows?  
   Options: The model draws the cloud exactly / The model ignores all clouds / The forecast is perfect for that day / It cannot see the cloud well, so it uses rough rules  
   **Answer:** It cannot see the cloud well, so it uses rough rules. *Why:* A feature smaller than a box is hidden inside one number. The model has to guess what such clouds do, which is one cause of a wrong forecast.
6. (mcq) Why does a model need thousands of short jumps to forecast ten days ahead?  
   Options: Each step is a different weather office / Each step covers a few minutes, and the next starts from it / Computers can only count to a few minutes / Ten days is too short for a model  
   **Answer:** Each step covers a few minutes, and the next starts from it. *Why:* The laws of motion and heat are used to move every box ahead a few minutes. The result of each step becomes the start of the next.
7. (mcq) Two runs of a model with no chance in it start a tiny rounding apart. A week on, they differ. Why?  
   Options: Real chance decided the weather / The computer made a mistake in one run / The rules are exact, and a small difference grows step by step / Rounding always gives wrong answers  
   **Answer:** The rules are exact, and a small difference grows step by step. *Why:* This is chaos. The same start would give the same forecast every time, but a tiny difference at the start can grow into a big one.
8. (mcq) Out of 40 runs of one model, 36 send a cyclone to the same coast. What can the forecaster say?  
   Options: She can warn that coast with good confidence / The 4 runs are the true ones / She must wait until all 40 agree / She should warn the other coast instead  
   **Answer:** She can warn that coast with good confidence. *Why:* Most runs agree, so small errors did not change the track much. A few runs elsewhere still show some doubt, so she keeps watching.
9. (mcq) A forecaster gave '20 out of 100' for rain on 50 days. It rained on 10 of them. What does this suggest?  
   Options: Her chances were too high / One day tells us nothing, so no judgement is possible / Her chances were too low / Reliable: 20 out of 100 of 50 days is 10  
   **Answer:** Reliable: 20 out of 100 of 50 days is 10. *Why:* 20 per cent of 50 is 10, and 10 days were wet. A reliable forecaster is judged over many days of the same chance.
10. (mcq) Which is easiest to forecast months ahead?  
   Options: Which street gets a shower on 14 July / The exact minute a storm starts next month / Whether this year's monsoon will be wetter than usual / Whether a particular cloud forms at noon  
   **Answer:** Whether this year's monsoon will be wetter than usual. *Why:* Big, slow patterns such as a whole season can be forecast as an average. Small, quick things lose their detail within hours or days.
11. (mcq) A district is shown in orange on the weather office's warning map. What does orange ask of you?  
   Options: Get ready, as your district officials advise / Nothing, because there is no warning / Watch the weather only / Act now  
   **Answer:** Get ready, as your district officials advise. *Why:* Green means no warning, yellow means watch the weather, orange means get ready and red means act now.
12. (mcq) A fisher reads the swell and says a rough day is coming. How can anyone judge such a sign fairly?  
   Options: Trust it, because it is old / Write it down first, then keep score over many days / Ignore it, because it is not an instrument / Judge it after one day  
   **Answer:** Write it down first, then keep score over many days. *Why:* A sign is worth as much as its score over many days. The same fair test suits instruments and signs.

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
- Look at the district warning map on the news or a weather app. Find the colours green, yellow, orange and red, and say what each one asks people to do.
- Look at a flag or ribbon tied to a tall pole or chimney. Notice the wind direction at the top and compare it with the wind at your own height.

## Open questions
- **How far ahead can day-to-day weather ever be forecast, even with perfect instruments?** Lorenz estimated about two weeks. The limit seems to differ for different kinds of weather, and nobody has proved where it lies.
- **Can a program trained only on past weather forecast a storm stronger than any it has seen?** AI weather models are only a few years old. They have been tested on few record-breaking events, and nobody can yet read from the program why it forecasts as it does.
- **Does chance among atoms change the weather in any way that chaos does not already explain?** Physics describes the smallest things by chances. No measurement has yet shown whether those chances grow into differences in the weather.
- **How can forecasts for the tropics, where India lies, become as good as those for cooler countries?** Tropical storms grow from small clouds that boxes of 6 to 10 kilometres cannot see. Boxes of 1 kilometre over the whole world need computers faster than any now used for daily forecasts.
- **Which signs read by farmers and fishers really do forecast the weather, and how far ahead?** Few of the signs have been written down beforehand and scored over many seasons. Until they are, nobody can say which are sound.

## Questions to ask kids
- What would you forecast for the sky at 5 this evening, and how sure are you out of 10?
- If the forecast says 70 out of 100 for rain, would you carry an umbrella? What would make you change your mind?
- Who do you know who reads the sky or the wind to plan their day? What do they look for?
- If you could know the weather three weeks ahead, who would want to know it first, and why?
- Which of the four numbers, temperature, wind, humidity or pressure, would you check first before a long walk, and why?

## Jokes
- Why did the forecaster carry both a sunhat and an umbrella? *She said 50 out of 100, and she believes in both.*
- What is a forecaster's favourite number? *Seventy. It is a sure maybe.*
- Why does a radiosonde come down under a parachute? *Because what goes up must come down, and a soft landing keeps the instruments safe.*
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
- At sea level the air presses with about 1 kilogram on each square centimetre. A notebook page is 20 centimetres by 15 centimetres. About how much air rests on the page? **About 300 kilograms.**. The page covers 20 times 15, which is 300 square centimetres. Each square centimetre carries about 1 kilogram, so 300 times 1 is about 300 kilograms. (queues `math.area-perimeter.area.L5`)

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
- Fetter, Hamilton and Lorenz: Sokol, J. (2019). The hidden heroines of chaos. Quanta Magazine.
- Sur, A. (2011). Dispersed Radiance: Caste, Gender, and Modern Science in India (on Anna Mani). Navayana.
- India Meteorological Department, colour-coded warning scheme and extended range forecasts (public pages).
