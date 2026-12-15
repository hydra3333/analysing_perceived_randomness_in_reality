# Operations manual - where it is

The operations manual of the research system is kept in one place, beside the software it describes:

    a_p_r_i_r_DEV/OPERATIONS_MANUAL.md

That file is the master, in Git: edition 1 ratified as RAT-70 (decision log entry 404), edition 2 as RAT-71
(entry 406); edition 4, the concise edition, is in use under RAT-165. `Install_Release.bat`, and
`Copy_From_Backup.bat` with `software` or `both`, put a copy at the root of a QA or PROD tree, so each tree holds the
edition last installed there. Edit only the master; an edit reaches QA and PROD by `Make_Installable.bat INFRA`, a
release (`Make_Release.bat`) and its install, and makes nothing again.

The candidates and the reviewer's review it came from are in `exchange/`
(`Claude_Operations_Manual_v0_1_20261128.md`, `..._v0_2_...`, `ChatGPT_Operations_Manual_v0_1_Review_20261128.md`,
`ChatGPT_Operations_Manual_Expanded_Research_Appendices_DRAFT_20261128.md`).
