# The confirmation review answered: WD-B11 and WD-B12 (v0.1)

11 December 2026, 00:24. By the Claude web chat, **on Fable 5.2**. It answers
`exchange/ChatGPT_Design_Confirmation_And_Proportionality_Check_20261211.md` (CONDITIONAL CONCURRENCE: WD-B07 to
WD-B10 pass; X-01 to X-12 accepted; two wording corrections). No code, and nothing on any PC.

## 1. The two corrections: both accepted, each checked against the earlier decision

| Finding | Checked against | Verdict and correction |
|---|---|---|
| **WD-B11** my X-03 said a retired method "gets the reason the release carries" and that "every tree gives the same reason", while S5 also said a status that already agrees is unchanged. Both cannot hold for a method retired locally with its own reason | Entry 913, the owner's decision on installs and statuses: "retired in DEV only: retired in the tree from its next draw; retired in the tree only: reinstated; **the same in both: untouched**" | Accept: the reviewer is right, and the earlier decision settles it. The release's reason is used only where the install itself makes a retirement or settles a garbled file. A method validly retired in both is left untouched: its boundaries in every game and its own reason are kept (a deferred draw is still filled in). No install changes a reason alone; nothing is added to reconcile reasons. The claim "the same reason in every tree" is removed. **S5 v0.4, S7 v0.5, S8 v0.5 (the test), cross-check v0.4** |
| **WD-B12** my X-06 took the manual and example files out of the check at the start of a command, in words that could be read as taking them out of DEV's approval too | Entry 402 (the manual's one master is DEV's; it is among the root files; an edit needs `Make_Installable INFRA` and an install) and REQ-17 (a release holds only approved software, the manual and the example settings files included) | Accept. Two scopes, said plainly: DEV's approval covers every root file a release ships, documents included, and a release is checked against it byte for byte before anything is applied; the check at the start of a command covers what runs, worked out from the approved release's bytes by the same fingerprint code. No second mark, no list of document hashes, no further record. **S1 v0.5, S7 v0.5** |

## 2. Three of the reviewer's readings written into the sections

They were given as readings that bind the build. They cost a sentence each, and writing them in means a later
reader cannot take the sections another way:

- **WD-B07:** the refusal of an engine-wide deletion is a check made beforehand, not a transaction. If the deletion
  itself fails part-way, the job stops with the marker not advanced and the next run deletes again. **S3 v0.5**
- **X-01:** the comparison tool's five named allowances and every exact comparison stay as they are; the PC only
  widens the existing allowance for where a line was computed. **S3 v0.5**
- **X-01:** the proof passes only by the manual's criteria in full (`RESULT: SAME`; the two engine fingerprints
  different; nothing missing, unexpected or changed; `TIME` used on every forecast and score line), and no
  allowance is ever widened to obtain SAME. **S8 v0.5**

The reviewer's other readings (X-02: the list is the four packages and what they bring, at DEV's actual versions,
with the bootstrap tooling the one script needs; no environment manager; obsolete checks of packages no longer
listed go) bind the build as written in its review; S6 already says what they need.

## 3. The design as it now stands

The frame v0.6; **S1 v0.5**; S2 v0.5; **S3 v0.5**; S4 v0.4; **S5 v0.4**; S6 v0.3; **S7 v0.5**; **S8 v0.5**; the
cross-check **v0.4**. All dated 11 December. Earlier versions are history. Nothing is added to the count of what the
design adds.

## 4. For the owner, with the ratification (RAT-163): unchanged

One acceptance (the reports limit, as worded in the cross-check's section 6); two readings for his awareness, now
exactly: (1) REQ-17: a release carries a retired method's reason in DEV's words, never a draw, and it is used only
when an install itself retires the method; (2) REQ-22: the check at the start of a command covers what runs; the
manual and the example files stay under DEV's approval of every release.

END.
