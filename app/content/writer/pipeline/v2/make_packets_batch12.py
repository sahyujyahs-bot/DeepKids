import json,subprocess,glob
c=json.load(open('app/content/curriculum/sci.json'));SUB={s['id']:s for s in c['subtopic_levels']}
G={
"A":["sci.light.light-tricks.L5","sci.light.light-carries-messages.L5","sci.sky.stargazing.L5","sci.day-night-seasons.day-and-night.L5","sci.motion.describing-motion.L5"],
"B":["sci.forces.fields.L5","sci.gravity.spacetime.L5","sci.the-very-small.nucleus.L5","sci.changes.fire.L5","sci.story-of-universe.galaxies-and-big-bang.L5"],
"C":["sci.mind.brains-that-struggle.L5","sci.me-and-others.human-nature.L5","sci.how-we-know.science-and-right-wrong.L5","sci.order-chaos.counting-ways.L5","sci.nothing-and-forever.zero.L5"],
"D":["sci.planet-earth.maps-and-directions.L5","sci.planet-earth.earth-shared-home.L5","sci.environment.conservation.L5","sci.chemistry.chemistry-of-earth-and-space.L5","sci.chemistry.computers-and-chemistry.L5"],
"E":["sci.chemistry-detectives.finding-out-whats-inside.L5","sci.frontiers.gene-editing.L5","sci.frontiers.life-as-a-system.L5","sci.india.national-identity.L5","sci.india.unity-in-diversity.L5"],
"F":["sci.india.states-and-features.L5","sci.india.heritage.L5","sci.india.freedom-struggle.L5","sci.india.government-and-rights.L5"]}
allids=[u for v in G.values() for u in v]
aud=json.load(open('app/content/audit/board-judged-science-1-5.json'))
board={}
for r in aud:
    if r.get('unit') in allids and r.get('verdict')!='COVERED':
        board.setdefault(r['unit'],[]).append(r['point']+((' ('+r['add']+')') if r.get('add') else ''))
json.dump(board,open('app/content/writer/pipeline/batch/batch12_board.json','w'),indent=1)
print('board',{k:len(v) for k,v in board.items()})
dt=subprocess.run(['python3','app/build/deep_truths.py'],capture_output=True,text=True).stdout.split('\n')
def titles(prefixes):
    out=[]
    for p in prefixes:
        for f in sorted(glob.glob(f'app/content/units/sci/{p}*.json')):
            if f.endswith(('.art.json','.models.json')):continue
            try:u=json.load(open(f))
            except: continue
            if isinstance(u,dict) and 'title' in u: out.append(f"{u['id']}: {u['title']}")
    return out
EX={'india':['sci.community.','sci.me-and-others.'],'me-and-others':['sci.mind.','sci.community.'],'how-we-know':['sci.what-is-real.','sci.order-chaos.'],'nothing-and-forever':['sci.order-chaos.','sci.the-very-small.'],'environment':['sci.planet-earth.','sci.ecology.','sci.weather.'],'gravity':['sci.forces.','sci.sky.'],'frontiers':['sci.genetics.','sci.health.'],'chemistry-detectives':['sci.chemistry.','sci.light.'],'story-of-universe':['sci.sky.','sci.gravity.'],'light':['sci.sky.','sci.waves.','sci.sound.'],'life-chemistry':['sci.chemistry.','sci.genetics.'],'genetics':['sci.life-chemistry.','sci.chemistry.'],'chemistry':['sci.states.','sci.changes.','sci.the-very-small.'],'day-night-seasons':['sci.sky.','sci.weather.'],'electricity':['sci.magnets.','sci.energy.'],'sound':['sci.light.','sci.waves.'],'sky':['sci.light.','sci.day-night-seasons.','sci.story-of-universe.'],'planet-earth':['sci.weather.','sci.water.'],'weather':['sci.planet-earth.','sci.water.'],'the-very-small':['sci.states.','sci.chemistry.'],'body':['sci.health.','sci.mind.'],'senses':['sci.mind.','sci.body.'],'making-things':['sci.forces.','sci.changes.'],'health':['sci.body.','sci.mind.'],'mind':['sci.health.','sci.senses.','sci.body.'],'changes':['sci.states.','sci.chemistry.'],'forces':['sci.motion.','sci.gravity.'],'motion':['sci.forces.'],'states':['sci.energy.','sci.water.'],'energy':['sci.states.','sci.changes.'],'electricity':['sci.magnets.'],'magnets':['sci.electricity.','sci.planet-earth.'],'light':['sci.sky.','sci.colour.'],'sound':['sci.light.'],'habitats':['sci.ecology.','sci.evolution.'],'evolution':['sci.habitats.','sci.genetics.'],'life-chemistry':['sci.food.','sci.body.'],'order-chaos':['sci.what-is-real.','sci.how-we-know.'],'what-is-real':['sci.mind.','sci.senses.','sci.order-chaos.']}
for g,ids in G.items():
    doc=f"# Batch packet 12{g}: {len(ids)} units for Fable\n\nFor each unit: id, level, what it covers (must all be taught), the board points it must also deliver, the existing units on the topic (do not repeat them; one line pointing to them is fine) and deep truths already used nearby (yours must say something new). Main hands-on investigation: name it in `playtest` (works in a city flat, with things most homes have, true in any season). Existing units on neighbouring topics are listed too: do not repeat their cards, point to them in one line.\n\n"
    for u in ids:
        s=SUB[u];t=s['topic']
        tt=titles([f"sci.{t}."]+EX.get(t,[]))
        dts=[l[:300] for l in dt if l.startswith('sci.'+t+'.')][:6]
        doc+=f"## {u} (Class {u.rsplit(".L",1)[1]}) {s['name']}\nClass {u.rsplit(".L",1)[1]}: full depth, a nine-year-old with a grown-up; story about 700 words.\nCovers: {s['covers']}\n"
        if board.get(u): doc+="Board points to deliver: "+" | ".join(board[u])+"\n"
        doc+="\nExisting units on the topic and neighbours:\n"+"\n".join("- "+x for x in tt[:14])+"\n\nDeep truths nearby (do not repeat):\n"+"\n".join("- "+x for x in dts)+"\n\n"
    open(f'app/content/writer/pipeline/batch/batch12{g}_packet.md','w').write(doc);print(g,len(doc))
