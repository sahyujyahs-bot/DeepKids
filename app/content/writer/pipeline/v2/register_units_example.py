import json,copy,glob,subprocess
C="app/content/curriculum/sci.json"
c=json.load(open(C));sub=c["subtopic_levels"];ids={s["id"] for s in sub};tl={t["id"]:t for t in c["topic_levels"]}
# topic, slug, level, name, covers, board points
N=[
("basic-needs","my-house",1,"My house: rooms, light, air, kinds of houses","Rooms of a house and what each is for; light and air coming in; kinds of houses in India (flat, hut, tent, houseboat, mud house, stilt house, igloo elsewhere) and why they differ with weather and materials; houses of other beings (nest, burrow, hive).",[]),
("basic-needs","clothes",1,"Clothes: what we wear and why","Why we wear clothes (weather, safety, work, custom, comfort); what clothes are made of (cotton, silk, wool, synthetic) and where they come from; clothes of different places in India; clothes worn by girls, boys and everyone (no clothing belongs to one sex); caring for cotton and silk clothes.",["ICSE 1: Names clothes worn by boys and girls at home.","ICSE 2: Suggests ways to care for cotton and silk clothes at home."]),
("water","water-at-home",1,"Water at home: storing it and not wasting it","Where the water at home comes from (tap, tanker, well, handpump, rain); how families store it (matka, bucket, tank); clean and dirty water; small ways not to waste it; who carries water and how far.",[]),
("plants","plants-near-me",1,"Plants near me: land, water and healing plants","Plants that grow on land and in water near home (tulsi, neem, coconut, banyan, lotus, water hyacinth, grass); herbs and healing plants families use (tulsi, turmeric, aloe, neem) and what is safe; looking after a plant; plants are beings.",[]),
("animals","pets-and-birds",2,"Looking after pets and birds","What a pet or a visiting bird needs (food, water, shelter, space, company); caring for dogs, cats, hens, cows, parrots and street animals kindly; not keeping wild birds caged; feeding birds and water for birds; when an animal needs a vet.",[]),
("community","neighbourhood-and-help",2,"Places in my neighbourhood and where to get help","Places around home (shop, school, clinic, post office, park, police station, fire station, bus stop); who works in each and how they help; whom to go to if lost, hurt or scared; how neighbours help each other.",[]),
("body","how-we-breathe",3,"How we breathe: the air path","The air path: nose, windpipe, lungs, tiny air sacs; what the diaphragm and ribs do; why we breathe faster when we run; what air we breathe out; feeling and measuring breaths; what smoke and dust do; how other animals and plants breathe.",[]),
("body","inside-a-tooth",4,"Inside a tooth: enamel, cavities and keeping teeth strong","Layers of a tooth (enamel, dentine, pulp); how cavities start (bacteria, sugar, acid); why enamel does not grow back; fluoride; brushing and neem datun; how teeth differ across animals; tooth fairy beliefs and what dentists do.",[]),
("body","gut-and-bladder-health",4,"A healthy gut and bladder: fibre, water and good habits","What fibre and water do in the gut; why regular bowel movements matter; habits that keep the gut and bladder healthy (water, fibre, not holding on, washing hands, toilet use); what a body does with waste; why toilet access matters.",["ICSE 4: Explains why regular bowel movements matter.","ICSE 4: Lists habits that keep the digestive and excretory organs healthy."]),
("body","bones-and-joints",5,"Bones, joints and strong bones","What bones are made of (calcium, protein, living tissue); kinds of joints (hinge, ball and socket, pivot) and how they move; how bones grow and heal; foods, sunshine and exercise for strong bones; good posture when sitting and standing; bone problems like osteoporosis.",["ICSE 5: Does simple exercises and practises good posture when sitting and standing."]),
("food","junk-food",5,"Junk food: what it is and what it does to the body","What counts as junk food (high sugar, salt, fat, little else); how it is made and sold (adverts, packets, labels); what it does to teeth, weight and energy; reading a label; traditional snacks versus packet snacks without judgement; how to choose.",[]),
("health","diseases-of-modern-living",5,"Diseases of modern living: sugar, salt, weight and iron","Illnesses linked to how we live now (type 2 diabetes, high blood pressure, overweight, anaemia from low iron); why they are rising in India; sugar and salt in food; sitting and screens; iron in food and how to get enough; what families can do together without blame.",[]),
("plants","flower-parts-and-sexes",5,"Flowers with both parts and flowers with one","Flower parts (petals, sepals, stamens, carpel); flowers with both male and female parts (hibiscus, mustard) and with only one (papaya, pumpkin, coconut); pollination by bees, birds, bats, wind; why separate flowers exist; fertilisation and how the seed and fruit form.",[]),
("plants","new-plants-without-seeds",5,"Plants without seeds: new plants from leaves, stems and roots","Vegetative reproduction: new plants from stems (rose, sugarcane), roots (sweet potato, carrot top), leaves (Bryophyllum, begonia), tubers (potato, ginger); how it compares with seeds (sexual reproduction); why gardeners and farmers use it; what the new plant inherits.",["ICSE 5: Explains sexual and vegetative reproduction, with examples such as potato, ginger, carrot and Bryophyllum."]),
("air","fresh-air-in-the-house",5,"Fresh air in the house: windows, ventilators and fans","Why a room needs fresh air; how windows, ventilators and fans move air; warm air rises (why ventilators sit high); smoke, dust and cooking fumes indoors and chulhas; how traditional houses in India (courtyards, jaalis, wind catchers) keep air moving.",["ICSE 5: Explains why ventilators, windows and fans are useful in houses."]),
]
out=[]
for topic,slug,L,name,covers,pts in N:
    uid=f"sci.{topic}.{slug}.L{L}"
    if uid in ids: print("exists",uid);continue
    ref=next(s for s in sub if s["topic"]==topic)
    sub.append({"id":uid,"subject":"sci","topic":topic,"topic_name":ref["topic_name"],"strand":ref["strand"],"topic_level":f"sci.{topic}.L{L}","subtopic":slug,"name":name,"level":L,"classes":[L],"covers":covers,"chapters":[],"verify":[],"prerequisites":[],"go_deep":[],"go_wide":[],"maths":[]})
    tid=f"sci.{topic}.L{L}"
    if tid in tl: tl[tid]["subtopic_levels"].append(uid)
    else:
        base=next(t for t in c["topic_levels"] if t["topic"]==topic);nt=copy.deepcopy(base);nt.update({"id":tid,"level":L,"classes":[L],"subtopic_levels":[uid]});c["topic_levels"].append(nt);tl[tid]=nt
json.dump(c,open(C,"w"),ensure_ascii=False,indent=1)
board={f"sci.{t}.{s}.L{L}":p for t,s,L,n,cv,p in N}
json.dump(board,open("app/content/writer/pipeline/batch/batch2_board.json","w"),indent=1)
print("registered")
