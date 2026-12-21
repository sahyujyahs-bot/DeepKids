import json,subprocess,glob
c=json.load(open('app/content/curriculum/sci.json'));SUB={s['id']:s for s in c['subtopic_levels']}
G={
"A":["sci.body.growing-old.L5","sci.senses.more-senses.L5","sci.health.medicines-and-poisons.L5","sci.mind.brain-habits.L5"],
"B":["sci.forces.stretching-springs.L5","sci.forces.direction-and-size.L5","sci.forces.flight.L5","sci.motion.newtons-laws.L5"],
"C":["sci.states.gas-laws.L5","sci.states.phase-maps.L5","sci.energy.stored-energy.L5","sci.energy.engines-and-fridges.L5"],
"D":["sci.magnets.compass-and-earth.L5","sci.magnets.electricity-from-magnets.L5","sci.light.invisible-light.L5","sci.light.living-light.L5"],
"E":["sci.motion.momentum.L5","sci.making-things.design-and-build.L5","sci.making-things.biomimicry.L5","sci.motion.physics-of-sport.L5"]}
allids=[u for v in G.values() for u in v]
aud=json.load(open('app/content/audit/board-judged-science-1-5.json'))
board={}
for r in aud:
    if r.get('unit') in allids and r.get('verdict')!='COVERED':
        board.setdefault(r['unit'],[]).append(r['point']+((' ('+r['add']+')') if r.get('add') else ''))
json.dump(board,open('app/content/writer/pipeline/batch/batch18_board.json','w'),indent=1)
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
EX={'body':['sci.health.','sci.mind.'],'senses':['sci.mind.','sci.body.'],'making-things':['sci.forces.','sci.changes.'],'health':['sci.body.','sci.mind.'],'mind':['sci.health.','sci.senses.','sci.body.'],'changes':['sci.states.','sci.chemistry.'],'forces':['sci.motion.','sci.gravity.'],'motion':['sci.forces.'],'states':['sci.energy.','sci.water.'],'energy':['sci.states.','sci.changes.'],'electricity':['sci.magnets.'],'magnets':['sci.electricity.','sci.planet-earth.'],'light':['sci.sky.','sci.colour.'],'sound':['sci.light.'],'habitats':['sci.ecology.','sci.evolution.'],'evolution':['sci.habitats.','sci.genetics.'],'life-chemistry':['sci.food.','sci.body.'],'order-chaos':['sci.what-is-real.','sci.how-we-know.'],'what-is-real':['sci.mind.','sci.senses.','sci.order-chaos.']}
for g,ids in G.items():
    doc=f"# Batch packet 18{g}: {len(ids)} units for Fable\n\nFor each unit: id, level, what it covers (must all be taught), the board points it must also deliver, the existing units on the topic (do not repeat them; one line pointing to them is fine) and deep truths already used nearby (yours must say something new). Main hands-on investigation: name it in `playtest` (works in a city flat, with things most homes have, true in any season). Existing units on neighbouring topics are listed too: do not repeat their cards, point to them in one line.\n\n"
    for u in ids:
        s=SUB[u];t=s['topic']
        tt=titles([f"sci.{t}."]+EX.get(t,[]))
        dts=[l[:300] for l in dt if l.startswith('sci.'+t+'.')][:6]
        doc+=f"## {u} (Class {u.rsplit(".L",1)[1]}) {s['name']}\nClass {u.rsplit(".L",1)[1]}: full depth, a nine-year-old with a grown-up; story about 700 words.\nCovers: {s['covers']}\n"
        if board.get(u): doc+="Board points to deliver: "+" | ".join(board[u])+"\n"
        doc+="\nExisting units on the topic and neighbours:\n"+"\n".join("- "+x for x in tt[:25])+"\n\nDeep truths nearby (do not repeat):\n"+"\n".join("- "+x for x in dts)+"\n\n"
    open(f'app/content/writer/pipeline/batch/batch18{g}_packet.md','w').write(doc);print(g,len(doc))
