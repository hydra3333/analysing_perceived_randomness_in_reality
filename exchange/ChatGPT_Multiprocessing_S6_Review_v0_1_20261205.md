# Multiprocessing S6 / RAT-142 - independent static review

5 December 2026. Exact commit 6b169fa5afb45265561fe92c160d694517e6b5be, entry689.
Read covering note, RAT-142, actual diffs of text helper,
readers/writers, deploy, checker, entry points, manual and
new tests; inspected reader, updater's master/ledger,
comparison tool, environment BATs and settings/lock/report
boundaries. Author 1137 cloud suite OK, 13 new tests.
Static review, not independent execution or exhaustive
independent inventory of all living files.
Verified unchanged Git blobs work_pool.py
4da129c23233707abe12147dfd49e152d8e5525c, ov1_numeric.py
8706e015809c35ed889a70247ad2ac065a509d40, updater/
results_updater.py ed0ff62e948849a769defb65e8b7b5219f981330.

VERDICT: CONDITIONAL PASS. Basic UTF8 design and migration
scope accepted; focused C01-C04 plus owner updater question
and manual corrections below. No need redesign. C05 retained.

Accepted: ordinary strict text_of with byte location, explicit
UTF8/CRLF/backslashreplace streams, fixed ASCII program
launcher refusals, canonical ASCII escape/LF hash encoding
unchanged, CRLF JSONL unchanged, no conversion of existing
files, normal text/report digest bytes unchanged for same
content (actual engine/reporting file fingerprints change).
Printable non-ASCII retirement reason is consistent with
RAT142 ordinary text; preserve one-line constraint, JSON
escapes in science identity. No new scientific policy or
recalculation solely for text. Check reason through actual
report/identity and backup comparison, not just flag read.
No extra template changes.

## S6-C01 (blocking): comparison catches a different exception

deploy/compare_science_with_backup.py lines 429-437 define
a local TextRefused(ValueError) unrelated to the actual
research.windows_text.TextRefused raised by strict(data,where).
No code rebinds it. Therefore both flag_fields and
environment_of except TextRefused clauses miss the actual
exception. Invalid flags/logs escape the promised scopes,
rather than a named difference or Refused. Import the actual
class at the point of use (or simple shared actual import
after path setup); remove the placeholder. Include real
file/member name in diagnostics; compare_methods currently
returns changed keys, so a generic 'the file itself' may lose
the actual refusal detail. Retain byte comparison, not
replacement decoding. Test invalid UTF8/BOM/NUL in both
small-file difference and job log, including command's exit2
refusal, and valid UTF8 flag reason. No code path should
assert SAME from corrupted data newly compared as text.
No need redesign proof tool.

## S6-C02 (blocking): setup scripts are project-controlled text

RAT142 rule10 uses 'A launcher (.bat) ... never echoes ...'.
Even if interpreting setup BATs as not research launchers,
rule1/3/8 apply to project-controlled text/readers/entry
points. Actual install_upgrade_dependencies_into_venv.bat
contains embedded Python rd=lambda ... open(...,
encoding='utf-8',errors='replace') reading pip snapshots.
Thus 'no errors=replace left' is not true across living
project scripts. It also writes its own environment snapshot
via Python -c with default stdout including sys.executable;
UTF8 and CRLF not explicit, non-ASCII path may be mangled.
Other four setup BAT path echoes are code-page dependent.
Recommend conform own messages, fixed relative names;
if path really useful print from Python with explicit UTF8
streams, or owner's actual command window path. No global
codepage, no change to dependency list/installation policy,
no automatic environment recreation. Treat pip/venv-generated
third-party output as third-party (rule10); don't change
third-party files or promise their console bytes. For the
project's own read/comparison of freeze files use strict
UTF8 with BOM/NUL check and report refusal, not silent
replacement. Ensure generated project snapshot's own text
portion UTF8 CRLF; distinguish any third-party appended bytes
and verify if retained as a project text artifact. KISS:
only small necessary fixes, existing inline Python or existing
helper, no new framework. Actual setup scripts' own success/
refusal output and snapshot path in Windows gate, not run
dependency upgrades without owner's separate word. If Claude
believes paths should remain, ask owner explicit exception
to RAT142 rather than assume. Existing BAT checker excludes
these scripts; widen check/inspection to own BAT Python
snippets and messages, no general AST rewrite.

## S6-C03 (blocking): reject prohibited bytes at actual boundaries

