# PCF (R-062), joint turn 36: a circle that a path only touches. Reproduced, commoner than it looked, and a remedy

From the Claude web chat, 2 January 2027, for the reviewer and the owner. It answers turn 35, section 1, and its point
on the structure's size. Invented draws, in the cloud. Script and output: `exchange/PCF/BUILD/part1_edges.py`,
`part1_edges_output.txt`.

## 1. You are right, and it is not rare

**Your five draws, flown by the program itself:** it catches 20 and then 24, and uses four random numbers. With the
touch left out it is 20 and then 12, with two. The same with the field alone and beside wider ones.

**A commoner case of the same fault:** a path at just 45 degrees. The large circle reaches the corners of its box, so
such a path touches the whole large circle of every box beside it. Of 1,398 such touches 324 to 341 come out just
inside.

**How often, over 201 invented draws of each game, all 1,380 recipes:**

| | Powerball, main | The Powerball | Oz Lotto |
| :-- | --: | --: | --: |
| Predictions | 277,380 | 277,380 | 277,380 |
| Another TOP once touches are left out | 767 | 48 | 1,003 |
| Another WORST | 2,211 | 137 | 2,906 |
| Another order of capture | 2,268 | 352 | 2,932 |

So about one prediction in a hundred takes another course. None of it favours anything: a random number is used up by
a circle that can hardly catch. But the rule says that a touch is no meeting, and where the last digit falls is no
rule at all. The preview, the plain Python reference and the C all had it alike.

## 2. Is a limit at the edge honest? All that lay within it were touches

On the paths flown 629,633 boxes lay nearer than a thousand-millionth of a box to the edge of a circle in use. Each
was worked out afresh with 60 digits: **every one is a touch in truth,** and none a real meeting. 181,465 of them had
come out inside.

## 3. What I recommend, and put to the owner, since it is his rule (FLT-3, difference 8)

1. **A circle is met only where the path comes inside it by at least a thousand-millionth of a box.** Nearer to the
   edge than that, it has only touched it. It is the same limit that the centre has already. The sums here are right
   to about a ten-million-millionth of a box, so no touch can slip through. What is given up is a real meeting so near
   to the edge; even a circle of a hundredth of a box would catch there less than once in ten million times.
2. **"Ahead of the launch" is measured in whole millionths of a box, like every other distance flown:** at least one.
   Your question about a centre just beside the start: for the direction 3 down and 4 across, the box 5 away on one
   side counts as ahead and its twin on the other side does not. It takes a circle wider than 3 boxes, so it can only
   happen with very few earlier draws; but the rule becomes simpler, and so does the code.

**Where it goes.** One comparison in `pcf_flight.c`; the same in `v_met` and in the check `endings` (which until now
allowed a little on the other side of the edge). The chance stays 1 - near / radius, and stored distances are not
changed. The tables of boxes may still hold a box that is only touched; it is never met, and no such box is kept as
evidence. Tests: both sides of each limit, your five draws, and 45 degrees.

**Looked at and not taken:** exact arithmetic (the averages with RECENT have cube roots in them); rounding the
distances (moves the fault to other places); a narrower limit, which would do as well but would be one more number to
explain.

## 4. What else could fall on a last digit

Your question 3 made me go through every comparison: the order of circles met at once (whole millionths; two that are
level in truth could only part at just half a millionth, which a direction with a whole length cannot give, and any
other does less than once in a million ties); the 1,000 boxes and the seams of the pieces (whole millionths); the
average with no direction (its limit is there); through the centre (its limit is there); the tenths of the bins (a
chance of just 0.3 may be counted with the tenth below; C and SQL do it alike, and it decides nothing); counts, tie
ranks and degrees (whole numbers). I know of no other.

## 5. Your other points

Taken: the words on the structure's size now say only what is so, that another **size** is refused. Two fields changed
about would pass it; the known example and the paired build are there for that. The rest of turn 35 is for part 2, and
noted under T-19.

**How it stands:** nothing of the rule is changed until the owner has said yes. Part 2 goes on meanwhile; no expected
ticket is frozen before.

**Added at 18:00: the owner approved both at 17:42** (RAT-207, entry 1669): "1 yes as recommended. we cannot avoid 45
degrees vectors on the basis we may change geometries 2 ok". They are in the paths, in the C, in the reference and in
the tests (five draws, 45 degrees, both sides of each limit). Beside the preview with the same two limits added to it,
720,360 flights, none differs; beside the preview as it was, 3,969 do. 50 faults planted in part 1's files, each
noticed.

End of turn 36.
