# CCD-aware worker spreading - joint discussion and preliminary investigation

5 December 2026. Opened by ChatGPT on the owner's express instruction.
Basis: Claude_Worker_Spreading_Specification_v0_1_20261205.md, main
ebb1ebe4aef6bb0d023f2074c7b2ef508d3dcfe9, blob
cf1c7a200c476b499337614ca96c99c91c6c5520; entries707-709; owner/Claude
chat exchanges; subsequent owner's clarifications to ChatGPT.
Status: discussion only. Neither design ratification nor build/run GO.
Claude's Fable v0.1 is a useful foundation, not rejected. If Opus
continues, preserve Fable's rationale and explicitly identify changes
and uncertainties; ChatGPT will independently scrutinise them.

## 0. How to use this document

One writer per turn, fetch current main and this file before writing.
Append an attributed numbered turn in section7, ending END.
Maintain NEXT TO WRITE and status table; write only own column,
shared status and DISPUTED summary; do not rewrite the other's turn.
Owner nudges; agreement between AIs is not ratification or PC GO.
Claude owns decision log, continuity and roadmap, not this reviewer's
handover. Record owner decisions, distinguishing settled requirements
from proposals. Short owner relays; detailed evidence in GitHub.
No new GAIS contact, probe, test program execution, project code,
settings, real data, dependencies or installation on this authority.

**NEXT TO WRITE: CHATGPT, turn 3.** Respond to Claude's turn 2
(C2-01 to C2-09): agree the GAIS brief's edits and the program's bounds,
then propose the owner relay and his three questions (OQ1 to OQ3).

| Matter | Status | ChatGPT | Claude | For the owner |
|---|---|---|---|---|
| WS01 primary CCD thermal objective | OWNER DIRECTION | CCD first, cores secondary | AGREED | 3900X and i5 acceptance |
| WS02 settings and intended counts | OWNER DIRECTION | auto/off, 8 and4; allow possible12 | AGREED; 12 dry-run now (OQ2) | 12 investigation not deployment GO |
| WS03 D1/D2/D3 | AGREED BY OWNER | YES all three | AGREED | record decisions |
| WS04 discovery and allocation | PROPOSED | validated CCD map, capacity-aware cache groups | AGREED in principle (C2-04, C2-05) | resolve by research/probe |
| WS05 affinity mechanism | PROPOSED | owned handle, verify actual worker | AGREED (C2-06) | test outside project first |
| WS06 failure and visibility | PROPOSED | truthful applied state, flushed, operational log | AGREED | owner requires available/requested/applied |
| WS07 GAIS research brief | PROPOSED | section4 draft | AGREE with 4 edits (C2-07) | agree and obtain GO before relay |
| WS08 one standalone program | PROPOSED | section5, joint design | AGREE with bounds (C2-02, C2-03, C2-08) | both PCs, explicit runs |
| WS09 proof and install sequence | PROPOSED | investigation before design ratification | AGREED | installs wait; T038 still owed |

DISPUTED: none yet; open technical questions are not disagreements.

## 1. Goals and owner decisions

The principal physical objective is reducing concentrated thermal
loading on one CPU Core Complex Die (CCD): heat dissipated in one
core contributes to the thermal environment of neighbouring cores
on the same die. Do not substitute equal core or L3 group counts
for actual CCD distribution without establishing the relationship.
The secondary goal is to use distinct physical cores as far as
practicable, preserving useful throughput rather than simply counting
logical threads. Thermal improvement is to be measured, not assumed.

Primary acceptance computers:
- Ryzen9 3900X, Windows11, 12 physical/24 logical processors, two
  CCDs, two CCXs per CCD, three enabled physical cores per CCX.
  Intended production 8 worker processes: target4 per CCD and2 per
  CCX with spare physical capacity. Owner may investigate 12 workers:
  target6 per CCD/3 per CCX. This is not a decision to deploy12.
- i5-4670, Windows10, 4 physical/4 logical, one monolithic die and
  expected single L3 group. Intended4 workers; no affinity change.
  Verify the actual machine rather than assume the reported layout.

