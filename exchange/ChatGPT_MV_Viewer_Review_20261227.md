# Study MV — independent viewer review, 27 December 2026

Reviewed a9a5c82d, entry 1503, against Claude's joint concept v0.3, especially sections 2–3, 7 and 9. **PASS for the owner's first viewing with the approved ranges on the normal project databases.** Minor findings below. No reason to delay that viewing. No authority to open the reserve early or run a separate study.

## First viewing and boundary

Use a fresh output filename per game and phase. Check MADE and the real banner for Powerball mains 1144–1446 (303) or Oz Lotto mains 1474–1634 (161). Begin with invented movies. Discuss sightings before the owner uses WHOLE_HISTORY. Any desired independent historical check belongs before revealing the tail. The later unlock remains the owner's decision already recorded. A failed export can leave an earlier file at the same path. Do not open that as though the new export succeeded.

draws_as_movies.py requests readonly=True. The project's db_session uses SQLite mode=ro on disk and db_find checks the build game. The exporter reads metadata including the database endpoint, bounds the MAIN query in SQL and embeds only the selected rows. The exact final WHOLE_HISTORY word is required for the whole export. Disabling a display limit cannot recover absent rows. All of them refers to the data in the page. from/to clamp to those data, movement stops at hi, and the saved note gets the active limits and endpoints from D. No wrap morph. No per-draw reserved data found in a fresh first-view export. Notes are free text outside that guarantee.

**MV-1, low, note provenance.** The browser storage key and download name distinguish only game. With a common storage area, a whole-history note can reappear when reopening the first page, even though that page has no such draw. I reproduced this with shared simulated storage after generating both phases. This does not expose unseen future draws during a clean first look. Separate keys and download names by game and phase, preferably including actual bounds. Keep existing notes available for manual saving. The note captures the current range but the page does not restore a playback range from it. Save the text file before switching. Record PERCENT_FILL (85% in my test, absent from the note), phase and effective invented seed. The seed control currently displays raw values while generation floors and clamps them. Normalise the displayed seed on change.

**MV-2, low, completeness.** A database ending one draw early succeeds because last is the minimum of the build endpoint and the cutoff. The screen reports the actual range. The first draw, count and barrel limits also come from metadata. For the agreed first viewing prefer refusing a short database or explicitly flagging a partial export. Check the game, start and 7-of-35 or 7-of-47 before claiming a complete first viewing. Existing tests derive their expected cut from the production constant. Pin the two approved ranges independently and test missing ends and a gap.

## Rendering and interpretation

The initial layouts, p=10, radius 1/sqrt(2) box, K=.07, margin .16, darker shade, single field, even-odd fill and sorted minimum-distance pairing agree with the intended (b).B1 presentation. The tangent fix gives 180 included subpixels for a single stationary circle at every valid position in both default layouts. The sampled contour is approximate. A nonblank canvas is no proof of holes or a guarantee about every intermediate contour. Add the four-cardinal ring as a visual regression example if editing the drawing.

**MV-3, low, display.** Section 7.8 implies a bare occupied-box view. Zero in-betweens gives hard cuts. Switching both layers off leaves a numbered grid with no occupancy marks. Clarify the paper and either label that state or show occupied squares there if the owner wants that option. Keep the between-draw indicator prominent. A merger or split during interpolation depends on the pairing even if it looks natural. Only endpoints show actual sets. A short reminder beside the canvas would help.

The default is 14 intervals, nominally 0.70 s. At 1 fps with these settings it takes 14 s per draw. Zero extra hold and zero intermediates gives one draw per second. Label time as nominal. The animation advances at most once per callback and resets its clock each step, so some frame rates will run slowly. Check that the changing position text does not shift the canvas at narrower widths. That is a browser check to make, not an observed defect.

## Evidence

Read both viewer files, check_viewer.py and check_page.js and their saved outputs, plus the relevant db_session and db_find paths. Claude reports 14 export checks and 14 browser checks per game. Both check scripts print failure counts without setting a failing exit status for ordinary failed assertions. Read the output or set a nonzero status on failure.

My reproducible check is exchange/CHATGPT_WEB_TOOLS/movies/check_mv_review.py (2bea1980) with check_mv_review_output.txt (57132378). Linux, invented SQLite data in memory with query_only, actual exporter functions and inline JavaScript under Node with stub controls, canvas and shared storage. Independently fixed cutoffs. Altering only later draws left both first pages identical and changed whole pages. Both stopped at the approved end after an excessive range request. Tested the shade alpha buffer and note generation. REAL in this output means the viewer's database mode using invented fixtures.

Local Chromium had a launcher but no executable. I did not independently render in a browser, verify file-origin storage behaviour, run the BAT or installed database path, use Windows or read any real results. No viewer changes. No further study or build.
