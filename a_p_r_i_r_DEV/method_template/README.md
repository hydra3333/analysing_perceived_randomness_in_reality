# The method template

A small, proven starting point for a new research method: copyable files that already work with the engine, and a
diagnostic that shows they do. The design is `Method_Template_Detailed_Design_v0_3_CANDIDATE_20261130.md` with its
ledger `Method_Template_Design_Decisions_Risks_And_Questions_v0_3_20261130.md` (RAT-101, decision log entry 521).
The other papers in this folder are its history.

Nothing here is part of the running system: this folder lies beside `src\`, so the engine never finds, imports,
fingerprints or installs anything in it. It reaches no tree but DEV, and only DEV's backups hold it.

## What is here

| File | What it is |
|---|---|
| `payload\E_990\...` (7 files, each ending `.txt`) | the copyable method: a family package, its shared calculation `core_v1.py`, its settings `variants.py`, and two variants, each a `method.py` and a `VARIANT.json`. The `.txt` ending keeps it inert |
| `diagnostic_cases.py` | the proof: cases that copy a method into a temporary invented tree and check each of its interactions with the real engine |
| `diagnose.py` | the command that runs the proof, or checks one living method |
| `METHOD_SPECIFICATION_TEMPLATE.md` | the outline of a new method's scientific specification |
| `..\tests\test_research_method_template.py` | the template's permanent test in the suite, and the pattern for a new method's own tests |

The payload's demonstration science is deliberately trivial: a number's score is how many of the latest 2
(`DEMO_LAST2_V1`) or 3 (`DEMO_LAST3_V1`) earlier draws hold it; the second variant also returns the counts divided by
3 as probabilities. It exists only so that every interaction can be checked against answers worked out by hand. It
is marked `TEMPLATE_DEMO_ONLY` everywhere, and must all be removed and replaced.

## Running the diagnostic (in DEV, with DEV's own Python)

    cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
    .venv\Scripts\python.exe -I -B method_template\diagnose.py template
    .venv\Scripts\python.exe -I -B method_template\diagnose.py E_009/EXP_DECAY_5_6_V1

- `template` proves the payload: 13 cases, each printed with what it observed and PASS or FAIL, ending
  `TEMPLATE PROOF PASS: all 13 cases passed.` (exit 0). A FAIL means the template or the engine has changed.
- `<family>/<variant>` is the **interface check** of one method in DEV's `src\methods`, read only, on invented
  draws: found, loaded, a forecast at its first target that its verify() accepted, the same when asked again, the
  same when later draws change, refused by verify() when a score is altered. One draw short of its minimum, where
  that is a legal target, what the method answers is reported, not judged. It prints its scope first: today's
  common interface (a score for every number, an optional probability vector, the `UNORDERED_SET` view,
  deterministic output) in the games the method declares. A method with another view is reported `NOT CHECKED`
  and fails: it needs checks of its own. It ends `INTERFACE CHECK PASS (not a proof of the science)` (exit 0),
  `FAILED` (exit 1), or `REFUSED` for a name that is not a variant folder (exit 2).

It takes seconds. It works in a temporary folder that it removes; it writes nothing to DEV, reads no real results,
never runs the results updater and makes no backup.

## Making a new method from it

1. **Specify it first** (`METHOD_SPECIFICATION_TEMPLATE.md`), and agree it. Get the family number and the variant
   names from the owner.
2. **Copy the payload into DEV's `src\methods`** in your working copy: `payload\E_990\` becomes
   `src\methods\E_0nn\`, each variant folder its own name, and drop the `.txt` from every file. Keep only the
   variants you need. Copy; never link.
3. **Adapt it.** Each function and constant is marked `KEEP` (the engine needs it as it is), `ADAPT` (keep its job,
   change its details) or `REMOVE AND REPLACE` (demonstration science). Change every identity together: the
   folders, `"family"` and `"variant"` in each `VARIANT.json`, the `helpers` list, `VARIANT_ID` in each `method.py`,
   the imports (`from E_0nn import core_v1`, `from E_0nn.variants import VARIANTS`) and `METHOD_ID` in `core_v1.py`.
   **`METHOD_ID` is the folder's number without its zero padding: folder `E_020` is method `E_20`.** Keep
   `minimum_earlier_draws` in `variants.py` equal to the number in each `VARIANT.json`. `VARIANT.json` cannot hold
   comments: its title and description must say what your variant is, and lose the demonstration's words.
4. **Replace the science** inside every `TEMPLATE_DEMO_ONLY` block: compute and, written a different way, verify.
   Remove every `TEMPLATE_DEMO_ONLY` mark. A probability vector is optional: return one only if your science gives
   real probabilities.
5. **Write its tests**: copy `tests\test_research_method_template.py` to `tests\test_research_method_E_0nn.py` and
   follow the instructions at its top: your own invented draws and answers worked out by hand, the generic cases,
   and your method's own known-answer tests with a planted fault for each rule. The generic cases assume today's
   common interface: both games, the unordered view without dates, a score for every number checked against a
   table of hand-worked scores by number, deterministic output, and a forecast at each target you give answers
   for. Where your specification differs, **adapt the invented draws or the case; do not simply delete a test that
   fails.** Delete a generic test only when your specification says its rule does not hold for your method, with
   a comment naming the test and quoting the specification. A rule that holds but is not yet proved keeps its
   test, failing, until it is.
6. **Check it**: the whole suite (the permanent guard in it fails while any file under `src\` still holds a mark of
   the demonstration, naming the file and line), and `diagnose.py E_0nn/<VARIANT>`.
7. **Commit it on `main` for the other AI's review.** The owner pulls only after the review passes: once pulled,
   DEV's next job computes the new method (its `I_AM_INSTALLABLE` flag only controls installing into QA and PROD,
   not running in DEV). It reaches QA and PROD only through `Make_Installable.bat`, `Make_Release.bat` and
   `Install_Release.bat` (operations manual section 11).

Passing the generic cases and the interface check proves that the method works with the engine. Only its own
known answers and an independent review prove its science.

## What the template does not cover

Documented, not built (design section 6.1): the drawn-order and paired views, stochastic methods with seeds, dates,
a native joint selection, stored probabilities, method diagnostics. When a real method needs one, it is designed
and proved in that method first, and brought into the template afterwards only if that is easy and useful.

## What the proof leaves to the engine's own tests

Of 41 faults planted in the proof's own code (decision log entries 522 and 523), 37 are caught by the proof itself.
One removes a backstop in `changed_score` that cannot fire while that function is right; its own test checks its
values. The other three remove checks that guard only against a change in the engine, which no fault in a method can
reach, and the engine's own tests cover them: the status the engine gives a target one draw short of a method's
minimum (reported here, not judged), whether a research job ends cleanly, and which files a variant's fingerprint
covers.

## Keeping it working

`tests\test_research_method_template.py` runs the whole proof in the suite, so a change to the engine that breaks
the template fails there. A change to an engine interface that a template comment describes is a reason to read
that comment again: the test catches broken code, not a wrong sentence.