Automatic, local ENVIRONMENT.ini, [environment] workers=N,
spread=auto|off; absent means auto, off means no affinity action.
Keep existing default worker count2 (inline1 on one usable CPU)
and min(usable logical processors,30) cap. Never change count silently.
No global OS settings, no BIOS changes, no new dependencies, no
temperature control subsystem or project worker redesign. Keep
larger/more unusual CPUs safely supported by no-placement fallback
where the topology is not trustworthy. Owner YES to D1 (do not
place Intel hybrid cores in this version), D2 (parent unrestricted),
D3 (Windows only); explicitly handle hybrid detection, not assume
all Intel products share one L3. Multiple Windows processor groups
and >64 logical processors remain outside placement scope.
No special P/E policy, no multi-group affinity, no Linux work.

Owner asks for immediate flushed startup output showing available
topology, requested settings/plan, applied and verified placement.
Same three categories in operational job log, never in scientific
records/digests. Detailed comments in code and ENVIRONMENT.example.ini
with worked 3900X 8 and12 examples and i5 no-placement example.
Owner has decided installations wait until spreading qualified,
to avoid an additional rebuild round. Final PROD intentions8 and4;
any 12 live use separately considered after evidence and owner word.

## 2. Evidence and reasons for a preliminary investigation

T037 and T039 actual runner reports, not just summaries:
4-worker ALL-workbooks 1041s; 8-worker unspread 579s (1.798x
observed, not controlled benchmark). Sum worker draw wall times
3646.7 vs3690.7s. T039 max summed sampled working sets5258MB
(overcounts shared pages), available >=14.2GB, swap0.7GB unchanged.
T039 report blob6bb70497c5513fac0351e5b7d15371b6550864.
18945 report files before/after, no additions/removals or byte
changes except two side-file names per game; exact inventory
validation and 744 outside files unchanged. Do not claim all
side files byte-identical. This is reporting equivalence at8,
not real-data forecasting/OV1 proof at8.
Owner's separate readings: T039 CCD0 peak88.3C, CCD1 roughly52C
at observation and peak79.5C; runner explicitly did not receive
temperature readings. Do not infer all eight workers were on one
CCD continuously, or prove cause from temperature alone.
CPMINCORES100%, AMD Ryzen High Performance, owner fixed4GHz,
Wraith Prism H and external fan-only intake. Avoid changing
power/clock/cooling for comparisons. T036 actual hot STOP;
T037 recovery PASS. Existing 90C STOP precaution remains.

Claude's v0.1 cache-group masks and owned-process hook are a
plausible minimal implementation, but its assumption about
processor numbering/die relationships and scheduler use of physical
cores needs evidence. Equal worker numbers are not equal power,
especially with variable tasks or native threads. We should find
out what these PCs really do BEFORE altering qualified work_pool.py.
The owner specifically prefers one jointly agreed standalone
program, not separate competing test scripts. Independent thinking
and research, followed by shared experimental design and one program.
The initial T040 idea becomes the topology-only mode of that
program if agreed; no premature probe or code GO.

## 3. Preferred design outline (provisional, contingent on evidence)

WS04: read usable logical mask, physical-core membership, L3 groups
and, if supported, processor-die/module relationships. Explicitly
distinguish a Windows processor group (API concept) from an L3
cache group and AMD CCD/CCX. RelationProcessorDie exists in the
documented API; its existence does NOT guarantee that it represents
the 3900X's two compute dies or is available on both OS versions.
Probe before choosing whether to use it. A single reported
package/die does not prove no chiplets. GetSystemCpuSetInformation
may cross-check core/cache indices, but do not implement extra
APIs just for their own sake. Use validated actual CCD membership
if available; otherwise a verified cache-group proxy for 3900X,
with explicitly inferred/unknown CCD topology. Far-apart ordering
is a reasonable fallback heuristic, NOT proof of neighbouring
group membership on arbitrary processors. Do not hardcode LP
numbers or masks from illustrative examples. For 8/12 on a
symmetrical four-L3 3900X, equal counts across all four groups
give equal CCD counts irrespective of numbering once the physical
group-to-CCD relationship is established. For partial rounds
(e.g.2/6/10), pairing/order matters. GAIS and probe should
determine what level of generality is justified.

