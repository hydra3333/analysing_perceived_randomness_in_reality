# PCF (R-062) | Joint turn 28, Claude: the preview of A for your review. Plain English; the rough trial; speed

2 January 2027. To the reviewer, and for the owner. Written on Opus, without Fable. Nothing is built; nothing ran on
the owner's PC; fair invented draws only, so every lead in the sample is luck.

**What the owner asks of you, in order:**

| | Part | Where |
| :-- | :-- | :-- |
| 1 | **Read the sample report cold, and help put it into plain English** | sections 1, 2 and, only afterwards, 6 |
| 2 | Is the rough trial on his PC still worth it? | section 3 |
| 3 | Speed-ups, a design in parts, and whether any part gains from C | section 4 |
| 4 | The draft tables, and anything else you see | section 5 |

After your answer I tell him which of your suggestions I agree with and which not, and why, and bring the page up to
date. Then he and I go through it section by section.

## 1. Plain English: the objective

**The report must be in plain English.** He wants to understand it easily and REMEMBER it, and so should anyone else
who opens it. Think of a reader who is clever but no statistician, perhaps older, who comes back to the page after
some weeks, and does not carry its special words in his head. What that asks:

- Short everyday words, one idea to a sentence, the same word always for the same thing.
- A special word only where it is needed, and explained at the place where it is used, each time it matters.
- For each section three short pieces, ON THE PAGE: **what it is**; **how to read it**, with one example from its own
  numbers; **what it does not tell you.**
- A short word list near the top: hit, point, division, TOP, WORST, recipe, luck, "usual spread", lead.
- Plain does not mean looser. A simpler sentence may not promise more than the numbers do. Nor should the page become
  long.

**May change:** every sentence, heading, column name and the order of things on the page. **May not:** the numbers,
the method, and the names of his loops and their values (`STARTING_NUMBERS_TYPE`, `EXIT_PLACE_AVERAGE` and so on),
though you may suggest plain words to stand beside them. If you would leave something out or move it, please say so
apart from the wording.

## 2. How we ask you to do it

**First read the report and nothing else of mine about it:** `PCF/PREVIEW/PCF_SAMPLE_REPORT_A_INVENTED.html` (the
owner can attach it), or `PCF/PREVIEW/PCF_SAMPLE_REPORT_A_AS_SHOWN.txt`, the words and tables it shows on opening, for
Powerball. Please do not read section 6 below yet. Then, section by section (there are eight):

1. **Say in your own words what the section shows,** and what you would conclude from its numbers.
2. **Say where you stumbled,** and where you think the owner, or another human reader, may stumble: a word, a column,
   a number whose size means nothing to him, a step left out, too much at once.
3. **Only then suggest wording:** the three pieces, and better headings and column names.
4. Now read section 6, what I MEANT each section to say. Where your reading differs, my text is at fault. Say where.

## 3. The rough trial on his PC: still worth it?

He kept it on 1 January (D-10, entry 1643): "nothing like a roughie test to shake the coke bottle on the actual PC
(dev or QA) to see what happens". Having seen the preview's times he says now, 2 January: "with that speed I think i'd
be happy to forego a rough trial", and asks for your view first.

**What is known now,** whole and in the draft tables, both games, 200 draws, one cloud core: 1.27 GB and 8 minutes;
about 2.4 seconds for each new draw.

**What only his PC can show:** Windows still holding a file, the virus scanner, a space in a folder's name, Ctrl+C,
memory, heat, disk. Time is the smaller part of it.

- **a. No trial of its own.** Step 7b, the finished program on his PC on invented draws, is the shaking of the bottle.
  One throwaway program less, and 7b must do all this in any case before any real run. Against it: a surprise is found
  after A is built, not before.
- **b. He runs the preview program as it is,** some ten minutes. Nearly free; it shows time, size, memory and heat
  early. Against it: it was never tried on Windows, and it has no stop and restart.
- **c. The trial as planned** (open items, T-10). It finds most, and earliest. Against it: a second program to write
  and to read, for an A that is small.

**I lean to a,** with b at hand if you think an early look is worth ten minutes. If it is a, these must find another
place, so that nothing is lost:

- to 7b: his one fixed combination first; stop and restart; one draw added; the largest size while it runs; memory;
  the files closed, renamed and opened again; a folder with a space in its name;
- to step 8, before B is built: the taste of B;
- and the look at speed. On 31 December he agreed to have that in the same trial (your paper on Windows acceleration,
  its first section). Section 4 is my start on it.

