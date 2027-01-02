"""PCF (R-062), step 7a, part 3: one fault after another is planted in a copy of DB/PCF, and the tests must notice each.

As part2_planted_faults.py, whose way of trying one is used, for the report, its place in the command and the documents. The page itself is
tried in a browser: part3_page_against_sql.py. Nothing is changed in the repository. In the cloud, with gcc.
Run from anywhere:   python3 -B part3_planted_faults.py"""
from concurrent.futures import ThreadPoolExecutor

import part2_planted_faults as part2

REPORT, RUN, BASE, WORDS = 'pcf_report.py', 'pcf_run.py', 'pcf_database.py', 'pcf_documents.py'
TESTS = {REPORT: 'test_pcf_report.py', RUN: 'test_pcf_run.py', BASE: 'test_pcf_run.py', WORDS: 'test_pcf_report.py'}
# (the file, what is there, what is put in its place, what that means)
FAULTS = (
    (REPORT, 'others = numbers - 2 * SEVEN + right', 'others = numbers - 2 * SEVEN', "luck's supplementaries are counted wrongly"),
    (REPORT, 'for _ in range(draws):\n        whole', 'for _ in range(draws - 1):\n        whole', 'luck has one draw too few'),
    (REPORT, '- SEVEN * shares.mean(axis=1).sum()', '- shares.mean(axis=1).sum()', 'a lead is measured from the wrong middle'),
    (REPORT, 'tuple(rules.CIRCLES).index(circle), share, seed)', 'tuple(rules.CIRCLES).index(circle), seed, share)',
     'equal ones do not go by the order of the loops'),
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
    (REPORT, ' and held.recipes[one][SHARE] in WHOLE[rules.SHARE]]', ']', 'a later share is in the figure named beforehand'),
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
    (REPORT, 'sorted(ours, key=lambda its: (-its[by], -its[then]))[:IN_THE_TEXT]', 'sorted(ours, key=lambda its: -its[2])[:IN_THE_TEXT]',
     "the text's second list is the first again"),
    (RUN, '            for book in books.values():\n                book.finish()\n    finally:', '    finally:',
     'a run is never finished'),
    (RUN, 'if go_on(books, sources, lists, settings, say):\n',
     'if go_on(books, sources, lists, settings, say):\n            [book.finish() for book in books.values()]\n',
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
)


def main() -> None:
    missed = 0
    part2.TESTS.update(TESTS)
    with ThreadPoolExecutor(2) as several:
        for (file, _, _, what), (passed, test) in zip(FAULTS, several.map(part2.tried, FAULTS)):
            missed += passed
            print(f'{"NOT NOTICED" if passed else "noticed"}: {file}: {what}' + ('' if passed else f'\n    {test}'), flush=True)
    print(f'{len(FAULTS)} faults planted, one at a time; {missed} not noticed')


if __name__ == '__main__':
    main()
