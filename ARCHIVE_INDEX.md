# What the tidy of 1 December 2026 removed

On 1 December 2026 the repository's tree was tidied (decision log entry 541; ratified as RAT-108). Nothing was
deleted from the history. Every removed file is in the commit tagged before_tidy_20261201 (36daa67).

To read a removed file (this changes nothing; the preferred way):

    git show before_tidy_20261201:<path>                 print one file
    git show before_tidy_20261201:<path> > <elsewhere>   save a copy outside the repository's tree
    git log --all -- <path>                              its history

To restore a removed file (this is not reading: it writes the file back into the working tree and stages it, a
change to the repository that needs the owner's approval and is then committed like any other change):

    git checkout before_tidy_20261201 -- <path>

The exact list of what was removed, rule by rule, is exchange/Claude_Tree_Tidy_Removal_List_P1_v0_3_20261201.txt
(2,613 paths, as ratified; no path was added at the GO). In short: the first system's software, launchers and data
stubs (the top-level src/, tests/, deploy/, archive/, source_data/, transitory_data/); GAIS/; review/; superseded
documents in doc/ (older handovers and registers, the first system's designs, the old METHOD_TEMPLATE/); and copies
of code and data in exchange/ (archives, diffs and the code in work-package copy folders). Every message and
written file in exchange/ is kept; so are results/, a_p_r_i_r_DEV/ and the runner's folder. Five files were kept by
name at their paths (four scientific reference scripts, three of them under review/, and the README that explains
one); the list's header names them.

In a_p_r_i_r_DEV the same tidy retired the two tools that compared it with the first system, and their 8 tests
(their comparisons had said SAME); they too are readable from the tag.
