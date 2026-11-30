# Method specification: <family E_0nn> - <title>

The outline of a new method's scientific specification (the method template, design v0.3 section 6). Write it
before the code; it is what the method's own tests and its independent review check the code against. Delete
these lines of guidance as you fill it in. A heading that does not apply says so in one line.

## 1. Identity

Family number and title (from the owner); each variant's name and fixed settings; the date and version of this
specification.

## 2. The question and the idea

The scientific question in plain words. Which part is established mathematics, and which part is a speculative
hypothesis. How it relates to earlier methods (roadmap, R2 and its leads; overlap with an installed method, and why
this one is still worth having).

## 3. The calculation

The equations, exactly. What the method reads: the view (the numbers of each earlier draw as a set, without dates,
unless a different view is agreed), how much history, each game and each barrel (games are never pooled). What a
score means, and that higher is better. How exact ties arise and are kept. Numerical treatment: exact fractions or
floating point, rounding, any iteration and its stopping rule. Probabilities: only if they are real probabilities;
otherwise scores alone.

## 4. Earlier draws only, and determinism

What guarantees that only draws before the target are used (the engine gives nothing else; the method keeps
nothing between calls). Deterministic, or the seed policy agreed for a stochastic method.

## 5. The second, independent check

How verify() works the result out by a different route; what it compares.

## 6. Known answers

A few invented draws and the answers worked out by hand from this specification, never by the code: the table the
method's test file begins with. Include ties, and a change to an earlier draw that changes a score.

## 7. Refusals

When the method answers "too little history" (and whether it ever does); when its mathematics cannot give an
answer (it raises MethodFailed, saying what failed); which views, games or settings it refuses.

## 8. Tests and limits

The tests planned beyond the generic cases, each with its planted fault. A null or planted-effect study, if useful.
Computing time and size. Limitations, and an honest note of how the idea and its settings were chosen (they were
chosen with the history in view).

## 9. Dependencies and output

The files: family package, core, settings, variants, and any helper it declares. What a forecast holds. No other
registry, form or release step.
