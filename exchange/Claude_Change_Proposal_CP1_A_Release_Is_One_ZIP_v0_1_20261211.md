# Change proposal CP-1: a release is one ZIP file (v0.1)

11 December 2026, 08:25. By the Claude web chat, **on Fable 5.2** (the owner switched the session to Fable for this
draft). A proposal to change the ratified design (RAT-163) in one place, at the owner's suggestion. It changes
nothing until the reviewer has examined it and the owner has ratified it (RAT-164 is free). No code, and nothing on
any PC. Build stage B2 (S7) has not been started, so nothing built is affected.

## 1. The owner's thought (08:18)

"Could we instead in principle for installer things perhaps rely on using a single zip rather than a folder?" His
sketch: the one ZIP holds a folder with the installer and the environment scripts; in the new tree's folder he
extracts that folder with Windows' own `tar`, builds `.venv`, and then the installer does the rest.

## 2. The proposal, in one paragraph

**A release is one ZIP file and nothing beside it.** The owner unpacks it, whole, anywhere outside a tree, with
Windows' own `tar` or any ordinary means, and runs `Install_Release` (or `Copy_From_Backup`) from the unpacked
folder. The installer's first act, before anything of any tree is read or changed, is to check the unpacked release
whole against the list the release carries and against DEV's approval. The release folder, the separate SHA-256
file, and the start programs' own unpacking of a release all go. Everything else in S7 stands.

## 3. What a release becomes

`Make_Release` writes one file, `RELEASE_<PC>_<yyyymmdd>_<hhmmss>.zip` (under a temporary name, renamed when whole,
never over an existing name). Inside it, one top folder of the same name:

```
RELEASE_3900X_20261214_101500\
    Install_Release.bat    Install_Release.py       a thin pair
    Copy_From_Backup.bat   Copy_From_Backup.py      a thin pair
    installer\             the receiver's code (standard library only; its own fingerprint)
    tree\                  the software exactly as it lies in a tree: the root pairs, the four environment
                           pairs, the manual, the example settings files, src\, each approved method and its mark
    RELEASE.json           the name, DEV's PC, the time; each part's fingerprint; every method's status
```

## 4. How it is used

**On any PC, once for each release** (two lines, in the manual; the transfer folder is any folder outside a tree):

```
cd /d D:\a_p_r_i_r_transfer
tar -xf RELEASE_3900X_20261214_101500.zip
```

**An established tree:** `RELEASE_...\Install_Release.bat G:\a_p_r_i_r_PROD`. As ratified: check, show the plan,
lock, back up, replace, verify, write the installed record, run the tree's job without fetching. It pauses for the
environment only if the release's Python or package list differs from the tree's.