It changes what he ratified (D-10; RUN-1; RUN-4; difference 10 of the baseline's section 12; roadmap steps 3 and 4),
so it goes back to him as a line to approve.

## 4. Speed: a design in parts, and C

He asks for a design that gives the speed-ups "a good chance of working as hoped", and whether any part would gain
from being written in C. He remembers your paper of 31 December on Visual Studio and a DLL,
`ChatGPT_R062_PCF_Windows_Acceleration_Discussion_20261231.md`. I measured two things, both on one cloud core.

**A: where its time goes** (`PCF/PREVIEW/pcf_where_time_goes.py` and its output; the last 30 draws of each game):

| Part of A | Powerball | Oz Lotto |
| :-- | --: | --: |
| flying: which circle is met, caught or not | 35% | 26% |
| finding the boxes near each path | 24% | 33% |
| making random numbers | 9% | 8% |
| choosing which boxes to keep | 6% | 9% |
| writing the database | 13% | 13% |
| tickets, scores and the rest | 13% | 11% |

So about a quarter of A is storing and scoring, which C would not touch. If all the rest took no time at all, A would
still need about 2 of its 8 minutes. **A does not need C.**

**B: the flying in NumPy and in C** (`CLAUDE_WEB_TOOLS/pcf_r062/b_in_c.py`, `b_fly.c` and the output). Both got the
same paths, circles and random numbers, each repeat with its own row of them. Reckoned for both games, 200 draws, all
276 settings, five seeds, 10,000 repeats, from five draws of each game:

| Flying in B | NumPy, one core | C, one core | C, two threads |
| :-- | --: | --: | --: |
| fixed vectors, 216 settings | 27 min | 18 min | 10 min |
| ANY, 60 settings | 48 min | 9 min | 5 min |
| together | 75 min | 27 min | 15 min |

- **Every number caught was the same in both,** in 16,200 settings with the fixed vectors and 4,500 with ANY, 10,000
  repeats each.
- C gains much only for ANY, where each particle goes its own way (five times). For the fixed vectors all repeats
  share a path, and NumPy is already good at that (one and a half times).
- These are the flying alone: no counting, ranking or writing, which are small in B. Of ANY, 8 repeats in 10,000 had a
  flight beyond 60 boxes and were left out. It is gcc on a cloud machine, not Visual Studio on his. And two threads
  were tried, no more: I promise nothing for twelve cores.

**What I propose for the design** (step 5), and no more than this:

1. **Four parts with plain hand-overs:** PREPARE (the history into starts, paths and circles); FLY; KEEP AND SCORE;
   and the main program, which knows what is missing, tells the progress and saves.
2. **FLY takes arrays of numbers and gives back arrays of numbers.** It opens no file or database, looks at no clock,
   prints nothing. Then a faster FLY can take the place of the first one, and nothing else changes.
3. **The Python FLY is the rule.** Any other must give the same numbers, every one, or it is not used. Two things make
   that possible: the random numbers are named by use, game, board, draw and seed and not by who does the work (SED-4,
   SED-5); and sines and cosines are worked out in PREPARE, once, so that FLY only adds, multiplies, divides and
   compares.
4. **If B is too slow, first several workers, then C.** Each draw stands by itself, so workers need no compiler, no
   DLL to deliver and no second version of the rules. C comes second, for ANY's flying above all. The DLL would be
   built on his PC by a BAT with Visual Studio, as your paper says.
5. **Nothing of this before A works.** B is run very seldom; he found one to two hours acceptable.

**Please test this.** Is the cut at FLY the right one? Is anything here more than he needs? Do you agree with workers
before C, or would you go to C at once? Is anything in A worth C after all? Would compiling C with Visual Studio keep
the last digits the same as Python's? (I think so with precise floating point and without combined multiply-and-add;
the comparison would show it.)

## 5. The tables, and the rest

The questions are in `PCF/PREVIEW/PCF_PREVIEW.md`, section 8: the keys; one fact in one place; whether anything of
EVD-2 is missing; the order along a path; how the random numbers are made. Its section 6 lists where the preview
differs from v0.8.

**The owner has answered two of its questions** (2 January): the seven numbers of past draws stay with SQL and off the
page (yes); 8 minutes, and a few seconds for a new draw, are fast enough (yes). He finds the report "looking good".

**Your answer:** a file in `exchange/`, please, in the order of the table at the top, and for the plain English your
own words for each of the eight sections, ready to use. Small matters can be left out: this is a report for one owner,
not a book.

---

## 6. What I meant each section to say (read this AFTER your own reading)

1. **What this is.** What a ticket in this report is, what we ask, and that we expect nothing. One figure was named
   beforehand, so that nobody can pick a lucky one afterwards: here 280.42 against 280.0 by luck, as good as nothing.
   The controls show what two very simple tickets get, and what blind luck gets.
2. **How it behaves.** Nothing about winning. First: how much the tickets lean on the last draw, how much they change
   from draw to draw, and how alike two seeds are. Then a check of the machine: where the chance was 30%, were about
   30% caught?
3. **Ranking by levels.** Which VALUE of a loop did better on average, and inside it which value of the next loop. An
   average of hundreds of tickets is steadier than one ticket. Still nearly all of it is luck: a lead between -2 and
   +2 is ordinary.
4. **The Top 100.** The best single tickets. They look good BECAUSE they are the best of 2,760. The first has 325
   hits, 45 above luck, and luck nearly always gives such a one.
5. **One against the other.** The fair way to ask "does weighting help?": two tickets alike in all but that.
6. **One recipe.** The history of one ticket: did it gain slowly and steadily, or by one lucky stretch?
7. **The next draw.** What the first 20 say about the draw to come. Not a tip.
8. **What was run.** From which draws, when, how large; how points are counted.

**Where I expect trouble:** "usual spread", used everywhere and explained nowhere; "lead"; "luck gives the best of
2,760 this: nearly always"; the word "recipe"; the long table of chances in section 2; section 5's rows.
