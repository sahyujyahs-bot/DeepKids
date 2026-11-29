import json,copy
C="/home/user/DeepKids/app/content/curriculum/sci.json"
S="/home/user/DeepKids/app/content/writer/pipeline/"
c=json.load(open(C));F=json.load(open(S+"final.json"));A=F["A"]
J={r["pid"]:r for r in json.load(open(S+"judged-all.json"))}
# (topic, subtopic slug, level, name, covers, title-in-plan)
U=[
("me-and-others","playing-fair",1,"Playing fair: games and rules","Indoor and outdoor games and their rules; playing safely; taking turns, winning and losing kindly; games children play in India.","Playing fair: games and rules"),
("health","safe-touch",1,"My body is mine: safe and unsafe touch","Good touch and bad touch; our body belongs to us; saying no; telling a trusted grown-up; secrets we never keep.","My body is mine: safe and unsafe touch"),
("health","breathe-and-stretch",1,"Breathe and stretch","Slow breathing and simple stretches; how they feel in the body; resting and staying active; yoga and play from India.","Breathe and stretch"),
("food","food-through-life",1,"Food for babies, children and grandparents","Why babies, children and elders eat different food; mother's milk; first foods; soft food for the old; food for the sick.","Food for babies, children and grandparents"),
("community","caring-for-others",2,"Caring for people who need help","Care and concern for old, sick and differently abled people; ramps and aids; how to offer help; dignity and respect.","Caring for people who need help"),
("energy","vehicles-and-fuels",2,"What makes vehicles go","Fuels (petrol, diesel, CNG, electricity) and muscle power; ways to save fuel; walking, cycling and sharing rides.","What makes vehicles go (fuels)"),
("community","phones-and-internet",2,"Phones and the internet: using them kindly and safely","What phones and the internet do; using devices kindly and safely; misuse of messages and devices; telling a trusted adult.","Phones and the internet: using them kindly and safely"),
("health","safe-at-home",2,"Safe at home: sharp, hot and heavy things","Safe use of household tools, knives, scissors and the stove; hot things; heavy things; what to do after a cut or burn.","Safe at home: sharp, hot and heavy things"),
("energy","using-the-sun",3,"Using the Sun's heat and light","Sun's heat and light in daily life; solar cooker, solar cell and solar water heater and how each works; building a simple solar cooker.","Using the Sun's heat and light"),
("animals","insects",3,"Insects: body, life cycle, friends and foes","Insect body parts (six legs, antennae, wings); life cycles; helpful insects (bees, silkworms, ladybirds); pests and bee-safe ways to deal with them.","Insects: body, life cycle, friends and foes"),
("environment","swachh-bharat",3,"Swachh Bharat: small actions for a clean India","Small actions that keep homes, streets and rivers clean; sorting waste; not littering or spitting; community clean-ups; the Swachh Bharat mission.","Swachh Bharat: small actions for a clean India"),
("water","rainwater-harvesting",3,"Rainwater harvesting: catching the rain","Why catch rainwater; roof and ground methods; step wells, johads and tanks of India; building a model; why it refills wells.","Rainwater harvesting: catching the rain"),
("energy","renewable-and-not",3,"Renewable and non-renewable energy","Energy sources with examples; renewable and non-renewable; what runs out and what does not; why it matters for families and India.","Renewable and non-renewable energy"),
("how-we-know","models-and-diagrams",3,"Models and diagrams: how scientists show ideas","What a model is and what it leaves out; physical models and diagrams; how a diagram differs from a picture; using a model to explain.","Models and diagrams: how scientists show ideas"),
("materials","separating-mixtures",4,"Separating mixtures","What a mixture is; materials keep their properties in a mixture; separating by sieving, filtering, magnet, evaporation and picking; choosing a method.","Separating mixtures"),
("forces","everyday-forces",4,"Forces we meet every day","Pushes, pulls, friction, gravity, magnetic and muscle force in daily life; reading the forces on everyday objects.","Forces we meet every day"),
("how-we-know","measuring-things",4,"Measuring things: units and instruments","Why we measure; standard units for length, mass, volume, time and temperature; choosing and reading instruments; everyday measuring in India.","Measuring things: units and instruments"),
("how-we-know","safe-practical-work",4,"Safe practical work: choosing equipment, naming risks, judging predictions","Choosing and using equipment; naming risks and how to reduce them; carrying out practical work safely; predicting and judging how close a prediction was.","Safe practical work: choosing equipment, naming risks, judging predictions"),
("sound","noise-and-ears",5,"Noise and our ears","Loud sound and hearing; noise pollution from vehicles, crackers and loudspeakers; decibels; protecting the ears; sounds that warn.","Noise and our ears"),
("food","is-my-food-pure",5,"Is my food pure? Adulteration and simple tests","Food adulteration at awareness level; simple home tests; labels; why adulteration harms; what families and the law can do.","Is my food pure? Adulteration and simple tests"),
]
sub=c["subtopic_levels"];ids={s["id"] for s in sub};tl={t["id"]:t for t in c["topic_levels"]}
out=[]
for topic,slug,L,name,covers,title in U:
    uid=f"sci.{topic}.{slug}.L{L}"
    if uid in ids: print("exists",uid);continue
    ref=next(s for s in sub if s["topic"]==topic)
    e={"id":uid,"subject":"sci","topic":topic,"topic_name":ref["topic_name"],"strand":ref["strand"],"topic_level":f"sci.{topic}.L{L}","subtopic":slug,"name":name,"level":L,"classes":[L],"covers":covers,"chapters":[],"verify":[],"prerequisites":[],"go_deep":[],"go_wide":[],"maths":[]}
    sub.append(e)
    tid=f"sci.{topic}.L{L}"
    if tid in tl: tl[tid]["subtopic_levels"].append(uid)
    else:
        base=next(t for t in c["topic_levels"] if t["topic"]==topic);nt=copy.deepcopy(base);nt.update({"id":tid,"level":L,"classes":[L],"subtopic_levels":[uid]});c["topic_levels"].append(nt);tl[tid]=nt
    pts=[J[p] for k in A if k==title or k=="NEW "+title for p in A[k] if p in J]
    out.append((uid,[f"{r['board']} class {r['class']}: {r['point']}" for r in pts]))
json.dump(c,open(C,"w"),ensure_ascii=False,indent=1)
json.dump(dict(out),open(S+"new20.json","w"),ensure_ascii=False,indent=1)
print(len(out),"registered;",sum(len(v) for k,v in out),"board points attached")