**A fresh tree** (the owner's "environment first", which is the ratified pause, unchanged):
1. Make the empty folder, for example `G:\a_p_r_i_r_PROD`.
2. `RELEASE_...\Install_Release.bat G:\a_p_r_i_r_PROD`: it checks the release, puts in only the four environment
   pairs and the two example settings files, and says exactly what to do next.
3. Write `ENVIRONMENT.ini` from the example; run `create_venv`, then the dependency script.
4. The same `Install_Release` line again: it installs the rest.
5. The first ordinary `Run_Research`.

If the owner prefers his own order (copying the environment pairs out of the unpacked `tree\` folder himself, and
building `.venv` before the installer's first run), that ends in the same state and the installer accepts it:
nothing is built to tell the two apart.

**A copy from a backup:** `RELEASE_...\Copy_From_Backup.bat <backup.zip> <scope> <target>`, as ratified. A backup is
still checked and staged by the receiver itself (the one path-and-CRC check; no code from it is ever run).

**Check only:** `Install_Release --check` (no target) checks the unpacked release it runs from and says what it
holds; `Copy_From_Backup --check <backup.zip>` is as ratified for a backup. Neither changes anything.

## 5. What does the checking, now that the SHA-256 file is gone

The SHA-256 file's stated purpose (REQ-17): "It catches a wrong, damaged or half-copied ZIP. It is not protection
against a hostile archive."

| Fault | Caught by |
|---|---|
| A half-copied ZIP | A ZIP's list of contents is at its end: `tar` (or any tool) cannot open it |
| A damaged ZIP | `tar`'s own checksum of each file as it unpacks; and, whatever `tar` does, the installer's check below |
| A file missing, changed, added, or left over from another release in the same folder | The installer's first act: every part of the unpacked release (the installer's own files included) must have exactly the fingerprint `RELEASE.json` gives and the approval mark DEV made; a file the release does not list is a refusal. This is the byte-for-byte check S7 section 4 already makes; it now also serves as the check of the release itself |
| The wrong release | The plan names the release (from `RELEASE.json`, never from a name) with its time, before anything changes; an older one is refused without `--older`, as ratified |
| An installer run from inside its target, or a release unpacked into a tree | Refused in plain words: "unpack the release outside the tree" (an empty target is not empty; an established tree would hold unlisted files) |

**What is lost, said plainly:** a check of the ZIP file itself *before* it is unpacked, by something outside it. In
the ratified design that something was the start program lying beside the ZIP, which was itself checked by nothing;
so the first code to run was unchecked there too. The check is still made by a program and never by eye (RAT-161's
point), and it is stronger than before: it is of every byte against DEV's approval, after the last copy the files
will ever undergo. A hostile archive was never in scope, and still is not.

## 6. The count

- **Goes:** the release folder; the separate SHA-256 file and its comparison; the "release folder complete" check;
  the start programs' unpacking of a release, and their path-and-CRC check of a release (that one check stays, for
  backups only).
- **Comes:** two lines for the owner to type (or keep in a small BAT of his own); the refusal of a file the release
  does not list.
- **Unchanged:** the receiver's contract in seven steps; installs, statuses, copies and their scopes; the pause for
  the environment; the installed record; the checklists; the exit codes; `Make_Release`'s refusals; backups.

## 7. Considered and not taken

- **Extracting into the tree itself** (the sketch's literal form). In a fresh empty folder it is harmless. In an
  established tree it would replace software before anything had been checked, locked or backed up, and would leave
  the ZIP and the installer's files inside the tree, to be swept into every backup. Unpacking beside the ZIP keeps
  the ratified rule that nothing of a tree changes before the plan is shown and the backup made.
- **A separate "prepare" option.** Not needed: the installer's first run on an empty folder already is the
  preparation (the ratified pause).
- **The installer building `.venv` itself.** REQ-21 decided that the owner rebuilds the environment (it needs the
  network and his settings); not reopened.
- **Extracting only the installer's folder from the ZIP.** The installer would then need to be told where the ZIP is
  and unpack the rest itself; unpacking the whole ZIP once is one command fewer and one check fewer.

## 8. What would be reissued if this is ratified

| Document | Change |
|---|---|
| Baseline, REQ-17 | "Beside the ZIP, not inside it: a small file holding the ZIP's SHA-256..." becomes: "A release is one ZIP file and nothing beside it. It carries its own list of contents (each part's fingerprint). The installer checks the unpacked release whole against that list and against DEV's approval before anything of a tree is read or changed. This catches a wrong, damaged or half-copied ZIP; it is not protection against a hostile archive: you use only project-made releases you trust. No signing, no keys." |
| Baseline, REQ-18, first point (RAT-161) | becomes: "A release is unpacked by you, whole, into a folder outside every tree, by Windows' own `tar` or any ordinary means, and is then checked whole by its own installer, by a program and never by eye, before anything of a tree is read or changed: the same for a fresh tree, an existing tree and a PC with no tree. `Install_Release` and `Copy_From_Backup` (each a thin BAT with its Python program) are inside the release." The rest of REQ-18 (backups; no ZIP written over) stands |
| Baseline, appendix points 4 and 6 | reworded to match |
| The frame, points 7 to 9 | "a release is one folder" becomes "a release is one ZIP"; the start program's checksum and unpacking go |
| S7, sections 1 and 2; section 3's first line; section 6's fresh-tree and maintenance checklists | as sections 3 to 5 above |
| S6 | `transfer_root`: where `Make_Release` writes the release ZIP |
| S8 | the first install's wording; the `installer\` row of the table; S7's tests (the SHA-256 cases go; a release with a missing, changed or unlisted file is refused; a release unpacked into a tree is refused) |

S1 to S5 are untouched, and so is everything built so far.

## 9. Uncertainties

1. That Windows' `tar` tests each file's checksum as it unpacks is believed, not verified here. Nothing rests on it:
   the installer's check covers every byte.
2. Very long paths: a release unpacked deep in a long folder path could meet Windows' path limit for a method with
   a long name. The manual says to unpack in a short path; the installer's check would report a file `tar` failed to
   write as missing.
3. Unpacking by Explorer's "Extract All" makes one more folder level; the installer works from wherever it lies.

## 10. For the reviewer, and for the owner

**The reviewer:** please test this against REQ-16 to REQ-19 and REQ-23, the ZIP requirements, RAT-161 and your own
readings; say whether anything the SHA-256 file or the start program's unpacking protected is lost that matters;
and whether anything here is more than it needs to be.

**The owner, once the reviewer has answered (RAT-164):** two things are his, because he decided them before: (1) a
release is one ZIP, unpacked by him; (2) the separate SHA-256 file goes, replaced by the installer's check of the
unpacked release (amending REQ-17 and REQ-18 as RAT-161 left them). Claude recommends YES to both.

END.
