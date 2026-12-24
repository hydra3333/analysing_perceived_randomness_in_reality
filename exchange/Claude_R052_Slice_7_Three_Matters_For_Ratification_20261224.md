# R-052: three short matters for the project owner's yes (24 December 2026)

Written by the Claude web chat, with slice 7. **Nothing here installs, releases or runs anything.** None of the three
holds up the build; the first is needed before the local runner's first R-052 task on the owner's PC.

## A. The local runner's rulebook, v0.11

**The question:** ratify `exchange/Claude_Local_Runner_Rulebook_v0_11_Candidate_20261224.md` as the rulebook?

**Why:** paper B, section 10.3 (RAT-193) proposed four lines for his ratification, so that the runner can try the
database's commands in scratch trees and never touch a real tree's databases. The candidate is v0.10 with those lines.

**What changes, each in one line:**

1. Rule 5: never read a database or a build report in the repository, a clone or the real DEV tree, nor his own files in
   `DB` unless a task names one. The project's `DB` files may be read as software.
2. Rule 7(b): the five `DB_` commands are never run against a real tree.
3. Rule 7(c), by the words it already has, and section 2A item 5: they may be run in a scratch tree when a task names
   them; the shell and the Python command only with what the task names.
4. Section 2A item 3: a backup ZIP that he himself has put under `D:\DELETE_ME\` may be unpacked there into a scratch
   tree, with fresh settings.

**Where it differs from what he was shown (paper B's four lines):**

- QA's place is corrected from `T:` to `G:`, in two places. (He moved it; the rulebook had not followed.)
- Rule 7(b) also gains today's names of six commands (`Make_Release`, `Install_Release`, `Copy_From_Backup`,
  `Retire_Method`, `Reinstate_Method`, `Run_Studies`). It named only those they replaced. The effect: they too are
  forbidden against a real tree by name, and a task may run them in scratch trees, which the trial of the delivery on
  Windows needs. Rule 9 already forbade the acts themselves.

**Checked by reading only:** no line of the permission settings (`.claude\settings.json`) refuses the five commands
under `D:\DELETE_ME\`. The first task will show it on the PC.

**Recommendation: yes.** Alternative: the four lines and QA's place alone; then the native test of an install and a copy
would need another change later.

## B. The file-form standard: two additions

**The question:** ratify this amendment to `doc/FILE_FORM_STANDARD_v0_2.md` (section 3's list), as already built?

> - **SQL (`*.sql`), the project's own:** project text like Python code: UTF-8 without a signature, no NUL, **CRLF**. >
- **The two SQLite programs shipped with the results database's software,** `DB\system\tools\sqlite3.exe` and >
`DB\system\tools\sqldiff.exe`: **binary,** by those two exact paths. There is no general rule for `.exe`: any other is
>   refused and named, as before. > - The checker covers the project's files. The owner's own files in `DB`, and every
database, are outside this standard.

**Why:** the standard says a new kind of file is added by his recorded decision; paper B, section 10.1, says the same.
`deploy/file_form.py` has had both since the build's first slices.

**Differences from paper B 10.1: none.**

**Recommendation: yes.** On his yes it goes into `doc/` as a short amendment beside the UTF-8 one.

## C. One narrow rule of the delivery: when a file may be removed

**The question:** accept this change to paper B, section 6.4 (RAT-193)?

> A project file that the tree's record names and the new project set no longer brings is removed, **except where that
> record does not hold the whole approved set and the file there is not, byte for byte, the one the record gives. Such a
> file is left where it is, and the plan names it.**

**Why:** the reviewer found (S6-1) that a damaged record could name a file of his own as the project's, and an install
would then delete it (after a backup). With this rule only the project's very own bytes can be removed on such a
record's word.

**What it costs:** after a file of his has really taken a project file's place, a project file that he had also edited,
and that the project later drops, stays behind until he deletes it. The plan tells him. In every ordinary case, an
edited project file that is no longer supplied is removed, as RAT-193 says.

**Recommendation: yes. It is built already, because the safe side is to leave a file alone;** if he prefers RAT-193's
words exactly, it is one condition to take out.