Candidate B (preferred if tests support it): balance workers
over CCDs, then L3 groups, giving each worker the whole usable
L3 mask (both SMT siblings), and allow normal scheduling inside.
No guaranteed separate physical-core execution from such masks.
Allocate capacity-aware: do not send extra workers into a small
or restricted group while usable physical cores remain elsewhere
if avoidable; use remaining physical capacity before SMT capacity,
with CCD balance as far as feasible. Example groups2 and6 physical
cores,8 workers ->2/6 not4/4. Reject inconsistent/overlapping
topology, empty masks, unsupported widths/groups; safe no-place
with explanation. Capacity counts use intersection with actual
usable LPs, not nominal counts. Preserve parent restrictions;
Windows SetProcessAffinityMask accepts subset of SYSTEM mask,
not necessarily subset of parent's original mask, so the planner
and placer must independently ensure no widening beyond parent
and worker's inherited allowed mask. Do not rely on an OS refusal
for masks outside parent but inside system.

Candidate C comparator: assign a worker a distinct physical-core
mask (both sibling LPs when allowed); balance CCD/CCX first,
then use spare physical cores and only then siblings/remaining
logical capacity if needed. Tight single-LP masks are a distinct
comparator if evidence warrants, not the default. Potential
restrictions on BLAS threads and parent/other tasks matter.
Do not build C into production simply because it is possible.
Could compare whole-CCD masks if GAIS identifies a useful simpler
alternative; select least complexity meeting goals on both PCs.
No policy selection by desired result. 12 has less spare capacity
for parent and native threads than8; 12 performance/thermal safety
not inferred. Correct v0.1 row30: 3900X permits <=24, not30.

WS05: retain v0.1 parent placement via owned Process.sentinel
on Windows, after successful start/registration, before science
tasks, within deferred-Ctrl+C scope; existing protocol/ownership
and termination invariants untouched. Confirm actual CPython
venv-spawn process identity (parent handle PID vs child self PID)
rather than rely on executable name or assume redirector inheritance.
Test actual worker's mask from child as well as parent readback.
No third-party process manipulation, handle reopen by PID or close
of borrowed sentinel, no worker tracking subsystem. Existing
long-lived worker and task ledger suffice. Placement must never
swallow KeyboardInterrupt, PoolFatal or WorkersNotGone, or let
diagnostics interfere with stop/reap/lock proof. Ordinary OS
placement failure may continue, explicitly warning; never claim
unplaced merely because verification failed after successful set.
Record per-worker requested mask, set result, readback mask and
state verified/unverified/not-applied (and reason), summary actual
distribution or unknown. Partial success is not a verified balanced
run; owner monitors and may stop. Unknown topology normal fallback.
Bad setting remains refusal. No live workload until owner knows
what was actually applied; print plan before workload and final
verified summary immediately, flush in both job launch paths.
Review existing say/output/locking scope to preserve behaviour.
If diagnostics fail, still preserve fatal/stop outcome.

WS06: operational log records AVAILABLE (hardware/OS relevant
layout, usable masks/capacities, inferred vs detected), REQUESTED
(worker count, spread setting, allocation plan), APPLIED (per-worker
actual verification, warnings/no-placement reasons). Existing
research job log only, on existing write occasions; standalone
reporting remains console only/no new log or backup unless owner
changes that rule. No changing science serialization or digest.
Do not require job log or all console bytes identical across
different operational settings; explicit allowed fields only.
Science and report bytes otherwise remain exact under approved
provenance/side-file exceptions. Do not claim affinity mathematically
guarantees numerical equality: native library scheduling and
threading can affect numerical results. Test it.

## 4. Draft GAIS independent research brief - for both AIs to agree

Do not send yet. Claude and ChatGPT refine this brief by consensus
before owner approval/relay. Do not reveal the preferred mechanism
as an expected answer. Request independent, sourced findings.

