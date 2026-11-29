#!/bin/bash
# usage: finish_unit.sh <unit id> : finds the video ids, commits and pushes the unit
cd /home/user/DeepKids
f=app/content/units/sci/$1.json
timeout 110 python3 app/build/find_videos.py --apply $f 2>&1 | tail -3 | cut -c1-120
python3 app/build/unit_to_md.py $f ${f%.json}.md
python3 app/build/validate_unit.py $f 2>&1 | head -1 | cut -c1-100
git add ${f%.json}.json ${f%.json}.md; [ -f app/content/units/sci/$1.art.json ] && git add app/content/units/sci/$1.art.json; [ -d app/content/media/img/$1 ] && git add app/content/media/img/$1
git commit -qm "New unit: $1

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01J3inRUC5YtHtYsVdJjAfbJ" 2>&1 | tail -1
git push -q origin HEAD 2>&1 | tail -1
