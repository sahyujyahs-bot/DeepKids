# Web-checking claims in board chapter items

You get a worklist (JSON): each row is one item in a chapter file (`file`, `day` = the day's `n`, `item` = index in that day's `items`) with its text. Check the factual claims in it (dates, "first to", who did/found/invented what, numbers, "scientists say").

1. Use web search (`mcp__Parallel_Search__web_search` or WebSearch, load with ToolSearch `select:WebSearch,mcp__Parallel_Search__web_search`). Group related claims into one search. Prefer encyclopaedias, museums, universities, government and science-agency pages. Do not fetch pages unless excerpts are unclear.
2. If a source supports it: leave it. If sources disagree or only say "about", reword to match what sources say (e.g. "about", "around", "some historians say"). If wrong or you find no support: fix it to what sources say, or remove that sentence. Keep each item's other text, and keep at least 3 `stick` and 3 `deep` items per chapter and every `ref` item.
3. Plain full sentences. Do not touch anything that has no factual claim. Do not edit steps, titles or other files, and never change the item's `k`/`tag`/`ref`.
4. Edit with a short python script (load JSON, change strings, write back `indent=2, ensure_ascii=False`). Then run `python3 app/build/validate_pack.py <each edited file>`; it must print OK.
5. Report file: one line per change: `<file> | day N | was: <short> | now: <short> | source: <url>`. Claims you checked and left: no line. Final message: just "done, N changes".
