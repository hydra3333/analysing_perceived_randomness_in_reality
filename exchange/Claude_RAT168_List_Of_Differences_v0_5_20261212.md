# RAT-168: the list of differences, for the owner's approval (v0.5)

12 December 2026. Written by the Claude web chat on Opus 5.5. It continues the RAT-167 list
(`exchange/Claude_RAT167_List_Of_Differences_v0_3_20261212.md`), whose twenty lines stand, and adds five. The owner
approved these five in principle on 12 December 2026 at 21:50 (decision log entries 1060 and 1061), with the
reviewer's qualifications. This version records them for ratification with the paper that carries them,
`exchange/Claude_Integrated_Design_S7_Release_Receiver_Checklists_v0_7_r4_20261212.md`, where each changed place
says "(RAT-168)".
**v0.5 (12 December 2026, 22:39, entry 1063):** after the reviewer's focused review of the correction round, line 22
made truthful (the folder is this command's own; a failed removal is said), line 23 narrowed for the owner's option
(a), line 25 names the baseline's line; the papers are now S7 v0.7 r4 (changes "(RAT-168)" and "(RAT-168 r4)") and
the baseline v1.4 r1 candidate
(`exchange/Predictive_Randomness_Integrated_Requirements_Baseline_v1_4_r1_CANDIDATE_20261212.md`).

**The rule (the owner, entry 1036):** every paper put to him for approval carries a short plain list of each place
where it differs from something he decided or was shown before; he approves that list, not only the paper.

## F. Changes from the consolidated B2 review (entries 1060, 1061)

21. **One extraction of a backup per command.** A copy, and `--check` with a tree, unpack the backup once, in stage
    1; stage 2 uses that folder and does not check or unpack the ZIP again. Every other check is still made in
    stage 2 (was: stage 2 checked and unpacked the backup again). Stage 2 accepts only a `STAGED_` folder beside its
    own release. The owner accepted ordinary trust in it between the stages, with no token or protocol.
22. **That folder is removed when the command ends,** whatever the outcome: a copy, `--show`, `--check`, a pause or
    a refusal. The command makes it for itself, beside the release folder (not inside it), and removes only that
    folder, once; if the removal fails, it says so and names the folder for the owner to delete. An abnormal end may
    leave it, and no housekeeping is added (was: `STAGED_...` left after a copy for the owner to delete).
23. **Refusals help.** Where Install_Release, Copy_From_Backup or Make_Release is given missing or wrong words, or a
    prerequisite is not met, it names the fault and then gives one shared text for that command: numbered steps of
    the whole operation with a complete example command (was: a usage line, or the fault alone). (Option (a), the
    owner, 22:39) The steps come once the command's Python program has loaded; a refusal before that (no Python, a
    missing start file, too old a Python) names its own remedy and points to the manual's section 11, and DEV's
    launcher of Make_Release and dev_command's early refusals (accepted in B1) are unchanged.
24. **Advice on releases.** The manual advises using the latest approved release and keeping release ZIPs in a
    transfer folder on each PC. It is advice only: nothing checks it, and older releases stay usable for recovery
    (was: any valid unpacked release, with no advice).
25. **Package consistency.** The receiver and Make_Release check each listed package's version and warn of extras.
    They do not themselves verify that the packages' dependencies are consistent; the dependency script does that
    when a `.venv` is built, and with VERIFY. Exact versions do not of themselves prove consistency, so this is a
    proportionate choice, stated truthfully (was: S7's "nothing inconsistent" in the receiver's test of a `.venv` at
    its list). The baseline's REQ-21 gains one line saying so (v1.4 r1, marked "(RAT-168)"); the dependency
    script's failure rules are unchanged.

**Not differences** (they carry out what was already ratified, and are listed so that nothing is hidden):
- stage 2 refuses unless it runs on the target's own `.venv` Python (entry 934; B2-B02);
- the plan is worked out again under the lock, and a difference refuses (S7 step 3; B2-B03);
- a change of the installed record alone is backed up first (S7 step 3; B2-B04);
- the check of a backup shows the facts S6 lists, including each game's last draw and the instance word (B2-B05; the
  owner confirmed the last draws at 21:45);
- a copy of data alone warns of extra packages (L2; B2-C01);
- a job that cannot be started after a change keeps the lock (S8; B2-C02);
- wording corrections (B2-C03).

END.
