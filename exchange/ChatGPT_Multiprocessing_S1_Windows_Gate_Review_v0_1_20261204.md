# Multiprocessing S1 - independent review of Windows qualification

4 December 2026. Main 63bd691de36de38295f709616916b8518fec3e20, entry672.
Reviewed REPORT_T033.md and REPORT_T034.md in
CLAUDE_CODE_WORKING_FOLDER_TREE/outbox, TASK_T032.md and
TASK_T032_gate.py in inbox, entries669-672. Actual Windows runs
by local runner and owner, evidence reviewed independently, not
executed by this reviewer. Static FINAL PASS 407d6c7, code
37ccd52 unchanged in both reports; scratch copy readback and
T034 folder/worker-code check PASS.

VERDICT: S1 WINDOWS QUALIFICATION PASS; S1 COMPLETE.
The agreed gate before S2 is satisfied. Proceed under existing
owner build GO entry664, RAT-140/141/142; no new PC action GO.

Evidence, Windows 11 Pro / Python 3.15.2 / 24 usable processors,
DEV interpreter -I -B, scratch software:
- T033 three independent rounds of all 43 pool tests, 0 failure,
  error or skip, 16.8/16.8/16.7s.
- G0 start2 0.14s, start8 0.21s, clean exits.
- G1 four 256 MiB arguments and replies, SHA-256 equal,
  4.4s incl overhead (reported 461 MB/s).
- G2 planted exit9 with outstanding large reply: PoolFatal,
  both worker ends proved. G3 planted KeyboardInterrupt with
  full pipe, both ended 0.11s. G4 ordinary parent fault with
  512 MiB reply outstanding, natural drain, exit0/0, 0.40s.
- G5 six 512 MiB replies, three progress lines, max gap1.4s.
  Observed transfer behaviour adequate for this mechanism.
- G6 unexpected exit0 after reply correctly PoolFatal "while
  idle"; stale-snapshot regression also passed in pool tests.
- T034 actual owner's Ctrl+C round1 forced both ends; second
  press counted after cleanup, not acted on. Round2 actual
  interruption of natural drain, clean idle exit0 and forced
  busy exit-15. Both PASS. Timing 0.00s at printed precision,
  not literally instantaneous. The double-press evidence is
  a second press after end, not a deliberately injected
  interrupt inside termination itself; startup interruption
  unit tests exercise real SIGINT around start/registration,
  not a guarantee for every possible internal spawn instant.
  G2/G3 are planted scenarios, not physical owner Ctrl+C
  mid-transfer. These bounded test limitations are accepted;
  no claim of exhaustive interleaving proof or universal
  maximum transfer/stop time. No additional S1 gate requested.
- T034 full DEV suite 1060 OK, 0 failures/errors/skips, closing
  Windows full-suite outstanding item from entry648 for this
  version. Actual suite run on copied committed software,
  not live DEV data or an actual research job.

T032 relative redirect STOP and T033 premature owner completion
STOP are task orchestration failures, not pool failures; both
STOPs respected, subsequent separately authorised task completed
outstanding checks. T034 long suite detached to avoid runner's
foreground cutoff; report records deviation and completion,
no changed scientific/test command. Accept combined evidence.
No cleanup/deletion authority inferred.

S2 still requires actual job integration review: WorkersNotGone
must retain OWN and inherited install/copy locks, no completion
or backup while exits unproved; PoolFatal whole-job stop, no
fallback/retry, job log/no backup per RAT-140; ordinary failures
and owner Ctrl+C as agreed. S2 timing entry665 supported, preserve
scientific digests and honest dispatch age. Existing S2 scientific
snapshot/identity, ordered publication, bounded lookahead and
serial/parallel equality requirements remain. S5 measure actual
report message size/I/O; S6 actual UTF-8/launcher proof. No
claim of final scientific equivalence or real job speed from
S1 transport measurements. No fresh implementation/installation
GO needed for S2 on existing build authority; each PC operation
on owner word, DEV -> trial QA -> PROD as entry664.

No living code/data, local PC or other governance files changed
by reviewer. Claude records final S1 gate acceptance in normal
log and continuity.

END.
