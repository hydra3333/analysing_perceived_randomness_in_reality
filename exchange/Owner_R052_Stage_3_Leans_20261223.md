# R-052 stage 3: the project owner's leans on the open questions (23 December 2026)

Recorded by the Claude web chat at 10:32, from the owner's message of 10:29. **These are his leans, in his own words,
and not his ratification.** The questions are those of paper A v0.3 (D1 to D9, F1) and paper B v0.3 (E1 to E9, F2,
F3), in the short form Claude gave him to fill in. Long lines are wrapped for the records' 120 characters; no word is
changed. Claude's reading of them, and what it checked, is in decision log entry 1390.

```text
MY LEANS ON R-052 STAGE 3 (leans, not ratification)
Edit after "LEAN:". "ok" = lean to the recommendation. Add any comment you like.

D: THE DATABASE (paper A v0.3)

D1. How is each variant identified?
    Rec: by its name, e.g. E_002/RECUR_MEAN_ALL_V1 (not a number)
    LEAN: can we have no special characters or spaces ? Only dashes and underscores ? In this example the "/" could
      be a "-".

D2. How are a method's many measures stored?
    Rec: one wide row per draw, variant and TOP/WORST, plus the tall view
    LEAN: robust lean yes

D3. How are a draw's numbers stored?
    Rec: one row per number, plus a view showing the draw on one line
    LEAN: four things 
    (1) a drawn_order field - eg sequential number 1..n denoting the order in which the numbers were drawn
    (2) for OZLOTTO a "is_supplementary" flag True or False denoting if the number was a supplementary; 
    (3) for Powerball "is_powerball" flag True or False denoting if the number was a powerball
    (4) if we need one table definition for both (probably best to make everything else look at one table name eg
      common named views), then include both flags in the table definition
    (5) a view for powerball and a view for OZLOTTO, 
    (5.1) powerball with records like like: key, as_drawn_ball_1 ... as_drawn_ball_n, powerball_ball
    (5.2) OZLOTTO with records like like: key, as_drawn_ball_1 ... as_drawn_ball_n, as_drawn_supp_ball_1 ...
      as_drawn_supp_ball_n

D4. What naming pattern do we use?
    Rec: table acronym first; rankings like trk_RANKING_MR7_MAIN_Z
    LEAN: ok like that; open to suggestions about views eg perhaps also prepend "v_" ?

D5. How are exact fractions kept?
    Rec: the exact fraction as text, beside an ordinary number
    LEAN: ok, perhaps named as the number appending "_FRACTION" or something ?

D6. Is the build time stored inside the database?
    Rec: yes, only as a label matching the file name
    LEAN: ok

D7. Where does my research live?
    DECIDED: in the game's own database; for non py queries etc I will probably save the sql's in individual files,
      I wonder if I can later call them from the cmdline tool ?

D8. Each score record repeats the draw's numbers. Keep every copy?
    Rec: no; check they match, then store them once
    LEAN: ok, marked in as-drawn order as mentioned earlier

D9. Where do the field descriptions live?
    Rec: in a table inside the database
    LEAN: 
    hmm, unsure ... how would it me populated, from a txt file or a py or sql ? I assume tables and views also have
      brief descriptions ?
    I wonder about the size impact on DB size given the number of fields and tables and views; probably only a few
      MB. Perhaps store as both txt file and in DB and choose later ?

E: DELIVERY AND USE (paper B v0.3)

E1. Where does the software live?
    Rec: in DB, delivered by a changed installer; no engine change
    (needs my formal decision at ratification)
    LEAN:  in DB folder

E2. How do I approve it in DEV?
    Rec: with the existing Make_Installable.bat INFRA
    LEAN: or did we already decide Make_Installable.bat DB with associated separate processes ? IIRC we already
      decided that or close to decided it ?

E3. Do we ship the SQLite shell?
    Rec: not at first; I can add it myself; decide after the trial
    LEAN: yes we ship them; IIRC there were at least 2 "portable" tools not only the cmdline sql one ?

E4. Do tree backups include my databases?
    Rec: yes; the trial measures the cost
    LEAN: ok

E5. When software is copied from a backup, is the DB software copied too?
    Rec: not in the first version; the build says if the two don't match
    LEAN: yes it is, there will be cases of a last-resort manual "full restore" into empty root folder tree so we
      need it like that

E6. Which database does a command use?
    Rec: only the one I name
    LEAN: nearly ok. if DB have datetime appended in filenames is it possible to default to the latest if not
      specified ? none = error.

E7. How do we try the i5?
    Rec: with a scratch copy, installing nothing
    LEAN: it is another prod; we install it like we would on 3900X prod (via make_installable DB) after trying
      QA/PROD on 3900X?

E8. Does Claude Code's rulebook change?
    Rec: yes, three lines: it can't read my databases or run these commands on real trees, only on scratch ones
      (needs my ratification)
    LEAN: yes Claude Code needs to be able to read-only read real trees DEV QA PROD including any py/sql/etc files
      and the DBs too.
    I don't know about running the loader, very probably yes in order to create fresh test DBs so I suppose
      read/write to DBs unless write is limited to scratch ones ?

E9. What are the files called?
    Rec: the names in paper B section 3, as a starting point
    LEAN: ok

F: ADDED THIS ROUND

F1. One ranking CSV is absent, stale or faulty?
    Rec: leave that one out, say what why where loudly, load everything else
    LEAN: ok

F2. May DB_QUERY.bat change the database unless told otherwise?
    Rec: yes; add --readonly for SQL I didn't write
    LEAN: ok

F3. Saving back from memory finds the file changed on disk meanwhile?
    Rec: don't overwrite; I save as a new file with datetime stamp in format as previously agreed (yes the
      DB-internal timestamp will be wrong)
    LEAN: ok

ANYTHING ELSE:
nothing yet
```

END.