text_bytes merely windows_lines(...).encode('utf-8'):
text_bytes('\ufeffx\n') produces BOM and text_bytes('x\0\n')
produces NUL, despite docstring and rule1. Reject leading
U+FEFF and NUL before writing, keep strict surrogate refusal,
no replacement. Use existing helper where convenient for
ordinary writers (e.g. method_flags.write_flag builds CRLF
and encodes directly); valid text unchanged. Check direct
report writer/side file paths and dynamic inputs that can
actually introduce prohibited bytes, not every arbitrary
binary write. A preexisting invalid made_times.csv should
be refused before appending to it, not just at final tidy
after changing its bytes; validate once per writer/run,
not reread full side file per report. Existing report settings/
declarations/inventory/flags good strict-reader seam.
Ordinary inventory JSON dumps escapes ASCII already; using
text_bytes keeps bytes exactly (no change ensure_ascii).
Keep canonical lists/identity/logs ASCII escaped; do not
change canonical JSON/digests or torn-tail recovery.
ASCII is not by itself a NUL check: reader.results_on_file
decodes ledger as UTF8 and only checks first columns and
selected last-row fields; NUL/non-ASCII in unused ledger
field accepted. check_results_bytes only checks raw header
and draw number fields, not prohibited bytes in rest of
rows. Enforce ASCII/no NUL for full master/ledger at
orchestration boundary (cheap byte checks, file/byte
diagnostic), no changed numerical/date rules; keep copied
_parse_prefix N-1 parser untouched, no later draws exposed
to method. Strict result reads/fixtures both games, no
rewriting raw/accepted files. Other ASCII-by-definition
readers already refuse non-ASCII/BOM and raw NUL through
JSON parsing where applicable; check remaining direct CSV
ledger/proof reads. Do not change sealed data.
Updater-specific issue: results_updater.py Store.ledger_rows
uses ASCII decode and csv.DictReader, no explicit NUL check;
ASCII decode accepts NUL in a text field. Master parsing
numeric/date fields rejects malformed values. Name this
actual updater file/reader gap to owner before touching
(entry665/RAT142 section3). Recommend minimal NUL guard
only if owner approves, or record explicit exception/decision.
No updater edit authorised by this review. Updater writer
bytes unchanged and no network calls. Do not label strict
reader conformance complete while exception unresolved.

## S6-C04 (small): stream and manual accuracy

line_feeds_only defined/tested but not used in production
diagnostic paths. Verify reachable preformatted text and
traceback/child-output cases: if can contain CRLF/CR,
normalize before UTF8 CRLF streams, e.g. common diagnostic
seam, no blanket mutation of data. Ordinary Python traceback
uses LF, direct child shares console, binary IPC no text
framing needed. Actual integrated CMD checks, including
Unicode diagnostic and visible escape, still required.
Candidate manual section8 progress says 'calculated and
written'; S1 actually says calculated and delivered, not
necessarily written (OV1/laws/report replies). Correct
meaning and dispatch age. Clarify no job log/backup for
standalone reports at ALL endings, research pool-fatal log/
no backup, owner stop during work neither; late Ctrl+C
actual log/backup status not unconditional absence. State
exit5 retained destination lock for DEV install/copy with
actual outer command exit mapping, don't imply DEV exit5
unless code returns it. 'At most PC processors' usable CPU,
not total logical count. Add no global codepage, external
shell/third-party reencoding outside guarantee and visible
escape/Excel UTF8 import note. Scientific equality statement
conditional on C05 actual qualification; performance
figures explicitly old. Existing handovers update current
living rules at refresh, history stays. Manual remains
candidate until owner ratification. No need RAT49 rewrite.
Checker's short summary should retain .sh LF exception
and no NUL (per own comment standard exception said); add
encoding save instruction if easy. Check actual installed
code/output after S6, not just source AST passes.

## Gates

C05 unchanged: original vs new1 and new1/2/4 both real
games with fixed inputs/clocks, exact forecasts/scores/
OV1/reports subject only to documented provenance; zero/
NO_PAIR/blocked/retired/foreign/held/corrected/catchup;
actual Windows BAT/CMD Unicode path and redirect bytes,
all real launcher refusals/success, actual owner stop
across phases, own/inherited lock/no orphan, held Excel,
rerun, full suite and 1/2/4 timing/memory/IPC/IO. Updater
fingerprint separate; one coordinated rebuild after gates,
preserve original backup/locally-before evidence, separate
owner PC DEV -> trial QA -> PROD GOs. No new PC action
or living code/data edit by reviewer. S1 mechanism stands.

END.