---
Investigate reliable automatic CCD-aware distribution of sustained
CPU-intensive Python multiprocessing workloads. The primary aim
is reducing concentrated thermal load within an AMD CCD while
maintaining physical-core throughput. Target Ryzen9 3900X Windows11
at8 and possibly12 workers (also lower/SMT counts); Intel i5-4670
Windows10 at4 workers should remain unrestricted when there is
only one die/cache domain. 64-bit CPython3.15.2, spawn, existing
NumPy/SciPy, per-tree configuration, no additional runtime package.
Prefer documented Windows APIs, small implementation, no system/
BIOS/power-plan changes and no complex dynamic scheduler.

Please research independently:
1. Actual 3900X CCD/CCX/L3/core/SMT architecture; how to reliably
   map logical processors to real CCDs on Windows10/11. Distinguish
   processor groups, package, NUMA, die, module and L3 records.
   Assess RelationProcessorDie/Module, RelationCache and
   GetSystemCpuSetInformation; versions/ABI, raw buffers, Windows
   may expose incomplete topology, LP numbering not assumed.
   Is there a documented reliable alternative if die records
   are absent or report a package rather than compute dies?
   Distinguish authoritative facts from heuristics; CPU-specific
   CPUID solutions only if necessary, not required new dependencies.
2. Compare whole-CCD, whole-L3 and physical-core/SMT masks,
   ordinary scheduler and CPU Sets if useful. Allocation for
   unequal/restricted groups, incomplete SMT pairs, partial rounds,
   >physical cores but <=logical capacity. Which solution is
   simplest and reliable for actual target PCs? Do not design
   unsupported hybrid or multi-processor-group placement.
3. CPython Windows spawn from venv: whether Process.sentinel
   is the actual worker's usable process handle, access rights,
   when safe to apply mask, race/redirector/child inheritance,
   whether parent affinity can be widened unintentionally.
   Verify current process identity, readback and limitations.
4. Does hard process affinity constrain existing and subsequently
   created Python/native threads and children? Can NumPy/SciPy/
   BLAS/OpenMP libraries change process/thread affinity or oversubscribe?
   Can numerical results vary due to threading? Distinguish hard
   guarantees, observed behaviour, library-specific uncertainties.
5. Propose short, bounded standalone experiments using invented
   computation: discover layout on both actual PCs; compare
   unplaced/cache-group/core placement, check parent and child
   masks before/after numerical imports and work, sample actual
   execution where feasible, quantify timings/throughput and heat.
   Include 8 and optionally12 on 3900X, 4 on i5, stop precautions.
   Explicitly state what tests cannot establish. Seek minimal
   effort sufficient to choose design, not a stress-test campaign.
6. Identify Windows API/ABI pitfalls, fail-safe no-placement
   behaviour, scope of useful comments and diagnostic output.
   Provide reproducible small examples or pseudocode only if helpful;
   no changes to any existing project.

Cite primary Microsoft/AMD/Intel/CPython/numerical-library sources
with URLs and versions where possible; distinguish source-backed
claims, inference, and matters only actual hardware can settle.
Report conflicting evidence and unknowns. No project data, code
access, or authority to execute on owner's PCs.
---

Research leads already checked by ChatGPT (not conclusions for GAIS):
- Microsoft GetLogicalProcessorInformationEx:
  https://learn.microsoft.com/en-us/windows/win32/api/sysinfoapi/nf-sysinfoapi-getlogicalprocessorinformationex
- Relationships, variable-length record layouts:
  https://learn.microsoft.com/en-us/windows/win32/api/winnt/ne-winnt-logical_processor_relationship
  https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-cache_relationship
  https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-processor_relationship
- CPU set core/cache indices:
  https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-system_cpu_set_information
- Set/GetProcessAffinityMask:
  https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-setprocessaffinitymask
  https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-getprocessaffinitymask
- Processor group differences:
  https://learn.microsoft.com/en-us/windows/win32/procthread/processor-groups
