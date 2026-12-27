"""AV, step 1: are the movements the movie shows the ones the study counts? For check_movie_pairs.js: the study's own
pairing (DB/AV/av_rules.links) of every two draws running of a page made by DB_MOVIE from INVENTED databases.
Run: python3 -B movie_pairs.py <DB_MOVIE.html> > pairs.json"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'a_p_r_i_r_DEV/DB/AV'))
import av_rules         # noqa: E402

games = json.loads(re.search(r'const GAMES = (\[.*\]);', Path(sys.argv[1]).read_text(encoding='ascii'))[1])
found = {}
for game in games:
    history = av_rules.History([draw[1:] for draw in game['draws']], game['numbers'])
    for layout in av_rules.layouts(game['numbers']):
        for way in av_rules.PAIRINGS:
            back, _ = av_rules.links(history, layout, way)
            # for each draw after the first: {number: the number it came from}
            found[f'{game["game"]} {layout.name} {way}'] = [
                {int(now) + 1: int(history.mains[t - 1][back[t][k]]) + 1 for k, now in enumerate(history.mains[t])} for t in range(1, len(history))]
print(json.dumps(found))
