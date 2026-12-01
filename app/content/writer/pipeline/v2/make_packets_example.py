import json,subprocess,glob
c=json.load(open('app/content/curriculum/sci.json'));SUB={s['id']:s for s in c['subtopic_levels']}
board=json.load(open('app/content/writer/pipeline/batch/batch2_board.json'))
dt=subprocess.run(['python3','app/build/deep_truths.py'],capture_output=True,text=True).stdout.split('\n')
def titles(prefixes):
    out=[]
    for p in prefixes:
        for f in sorted(glob.glob(f'app/content/units/sci/{p}*.json')):
            if f.endswith('.art.json') or f.endswith('.models.json'):continue
            try:u=json.load(open(f))
            except: continue
            if isinstance(u,dict) and 'title' in u: out.append(f"{u['id']}: {u['title']}")
    return out
G={
"A":["sci.basic-needs.my-house.L1","sci.basic-needs.clothes.L1","sci.water.water-at-home.L1","sci.plants.plants-near-me.L1","sci.animals.pets-and-birds.L2","sci.community.neighbourhood-and-help.L2"],
"B":["sci.body.how-we-breathe.L3","sci.body.inside-a-tooth.L4","sci.body.gut-and-bladder-health.L4","sci.electricity.circuits.L4"],
"C":["sci.evolution.inheritance.L4","sci.body.bones-and-joints.L5","sci.food.junk-food.L5","sci.health.diseases-of-modern-living.L5"],
"D":["sci.plants.flower-parts-and-sexes.L5","sci.plants.new-plants-without-seeds.L5","sci.air.fresh-air-in-the-house.L5"]}
note={"L1":"Class 1: a six-year-old, a grown-up reads aloud. Short concrete cards, still deep in ideas. Never assume a mother, father, sibling or grandparent at home; never ask for family details.",
"L2":"Class 2: a seven-year-old with a grown-up. Short concrete cards, still deep in ideas."}
for g,ids in G.items():
    doc=f"# Batch packet 2{g}: {len(ids)} units for Fable\n\nFor each unit: id, level, what it covers (must all be taught), the board points it must also deliver, the existing units on the topic (do not repeat them; one line pointing to them is fine) and deep truths already used nearby (yours must say something new). Main hands-on investigation: name it in `playtest` (works in a city flat, with things most homes have, true in any season).\n\n"
    for u in ids:
        s=SUB[u];L=u[-2:];t=s['topic']
        pre=[f"sci.{t}."]
        if t=='basic-needs': pre+=['sci.family.','sci.community.']
        if t=='body': pre+=['sci.health.','sci.air.air-in']
        if u.endswith('circuits.L4'): pre+=['sci.electricity.']
        tt=titles(pre)
        keys=(t+'.',)
        dts=[l[:300] for l in dt if l.startswith('sci.'+t+'.')][:10]
        doc+=f"## {u} (Class {L[1]}) {s['name']}\n{note.get(L,'')}\nCovers: {s['covers']}\n"
        if board.get(u): doc+="Board points to deliver: "+" | ".join(board[u])+"\n"
        doc+="\nExisting units on the topic:\n"+"\n".join("- "+x for x in tt[:30])+"\n\nDeep truths nearby (do not repeat):\n"+"\n".join("- "+x for x in dts)+"\n\n"
    open(f'app/content/writer/pipeline/batch/batch2{g}_packet.md','w').write(doc);print(g,len(doc))