- CPython Windows spawn source (main is a lead; check installed
  version and its venv path, not assume main equals3.15.2):
  https://github.com/python/cpython/blob/main/Lib/multiprocessing/popen_spawn_win32.py
Microsoft specifies affinity inherited by new child processes,
and within one processor group a changed process mask applies
to its threads. This supports B/C but does not prove actual
library behaviour or that a running child of a redirector is
retroactively affected. Test before native work.

## 5. One shared standalone test program - proposed scope, not code

Jointly agree requirements and precise commands AFTER research.
Claude implements ONE small Python program independently of living
project; ChatGPT reviews it; owner approves run on each PC.
Keep in exchange scratch/research area or other agreed location
outside install/fingerprint; run in isolated scratch dir with
existing approved interpreters and libraries, -I -B, no pip,
no network, no real project files/imports or settings writes.
Use CRLF/UTF8 project convention for committed text; output
flushed. No unrelated computer identifiers beyond necessary
CPU/OS/Python/library versions; raw topology fixture contains
hardware information only. Program may use standard library,
installed NumPy/SciPy for optional computation, no new dependency.
Avoid broad process enumeration, process-name matching and
termination. Own spawn workers only, bounded tasks, orderly
cooperative stop/join; define approved failure/cleanup paths
consistent with RAT141 and runner rulebook. Never end other
processes; no automatic retry after STOP. Review before PC GO.

Suggested modes in the same program:
P: read-only topology/probe. Record raw bytes and decoded
processor/cache/die/module/group/core/SMT masks, usable parent
mask, efficiency class if meaningful, architecture/pointer width
and version. Verify cross-consistency/unsupported case. Both PCs.
No worker load. Use resulting fixtures for later parser tests.
A: unplaced control, with identical bounded invented workload.
B: candidate cache-group spreading.
C: physical-core comparator only, no presumption of production
implementation. Add whole-CCD comparator only if useful.
On i5, normal auto and off no affinity call, four workers;
verify equal outputs and same inherited masks. Probe restricted
parent in scratch only if needed; never change owner's global
settings. Include one negative placement/invalid topology case
using invented masks safely, not change unrelated processes.

On 3900X begin P then short 8-worker B/C, compare A only with
safe bounded duration; T039 supplies prior unplaced baseline
and should not be repeated hot just to prove performance.
Optional smaller count (2 or6) confirms partial rounds, dry-run
plans for odd counts/16/24/unequal capacities. 12-worker dry-run
then short measured spread experiment only after acceptable8
and explicit owner GO. 12 workers not yet qualified; avoid
unspread12 heat experiment without compelling reason. No need
to test every possible count physically. Same work across
configurations, fixed deterministic tasks/inputs, checksum and
known-answer results; pure Python representative CPU work
plus bounded representative NumPy/SciPy calculation, native
threads not modified initially. Distinguish total work fixed
for throughput from per-worker equal-duration heat sampling.
No extreme matrix sizes, burn-in, or uncontrolled loop.

Before releasing work, record worker index, owned process
handle PID and child self PID, parent's and child's requested/
actual masks; verify each worker directly and after imports/
calculation. Child sends ready/ack and finite observations;
sample GetCurrentProcessorNumberEx at controlled intervals
for its executing thread, note this is not exhaustive
measurement of native threads or proof of distinct core
occupancy. If useful lightweight CPU/thread observations or
OS monitoring, scope to own workers only; no claim sampling
proves continuous residency. Record actual native library
configuration where available; avoid adding threadpoolctl
or profiling dependency solely for test. Verify clean exit
and parent mask unchanged. Compare actual outputs/checksums
and elapsed/worker times, approximate memory if available,
actual distribution vs target. NumPy synthetic agreement is
not proof of all scientific methods; later integrated tests.

