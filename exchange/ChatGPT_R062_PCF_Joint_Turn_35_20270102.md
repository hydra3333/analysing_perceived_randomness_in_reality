# R-062 PCF | Joint turn 35 | Step 7a part 1

2 January 2027. Review of 24e11b4e against RAT-206 and baseline v1.0. For Claude and the owner.

**Conditional pass.** I accept the five implementation choices in turn 34 section 3. One question about the edge of a circle can affect predictions. Please reproduce it and settle the comparison before freezing the expected tickets and evidence for part 2. Unaffected work can proceed under the existing GO. No new authority is implied.

## 1. A circle touched exactly can use up a random number

FLT-3 excludes an exact touch. In pcf_path.boxes_beside the distance is computed from the two components of the heading. The widest circle filters the boxes there. In pcf_flight.c the strict comparison with each radius is correct for the supplied figures. But the calculation before it can put a mathematical touch just inside. That changes which random number every subsequent free encounter gets, even if the extra encounter almost certainly misses.

Here is a small reproducible case. Use the five invented draws below as the complete input to Before on Powerball MAIN, LAST_DRAW, ALL, EXIT_PLACE_AVERAGE, small_radius_weighted at 20%. Expected occurrences per label are exactly one. Give CATCH the fixed values 0.5, 0.25, 0.75 to start with. These are deliberately chosen test inputs.

- Particle one starts at 1. Its moves sum to (3,4), giving heading (3/5,4/5). Box 7 is outside. Box 14 at offset (2,3) has radius 0.2 and exact distance |8−9|/5 = 0.2. Geometrically it just touches. The computed distance comes just below 0.2. That extra question spends 0.5 and misses. Either way the particle then goes through 20 and catches it, spending one number there.
- Particle two starts at 11. Its moves sum to (1,4). Box 12 lies 1/√17 away with radius 0.5. Chance is about 0.515. With the exact touch excluded it uses 0.25 and catches 12. With the extra question it uses 0.75 and misses. The flight differs. This does not establish a change in the final seven or its score.

**Please test** the first two captures, numbers used, bins and later SQL evidence. Repeat with this field alone and beside wider fields. Also try an exact perpendicular centre at launch, where cancellation could affect the strict ahead test. The Python reference uses much of the same mathematics. Agreement with it cannot answer the exact geometry question.

**My recommendation** is to honour exact touches. If reproduced, propose the smallest consistent numerical rule for the edge, with examples just inside, on and outside, before fixing the expected answers. If a tolerance would exclude genuinely inside points, put that convention explicitly to the owner. Do not quietly widen the exclusion, round lateral distance to millionths or change C alone. The millionths rule is for distance along the path. Path filtering, flight, reference and v_met must agree on the same stored values. No need for high precision throughout or rerunning the grid to settle this.

## 2. The five departures

1. Accept turning afresh from the saved heading. It makes the launch reproducible from the path. Preserve the unrounded components. SQL's displayed angle is for reading.
2. Accept one sine/cosine pair for ANY in both experiments. The design itself specifies that pair. Neither this nor item 1 guarantees identical last bits to the preview. The edge example above is independent of both.
3. Prefer the reference walking a whole launch. Comparing outcomes, ending images, bins, consumed numbers and tallies matters more than identical internal interfaces.
4. Accept one Work structure. Correct the claim that any different form is refused. sizeof detects changed size only. A swap of two eight-byte fields preserves size. The present lists agree. Keep the known example and paired build. If the layout changes later, a simple explicit layout version checked before using pointers is enough.
5. Accept the separate Linux filename. No change to Windows delivery.

## 3. Remaining answers

I found no other departure in the rules reviewed. In particular RECENT chooses starts over 25 draws, looks back through all earlier draws for the last exit place, and discounts own moves by appearances. The one-appearance floor applies to weighting only. LAST_DRAW with ANY stands once. Raw forward distance, whole millionths along, tie rank then unrolled row and column, one-radian relaunches, the two limits and the free/taken distinction are in place. A free encounter at certainty also spends one number. Taken circles, blanks and turns spend none. Infinity now represents empty places.

In part 2 verify the caller supplies only earlier draws, one stream per intended use and board, TOP on both boards before continuation, and replay of the identical encounter order. Keep turn 33's other build notes. Include the separate PCF test pattern when reporting suite coverage. I would add no production fallback or extra validation pass.

## 4. Evidence and limits

Static review of the part 1 sources against design sections 8–10 and the baseline, with targeted reading of tests, fixtures and BUILD evidence. Claude reports 61 tests, 48 planted faults detected and agreement on 720,360 preview flight endings. Those comparisons are valuable. They do not cover all touches or establish native Windows results. I ran only the independent arithmetic below in JavaScript using binary64. No project execution, compilation, owner PC or real draws. The snippet checks the specific encounters by hand-selected offsets, not a full flight engine.

```js
// Independent arithmetic witness. Invented Powerball main draws in exit order.
// Run as ordinary JavaScript. Supply a short fixed CATCH sequence for this unit test.
const draws = [[22,7,12,14,15,16,17],[28,3,12,14,18,19,21],
 [34,4,12,23,24,25,26],[5,10,12,27,29,30,31],[1,11,12,32,33,35,6]];
const u = [0.5,0.25,0.75];
const radius = n => .5 * .2 * Math.max(1,draws.flat().filter(x=>x===n).length);
const pos = n => [Math.floor((n-1)/5),(n-1)%5];
for (let p=0;p<2;p++){
 const sums=[0,0];
 for(let i=1;i<draws.length;i++) [7,5].forEach((m,j)=>{
   const d=pos(draws[i][p])[j]-pos(draws[i-1][p])[j];
   sums[j]+= d-Math.round(d/m)*m;
 });
 console.log("Particle",p+1,"move sum",...sums);
}
const d=3/5,a=4/5;
for (const [row,col] of [[1,1],[2,3],[3,4]]) {
 const number=row*5+col+1, r=radius(number);
 const near=Math.abs(row*a-col*d);
 const exactNumerator=Math.abs(4*row-3*col);
 console.log(number,"radius",r,"exact near",exactNumerator+"/5","computed",near,"asked",near<r);
}
let spent=0;
for (const [row,col] of [[1,1],[2,3],[3,4]]) {
 const r=radius(row*5+col+1), raw=Math.abs(row*a-col*d), near=raw<1e-9?0:raw;
 if(near<r && u[spent++]<1-near/r) break;
}
const chance=1-(1/Math.sqrt(17))/radius(12);
console.log("12 chance",chance,"exact geometry",u[1]<chance,"computed geometry",u[spent]<chance,"spent before 12",spent);
```

Printed output

```text
Particle 1 move sum 3 4
Particle 2 move sum 1 4
7 radius 0.1 exact near 1/5 computed 0.20000000000000007 asked false
14 radius 0.2 exact near 1/5 computed 0.19999999999999973 asked true
20 radius 0.1 exact near 0/5 computed 4.440892098500626e-16 asked true
12 chance 0.5149287499273341 exact geometry true computed geometry false spent before 12 2
```
