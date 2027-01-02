"""PCF (R-062), step 7a, part 3: one fault after another is planted in a copy of DB/PCF, and the tests must notice each.

As part2_planted_faults.py, whose way of trying one is used, for the report, its place in the command and the documents. The page itself is
tried in a browser: part3_page_against_sql.py. Nothing is changed in the repository. In the cloud, with gcc.
Run from anywhere:   python3 -B part3_planted_faults.py [the number of the first one to plant, from 1; without it all]"""
import sys
from concurrent.futures import ThreadPoolExecutor

import part2_planted_faults as part2

REPORT, RUN, BASE, WORDS = 'pcf_report.py', 'pcf_run.py', 'pcf_database.py', 'pcf_documents.py'
MEMORY, RANKINGS, RULES = 'pcf_memory.py', 'SQL/02_rankings.sql', 'pcf_rules.py'
TESTS = {REPORT: 'test_pcf_report.py', RUN: 'test_pcf_run.py', BASE: 'test_pcf_run.py', WORDS: 'test_pcf_report.py',
         MEMORY: 'test_pcf_memory.py', RANKINGS: 'test_pcf_report.py', RULES: 'test_pcf_rules.py'}
# (the file, what is there, what is put in its place, what that means)
FAULTS = (
    (REPORT, 'others = numbers - 2 * SEVEN + right', 'others = numbers - 2 * SEVEN', "luck's supplementaries are counted wrongly"),
    (REPORT, 'for _ in range(draws):\n        whole', 'for _ in range(draws - 1):\n        whole', 'luck has one draw too few'),
    (REPORT, '- SEVEN * shares.mean(axis=1).sum()', '- shares.mean(axis=1).sum()', 'a lead is measured from the wrong middle'),
    (REPORT, 'FROM v_recipe ORDER BY recipe', 'FROM v_recipe ORDER BY kind, share, recipe',
     'the recipes are not in the order of their IDs'),
    (REPORT, 'np.flatnonzero(held.its[end, recipe, -1]) + 1', 'np.flatnonzero(held.its[end, recipe, -2]) + 1',
     "the next draw's tickets are the last draw's"),
    (REPORT, '>= 0).all(axis=1))', '>= 0).any(axis=1))', 'a recipe without a ticket for every test draw is compared'),
    (REPORT, 'SUM(flt_launch > 1)', 'SUM(flt_launch >= 1)', 'every flight counts as launched again'),
    (REPORT, '(SEVEN - kept) * (SEVEN - again)', '(SEVEN - kept) * SEVEN', "luck's share of the other numbers is wrong"),
    (REPORT, 'held.kinds.index(FREQUENCY), :held.marked]', 'held.kinds.index(LAST), :held.marked]',
     'the numbers drawn most are those of the last draw'),
    (REPORT, 'if other == rules.ANY and other_one[START] == rules.LAST_DRAW:', 'if False:', "LAST_DRAW's ANY has no match"),
    (REPORT, "if 'unweighted' not in held.recipes[one][CIRCLE]", "if 'unweighted' in held.recipes[one][CIRCLE]",
     'the figure named beforehand is of the other circles'),
    (REPORT, ' and held.recipes[one][SHARE] in WHOLE[rules.SHARE]]\n', ']\n', 'a later share is in the figure named beforehand'),
    (REPORT, 'np.lexsort((-then, -by))', 'np.lexsort((-by, -then))', 'the leaders lead by the other score'),
    (REPORT, 'so_far[by][:, at - 1], so_far[then][:, at - 1]', 'so_far[by][:, at], so_far[then][:, at]',
     'the draw itself chooses the leaders that play it'),
    (REPORT, 'int(counts[1:].argmax()) + 1', 'len(counts) - 1 - int(counts[1:][::-1].argmax())', 'of two equal Powerballs the higher'),
    (REPORT, 'SUM(run_last_draw < prd_tgt_number)', 'SUM(run_last_draw <= prd_tgt_number)',
     'a ticket made after the result counts as made before it'),
    (REPORT, 'if str(one) not in asked[run[0]][loop]]', 'if str(one) not in asked[1][loop]]',
     'what was left out is told of the first run'),
    (REPORT, 'sorted(known[loop] - asked[1][loop]', 'sorted(known[loop] - asked[run[0]][loop]', 'what came later is not told'),
    (REPORT, 'making.unlink(missing_ok=True) ', 'pass ', 'half a ZIP is left'),
    (REPORT, 'ranked = sorted(ours, key=lambda its: (-its[by], -its[then]))', 'ranked = sorted(ours, key=lambda its: (-its[2], -its[3]))',
     "the text's second list is the first again"),
    # the points of the reviewer's turn 41
    (REPORT, 'able = [row for row in ours if tickets[row[-1], row[1]]]',
     'able = sorted(ours, key=lambda row: (-row[2], -row[3]))[:limit]; able = [row for row in able if tickets[row[-1], row[1]]]',
     'leaders without a next ticket take the places of others'),
    (REPORT, "'leaders': min(LEADERS, 2 * len(held.whole))", "'leaders': LEADERS", 'two entries are called a hundred leaders'),
    (REPORT, "*favourites_lines(one, ours, limits['FAVOURITES_OF_THE_BEST'])", '*favourites_lines(one, ours, LEADERS)',
     "the text does not go by the lists' number of leaders"),
    (REPORT, '    if len(threes) != due:\n', '    if not threes:\n', 'a part of the match stands for the whole'),
    (REPORT, 'if len(its) == len(BY_HISTORY)]', 'if its]', 'a three with a vector missing counts as whole'),
    (REPORT, '        return None\n    return round(float(((shares', '        return 0.0\n    return round(float(((shares',
     'nothing to measure is shown as an ordinary lead'),
    (REPORT, "str(keys.index(key) + 1)", "str(ranked.index(row) + 1)", 'equal ones do not share a place in the text'),
    (REPORT, 'keys[IN_THE_TEXT:].count(keys[:IN_THE_TEXT][-1])', 'False', 'equal ones beyond the cut are not told'),
    (REPORT, 'matched(held, START, this, other))\n', 'matched(held, START, other, this))\n', 'the starts are compared the wrong way round'),
    (REPORT, ".encode('utf-8', 'backslashreplace')", ".encode('ascii')", 'a letter of a path stops the report'),
    (REPORT, 'SINGLE_{mark_of(games[0])}_{last}', "SINGLE_{databases[0][0].stem[13:26]}_{last}", "the ZIP's name goes by the file's name"),
    (RANKINGS, 'FROM v_total JOIN (SELECT exp_last_marked - exp_first_marked + 1 AS whole FROM experiment) ON draws = whole\n      WHERE',
     'FROM v_total\n      WHERE', 'the ranking has an entry without every test draw'),
    (RANKINGS, 'ON draws = whole\nWHERE', 'ON draws <= whole\nWHERE', 'a group has an entry without every test draw'),
    (RANKINGS, 'WHERE place <= 100\nORDER BY place;', 'ORDER BY place LIMIT 100;', 'equal ones at the cut are lost'),
    (RANKINGS, 'AVG(v_total.hits) DESC, AVG(v_total.points) DESC', 'points DESC', 'the groups are in another order'),
    # the recipes' IDs, asked for by the owner on 2 January 2027
    (RULES, '{LAST_DRAW: 1, MOST_DRAWN: 2, LEAST_DRAWN: 3}', '{LAST_DRAW: 1, MOST_DRAWN: 3, LEAST_DRAWN: 2}',
     "an ID becomes another recipe's"),
    (RULES, 'round(100 * self.share)', 'int(100 * self.share)', 'two shares of the circle have one ID'),
    (RULES, "FRESH_IN_ENGLISH if seed == FRESH_SEED else ENGLISH[SEED].format(seed)", 'ENGLISH[SEED].format(1)',
     'the words leave the seed out'),
    (REPORT, 'np.searchsorted(self.ids, recipes)', 'np.searchsorted(self.ids, recipes) - 1', "tickets are laid out as another recipe's"),
    (MEMORY, 'return (held - shared) * os', 'return held * 0 + os', 'the memory is not looked at'),
    (MEMORY, 'self.seen.setdefault(process, []).append(size)', 'self.seen.setdefault(0, []).append(size)',
     'the workers are not told apart'),
    (MEMORY, "if self.wanted:\n            self.seen", "if True:\n            self.seen", 'it looks though he does not want it'),
    (MEMORY, '{known[-1]:,.0f} at the last', '{known[0]:,.0f} at the last', 'the last figure is the first one'),
    (RUN, '                    memory.look()\n', '', 'the main program is not looked at after each draw'),
    (RUN, 'memory = pcf_memory.Memory(check_memory)', 'memory = pcf_memory.Memory(True)', 'the switch does nothing'),
    (RUN, '            for book in books.values():\n                book.finish()\n    finally:', '    finally:',
     'a run is never finished'),
    (RUN, 'if go_on(books, sources, lists, settings, memory, say):\n',
     'if go_on(books, sources, lists, settings, memory, say):\n            [book.finish() for book in books.values()]\n',
     'a run is finished before its report is there'),
    (RUN, '[(book.path, book.base) for book in books.values()]', '[(book.path, book.base) for book in books.values() if book.unfinished()]',
     'the report has only the game with something new'),
    (RUN, 'found[path] = [pcf_database.SINGLE, game, pcf_source.REAL, pcf_database.FIVE]', 'found[path] = None',
     'REPORT takes a file for what its name says'),
    (RUN, 'if asked.kind == REPORT:\n', 'if asked.kind == REPORT and not pcf_flight.check_flight():\n', 'REPORT needs the C file'),
    (RUN, '        said.append(line)\n', '', 'the ZIP does not have what the screen said'),
    (BASE, "if base.execute('SELECT 1 FROM run WHERE run_ended IS NULL').fetchone() or not", 'if not',
     'a database that is not finished is reported'),
    (WORDS, '    if odd:\n', '    if False:\n', 'a column without words passes'),
    (REPORT, "if len(ENDS) * len(one['levels']) != there:", 'if False:',
     'what luck did with 44 averages is told where there are fewer'),
    (REPORT, "return [*found, 'The figure puts many", "return found if threes != threes_due else [*found, 'The figure puts many",
     'without the match, the figure named beforehand does not say what it can hide'),
)


def main() -> None:
    missed, faults = 0, FAULTS[int(sys.argv[1]) - 1 if len(sys.argv) > 1 else 0:]
    part2.TESTS.update(TESTS)
    with ThreadPoolExecutor(2) as several:
        for (file, _, _, what), (passed, test) in zip(faults, several.map(part2.tried, faults)):
            missed += passed
            print(f'{"NOT NOTICED" if passed else "noticed"}: {file}: {what}' + ('' if passed else f'\n    {test}'), flush=True)
    print(f'{len(faults)} faults planted, one at a time; {missed} not noticed')


if __name__ == '__main__':
    main()