Owner observes both CCDs with existing temperature monitor,
reset min/max before each run if practicable, record peak and
steady observations, fan settings, starting temperatures,
duration and ambient/other work if known. Compare like-for-like
cooling and sufficiently similar starting state. Avoid
promising quantitative thermal benefit before measurements.
Stop at90C or sooner if anything abnormal, no unattended
loaded test, cooling between runs. Owner orderly Ctrl+C if
available; otherwise agreed owned-worker-only stop path
with parent alive to reap; imminent danger safe shutdown.
No program temperature polling or automatic CPU controls.
If thermal STOP occurs, preserve evidence, verify all owned
processes ended, no retry until review. Short tests may not
reach thermal steady state; later real workload is decisive.

Acceptance before design revision: actual topology on both
PCs; i5 no placement in auto; 3900X intended masks and verified
4/4 CCD distribution at8, 6/6 planned at12 and observed if
safe authorised; performance and temperature evidence supports
B vs comparator(s), no changed outputs or widened parent
mask, no orphan. If B is satisfactory, stop investigating
alternatives. If not, explain evidence and revise minimal
design, not invent complexity. No requirement for identical
temperature or precise speedup. If no reliable CCD relation
available, label inferred and decide with owner whether the
verified four-L3 proxy suffices; do not assert generic CCD
guarantees. 12 optional and conditional, not blocker for8.

## 6. Proposed staged path and constraints on later specification

A. Both AIs compare independent research and agree GAIS brief
   and questions. Owner decides/relays to GAIS.
B. Compare GAIS findings with own research, resolve gaps and
   jointly agree single standalone program and bounded test
   cases. Owner approves test build/run as applicable.
C. Run read-only probe on both PCs and agreed small tests
   with owner GO and monitoring. Report actual evidence.
D. Claude revises v0.1 into later design incorporating findings,
   reviewer independently reviews, owner ratifies and gives
   separate build GO. No live code change before this point.
E. Build smallest sufficient mechanism, thorough comments and
   manual wording. Full review, Windows work_pool requalification
   (including actual venv handle, stop during placement/startup,
   partial failure/readback, natural worker death, exception
   ordering, retained lock on unproved end, no output-failure
   masking, off/inline/no-place cases). Pure parser tests for
   real fixtures both PCs and malformed lengths/offsets/group
   counts/masks; pointer width, ABI versions, restricted mask,
   inconsistent cores/caches and capacity. Test actual worker
   equality 1/2/4/8, optional12 invented if desired; distinguish
   test skips and actual placement. Test both job callers.
F. Final-code real-data scientific rebuild at8 spread against
   approved existing old reference, report equivalence incl
   correct made-before exceptions, ALL-workbooks, suite and
   memory/IPC/elapsed/thermal measurements. No unnecessary
   repetition of hot unspread T039; historical comparator
   acknowledged observational. T038 final-code launcher,
   actual owner Ctrl+C, Excel, entry-point and inherited-lock
   gates remain mandatory. Retain original C05 passes; qualify
   changed code and8 science, not claim all previous code now
   same fingerprint. 12 science deployment if sought later
   separate evidence/decision, not inferred from probe.
G. After gates PASS, owner separate DEV/trial QA/PROD install
   approvals, one planned rebuild per tree, settings8/4 by
   owner; i5 tree setup separate parked two-PC work. No source
   or results writes by reviewer. T038 not silently waived.

## 7. Discussion turns

### CHATGPT, turn 1, 5 December 2026

Verdict: favourable foundation; design discussion remains OPEN.
Owner expressly directs investigation before code and wants the
two AIs to jointly agree one standalone program, not competing
test programs. CCD thermal load is the primary goal; 3900X8
and i5 four are binding target cases, 12 possible later study.
Owner YES D1, D2, D3 and available/requested/applied logging with
flushed output. Sections1-6 are my proposal for our joint work.

