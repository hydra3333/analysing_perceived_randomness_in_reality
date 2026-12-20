# Makes the ratified copy of the exit-order specification (RAT-191; 20 December 2026): v0.2 with its status lines
# changed and the reviewer's non-blocking points of its focused recheck (dec802c7) taken in. No algorithm changes.
# Run from the repository root: python -I -B exchange/CLAUDE_WEB_TOOLS/exit_order/make_v0_3.py
from pathlib import Path

SOURCE = Path('exchange/Claude_Exit_Order_Specification_v0_2_20261220.md')
TARGET = Path('doc/Predictive_Randomness_E29_E30_Method_Specification_v0_3.md')

EDITS = [
    ("""\
# The exit order: a short specification of the first-out contrast (E_29) and the cross-number exit link (E_30)
""",
     """\
# Method specification v0.3 (RATIFIED, RAT-191): E_29 First Out and E_30 Exit Link (the exit order)

**Status: RATIFIED by the project owner as RAT-191** (20 December 2026, 21:49, decision log entry 1333: "yes ratify
per your joint recommendations"), with D1(i) both forms, D2(i) two catalogue families (E_29 `FIRST_OUT_V1`, E_30
`EXIT_LINK_V1`, the names as proposed) and the five differences of section 9, after the reviewer's FINAL PASS
(`exchange/ChatGPT_Exit_Order_Specification_Focused_Recheck_20261220.md`, commit `dec802c7`). **v0.3 is v0.2 with
these status lines and the reviewer's non-blocking points** (the independence of section 3.1 a sufficient
hypothesis; the 52-draw extension of the counterexample; the two-route E_22 statement of section 4A citing the
recheck; section 5's "neither moved" an observation near chance), made by Claude on Opus with
`exchange/CLAUDE_WEB_TOOLS/exit_order/make_v0_3.py`. No algorithm changed. **No build is authorised:** the build,
its review and its runs each need the owner's separate word. v0.2 stays in `exchange/` as passed.
"""),
    ("""\
**Version:** v0.2, 20 December 2026. **Written by:** the Claude web chat, as the project's designer and coder.
**Status: for the reviewer's focused recheck, then for the owner's ratification and decisions (section 8).** No code
is written. No build is authorised (RAT-187 B). **Model:** written on Opus 5.5 (the owner's Fable allowance ran out
at 15:49 today). **Reviewer, please stay extra vigilant.**
""",
     """\
**Version:** v0.3 (from v0.2 of 20 December 2026). **Written by:** the Claude web chat, as the project's designer
and coder, on Opus 5.5 (the owner's Fable allowance had run out). (v0.2's status: for the reviewer's focused recheck,
then the owner's ratification; superseded above.)
"""),
    ("""\
- Your decisions are in section 8, and the differences are in section 9. Ratifying makes this a specification. It
  builds nothing.
""",
     """\
- **Ratified (RAT-191)** with D1(i), D2(i), the two variant names and section 9's differences (section 8). It
  builds nothing: the build, its review and its runs each need your separate word.
"""),
    ("""\
Prepending independently ordered
  draws extends it to 52 draws.
""",
     """\
Prepending 49 independently ordered
  copies of 456 extends it to 52 draws and keeps the 1/3. Independence is a sufficient hypothesis for the proof, not
  a necessary one: some dependent orders also give means of nought.
"""),
    ("""\
- Checked with the installed modules: E_22 at lags 1 and 1 to 4 with both routes, E_31 PREV and LAST with both routes,
  and frequency, all identical across each pair, and E_31 all nought.
""",
     """\
- Checked with the installed modules (v0.2 output section 1): E_22's two routes at lags 1 to 4, its first route at
  lag 1 against the exact reference, E_31 PREV and LAST with both routes, and frequency, all identical across each
  pair, and E_31 all nought. The reviewer's recheck (`dec802c7`) added E_22's second route at lag 1: both routes
  agree at both lag settings, for both examples and both barrel sizes. The two-route statement rests on both.
"""),
    ("""\
- **Each responds in its own world, and neither moved in the other's.** Each asks its own question.
""",
     """\
- **Each responds in its own world, and neither moved in the other's** (an observation near chance in those
  simulations). Each asks its own question.
"""),
    ("""\
## 8. Decisions for the owner (after the reviewer's focused recheck)
""",
     """\
## 8. The owner's decisions (RAT-191, decision log entry 1333)

**Decided on 20 December 2026 at 21:49: "yes ratify per your joint recommendations"**: ratified; D1(i); D2(i); the
variant names as proposed; section 9's five differences approved. The options as they were put:
"""),
    ("""\
## 10. For the reviewer (focused recheck)
""",
     """\
## 10. For the reviewer (focused recheck; answered: FINAL PASS, `dec802c7`)
"""),
]


def main():
    text = SOURCE.read_bytes().decode('ascii').replace('\r\n', '\n')
    for old, new in EDITS:
        assert text.count(old) == 1, old[:60]
        text = text.replace(old, new)
    data = text.replace('\n', '\r\n').encode('ascii')
    for number, row in enumerate(data.split(b'\r\n'), 1):
        assert len(row) <= 120, (number, len(row))
    TARGET.write_bytes(data)
    print(f'{TARGET}: {len(data)} bytes')


if __name__ == '__main__':
    main()
