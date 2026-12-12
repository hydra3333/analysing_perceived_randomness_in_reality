# RAT-169: the list of differences, for the owner's approval (v0.6)

13 December 2026. Written by the Claude web chat on Opus 5.5. It continues the RAT-168 list
(`exchange/Claude_RAT168_List_Of_Differences_v0_5_20261212.md`), whose lines stand, and adds two, from B3's STOP at
its step B3 (decision log entries 1074 and 1075). The paper that carries them is
`exchange/Claude_Integrated_Design_S7_Release_Receiver_Checklists_v0_7_r5_20261213.md`, where each changed place says
"(RAT-169)". The owner gave his GO for the correction at 09:28 (entry 1075).

**The rule (the owner, entry 1036):** every paper put to him for approval carries a short plain list of each place
where it differs from something he decided or was shown before; he approves that list, not only the paper.

## G. Changes from B3's STOP (entries 1074, 1075)

26. **A paused folder may also hold the dependency script's record.** The receiver takes a folder as paused when it
    holds only what the pause put in, the settings and `.venv` the owner made, and now also `transitory_data` (where
    the tree's own dependency script writes its record as it fills the `.venv`). Anything else still refuses (was:
    the record made the folder unrecognisable, so a pause followed exactly could not be resumed).
27. **The pause's last instruction names a new command window** for running the install again, because
    `create_venv.bat` leaves the `.venv` active in its own window (was: "run the same command again").

END.