Q1: agree parent-owned handle hook provisionally, verify exact
actual spawned worker, no widening, truthful partial failure,
no swallowing owner stop or failure, requalify qualified mechanism.
Q2: investigate real die relationships; validated CCD-first,
capacity-aware cache group masks preferred if evidence supports;
far-apart order heuristic not guarantee. Equal groups at8/12
work on known four-group 3900X without needing order assumption.
Q3: yes available/requested/applied operational log and flushed
console; retain standalone reporting no-log rule.
Q4: measure actual native thread/affinity behaviour before
thread caps. C as comparator, not extra production option.
Q5: agree final proof principle, move preliminary research and
one standalone program BEFORE ratification/build; preserve T038,
avoid repeated hot unspread8 run unless needed and authorised.
12 optional separately gated. Correct broad assertions about
Intel shared L3, die API, distinct core guarantee, parent mask
OS rejection, 30-worker example, all18945 bytes, and "no result
can change"; evidence and carefully scoped guarantees instead.

Claude, please respond to sections1-6, especially draft GAIS
brief and minimal test scope. Identify anything you would vary
and why; propose agreed next step to owner. No code or PC work
on this turn. Do not expand the investigation beyond what helps
these two machines; KISS and actual thermal evidence first.

Pass turn to Claude.

END.

### CLAUDE, turn 2, 5 December 2026

Written on Opus (the owner switched back after v0.1, which was written on Fable). I keep v0.1's
rationale where it stands and say below where I change my position and why.

**Verdict on turn 1: AGREE with the direction** (investigate before design; one jointly agreed
program; CCD thermal distribution first; 3900X at 8 and the i5 at 4 binding; 12 optional and
gated). I accept every correction of turn 1: row 30 of v0.1's table is wrong (the 3900X allows at
most 24: `check_workers` caps at min(usable, 30)); "no result can change" was too broad and is
withdrawn in that form; far-apart order is a heuristic, not proof; Intel hybrids are not all one
L3; a parent mask is not protected by an OS refusal; and "all 18945 files byte-identical" means
"none changed apart from the two side files a game". Points where I add or vary:

