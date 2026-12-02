# E_41 speed side project: the GMP trial

2 December 2026. Written by the Claude web chat (Opus) at the owner's request (decision log entries 593 to 596; stage 6
shared document, turns 40 to 42). For the reviewer's reading first; then for the owner to run, on his own go.

## What it is

E_41 (Context-Tree and Compression Prediction, RAT-122) is exact and slow: almost all its time goes on reducing very
large fractions. This trial asks whether gmpy2 (Python's binding to GMP, the standard C library for big numbers)
gives **exactly the same answers, faster**. It runs E_41's own living code twice in one process, unchanged: once as
it is (with Python's `fractions.Fraction`), once with the one name `Fraction` bound to `gmpy2.mpq`. It compares every
score as an exact ratio, the float the engine would publish (bit for bit) and the ranking, for both of E_41's
routes, on invented draws only, and times them.

**What it does not do:** it changes nothing in DEV, QA or PROD, in their environments or in the project's
dependencies; it reads no results and no real draws; it uses no network (the one download is the install step
below, which you run yourself); it writes no file. Adopting gmpy2 in the project would be a separate decision of
yours, after review.

## Files (all in `exchange\CLAUDE_WEB_TOOLS\e41_speed\`)

- `e41_gmp_trial.py`: the trial.
- `requirements_e41_gmp_trial_win_cp315.txt`: one line, `gmpy2==2.3.2` with the SHA-256 of its official Windows
  wheel for CPython 3.15 x64; pip installs that file or nothing.
- `scratch_e41_integer_weights.py`: the first idea (exact, but slower; not part of the trial).

## Running it (Windows, a plain command window, not "Run as administrator"; each step on your go)

The trial gets its own throwaway environment in `D:\DELETE_ME\e41_gmp_trial\`, made from the same Python 3.15.2 as
DEV's. DEV's own environment is only used to start Python; nothing is installed into it. **That folder must be new
(or one you know was made for this trial and nothing else):** if it already exists and you are not sure what it is,
stop and choose another name, changing it in every command below; never reuse an environment of unknown origin.

1. Pull the repository as usual (this brings the three files; nothing else changes).

2. Make the throwaway environment (a few seconds):

       mkdir D:\DELETE_ME\e41_gmp_trial
       "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -m venv D:\DELETE_ME\e41_gmp_trial\.venv

3. Install gmpy2 2.3.2 into it, from its official wheel only (about 1.2 MB; the one network step):

       set PIP_CACHE_DIR=D:\DELETE_ME\e41_gmp_trial\pip_cache
       D:\DELETE_ME\e41_gmp_trial\.venv\Scripts\python.exe -m pip install --only-binary=:all: --require-hashes --no-deps -r "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\exchange\CLAUDE_WEB_TOOLS\e41_speed\requirements_e41_gmp_trial_win_cp315.txt"

   It should end `Successfully installed gmpy2-2.3.2`. If pip says the hash does not match, stop and paste it.

4. The quick check (a few seconds; exactness on the small cases only):

       D:\DELETE_ME\e41_gmp_trial\.venv\Scripts\python.exe -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\exchange\CLAUDE_WEB_TOOLS\e41_speed\e41_gmp_trial.py" --backend gmp --quick

   Expected last line: `RESULT: SAME on the small cases ...`.

5. The full trial (about one to two minutes on this workspace's measurements; provisional, not yet tried on Windows):

       D:\DELETE_ME\e41_gmp_trial\.venv\Scripts\python.exe -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\exchange\CLAUDE_WEB_TOOLS\e41_speed\e41_gmp_trial.py" --backend gmp

   Expected last line: `RESULT: SAME everywhere ... GMP <n> times as fast.`

6. Paste the whole output of steps 4 and 5 to Claude.

7. Afterwards, when you choose, remove the throwaway folder yourself (for example in Explorer), after checking that
   it is `D:\DELETE_ME\e41_gmp_trial` and holds only `.venv` and `pip_cache`. No removal command is given here.

## Reading the output

- Each case line ends with `route 1 GMP SAME; route 2 GMP SAME` (and the toys with `hand answer SAME`).
- `RESULT: DIFFERENT ...` (exit code 1): stop. Nothing about speed is claimed; paste the output.
- `FAIL: ...` (exit code 2): gmpy2 is missing (with `--backend gmp`), of another version, or will not load. Paste it.
- The header names the Python, the backend with its GMP version, and E_41's core with its SHA-256, so the result says
  exactly which code it is about.
- Each case is run three times (the long cases), the two backends taking turns to go first; every repeat must give
  the same exact answers, or the result is DIFFERENT.
- The times are the calculation plus the conversion of every score to the float the engine would publish (the
  median of the repeats). They are not the time of a whole research job.
- The peak memory line is the whole process, both backends together, GMP included: not a comparison of the two.

## What the result decides

Nothing by itself. If it is SAME everywhere and clearly faster, the two AIs bring you one short recommendation:
whether gmpy2 is worth a new dependency for E_41, and how it would go in (with review, your approval, DEV first). If
it is not clearly faster, E_41 stays as it is.