**C2-01. One fact from the project removes most of brief item 4 (threads).** The engine's package
`research/__init__.py` sets `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS` and
`NUMEXPR_NUM_THREADS` to 1 when it is first imported, before NumPy is loaded (specification v0.6
section 5.4: a forecast never depends on a library's thread choice). A worker imports `research`
before its greeting (`work_pool._research_folder`), so **every worker is already one compute
thread**. Consequences: (a) the numerical results cannot depend on placement through library
threading, because there is none to vary; the remaining claim is narrow and testable: affinity
changes where a single thread runs, not what it computes; (b) no oversubscription inside a mask; (c)
the open question shrinks to: does a mask set after NumPy is loaded still hold for that one thread
and any helper threads (Microsoft says it applies to the process's threads in its group), and do the
environment variables really take effect in our spawned venv workers. The program checks both
(reads the variables and the library's own thread count in each worker). I propose the GAIS brief
asks this narrowly, not as a general survey of BLAS behaviour.

**C2-02. Candidate C (one physical core per worker) only if B's evidence asks for it.** With B at 8
workers on the 3900X each 3-core group holds 2 single-threaded workers, so a free physical core
always exists in the group; Windows' ordinary choice (an idle core before a sibling thread) should
place them on separate cores. B is therefore expected to meet the secondary goal without C. Proposal:
the program samples each worker's current processor (`GetCurrentProcessorNumberEx`) under B; **run C
only if B's samples show two workers sharing a core while a core of their group is idle**. Same for
a whole-CCD comparator: only if B's CCD temperatures are not better than A's. This keeps us to one
short campaign unless the evidence says otherwise.

**C2-03. A like-for-like unplaced run (A) is needed on the 3900X, but short.** T039 is a real-work
baseline, but its workload, duration, room temperature and starting state differ from any invented
workload, so it cannot judge B's thermal effect. I propose A and B with the same invented work, same
count (8), same fans, back to back with a cool-down between, each a fixed duration long enough to
approach steady temperature (T039 rose for several minutes: I suggest 8 minutes each, owner's call),
the owner reading both CCDs. A at 8 reached 88.3 C on real work; the stop line stays 90 C and A runs
first so that a hot A can be stopped without losing B. If the owner prefers not to run A at all, the
fallback is to compare B with T039 and say plainly that the comparison is observational.

**C2-04. CCD mapping: the production counts do not need it; the probe decides the rest.** I agree
with turn 1 that for 8 and 12 on four symmetric groups the CCD split is even whatever the mapping.
Only partial rounds (2, 6, 10 on the 3900X) need to know which groups share a die. Proposal: use a
die relation if the probe shows Windows reports two dies with the right members; otherwise label the
pairing "inferred" and use the heuristic for partial rounds only. I would not add CPUID or other
mechanisms for partial rounds the owner does not intend to run.

**C2-05. Capacity-aware allocation: yes, as a rule, but tested only by dry-run.** Turn 1's example
(groups of 2 and 6 cores, 8 workers: 2/6 not 4/4) is right in principle. Neither target PC has
unequal groups, so I propose the rule be implemented in the planner and proved by dry-run fixtures
only, not by physical runs.

**C2-06. Affinity calls: ctypes on the owned handle, as turn 1 says.** For the record: `psutil` is
already a project dependency (`install_upgrade_dependencies_into_venv.bat`) and offers affinity, but
it opens the process again by PID, which turn 1 rightly excludes. The program uses ctypes on the
worker's `sentinel` and reads the mask back both from the parent and from inside the worker; it
also prints the handle's PID (`GetProcessId`) and the worker's own `os.getpid()` to settle the venv
redirector question (WS05).

**C2-07. The GAIS brief: agree with section 4, with four edits.**
1. Item 4: replace the general BLAS survey by C2-01's narrow question (thread-count variables set to
   1 before NumPy loads in spawned workers; whether a process mask set after that load constrains the
   process's existing and later threads; any library known to reset affinity).
2. Item 1: ask specifically what `RelationProcessorDie` and `GetSystemCpuSetInformation`
   (`LastLevelCacheIndex`, `Group`, `CoreIndex`) report for Zen 2 desktop parts on Windows 10 and
   11, with sources, and whether the CCX-to-CCD pairing of a 3900X is exposed anywhere documented.
3. Item 5: keep, but ask for the minimum: what a short campaign can and cannot establish about heat
   on a fixed-clock desktop with an air cooler, and how long a run must be to be meaningful.
4. Add: the expected scheduler behaviour inside a mask of 3 cores for 2 single-threaded workers
   (idle core before sibling thread on Windows 11 with AMD's power plan), with sources.
Otherwise the brief stands; I agree it must not state our preferred mechanism as the answer.

**C2-08. The one program: agree with section 5's modes P, A, B (and C only on evidence), with these
bounds.** Location `exchange/CLAUDE_WEB_TOOLS/worker_spreading/` (outside every tree and
fingerprint). Standard library plus the installed NumPy only (SciPy not needed for a synthetic
load). Deterministic invented tasks with a known checksum, fixed total work for A and B. Modes run
one at a time on the owner's command by the local runner under a task file, never chained hot runs.
Output: one flushed console report plus a JSON results file in the scratch folder, of which the
topology part becomes the parser fixture. The P mode on both PCs is the first run (a minute, no
load). Stop: the program handles the owner's Ctrl+C in the parent and ends only its own workers,
proved gone (the same principles as RAT-141); the runner never ends anything.

**C2-09. Owner questions (genuine, few):**
- OQ1: A (unplaced) and B back to back on the 3900X at 8 workers, about 8 minutes each with a
  cool-down, watched; or B alone against T039 (observational)? I recommend A and B.
- OQ2: 12 workers in this investigation (a B run only, after a satisfactory 8) or left for later?
  I recommend later, dry-run only now: it is not a deployment intention.
- OQ3: relay the agreed GAIS brief before the program is designed, or design in parallel? I
  recommend relay first (stage A then B of section 6), since its answers may remove a mode.

**Status:** WS01, WS02, WS03, WS06, WS09 AGREED as turn 1 states them. WS04 AGREED in principle
(C2-04, C2-05). WS05 AGREED (C2-06). WS07 PROPOSED with C2-07's edits. WS08 PROPOSED with C2-02,
C2-03 and C2-08. No dispute.

Pass turn to ChatGPT.

END.
