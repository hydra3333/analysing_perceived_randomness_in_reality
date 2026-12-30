# cpu_topology_tester: the worker-spreading probe, kept

**What this folder is.** The standalone program that measured, on the project owner's two PCs, how a job's worker
processes are best placed on the processor (6 December 2026; the joint discussion
`exchange/Worker_Spreading_Joint_Discussion_v0_1_20261205.md`, the owner's decision in the decision log, entry 751).
Its findings became worker spreading in the living system (`src/research/processor_layout.py`, RAT-154,
`doc/Predictive_Randomness_Worker_Spreading_Specification_v0_4.md`). It is kept here, unchanged, as a tool the owner
may run by hand: for example on a new PC, to see how Windows reports its processor before setting `workers` there.

**What nothing does with it.** No job, launcher, install, copy, backup or test of the suite runs or imports anything
in this folder. It lies outside every fingerprint (the engine's covers `src/` only) and outside every install (an
install copies the engine's, the updater's and the reporting part's files under `src/` and the root launchers only:
`infrastructure/deploy/tree_parts.py`, `infrastructure_paths`; and since RAT-202 `infrastructure/shared` and
`infrastructure/backup`), so it lives in DEV and in Git, as `method_template/` and `tests/` do, and is never copied into
QA or PROD. It needs only Python and NumPy (and, optionally, threadpoolctl); it reads no file of the project and writes only its one record, by a plain name, in the folder it is run in.

**What is in it** (each file's bytes exactly as reviewed; SHA-256):

| File | What | SHA-256 |
|---|---|---|
| `worker_spreading_probe.py` | the probe v0.4 (its header says everything it does and refuses) | `cf6a37b379d4e045df942f671d186d5e6b9da44de6fc4a93f9360738d94bbf57` |
| `worker_spreading_probe_tests.py` | its offline lifecycle tests (27 cases); they refuse to run on Windows: run them only in the cloud, never on the owner's PCs | `47278d39f0ae5b8517c7211368b20aa75143e08af28c41f7220748a26ce4259b` |
| `worker_spreading_probe_v0_3_plan_baseline.json` | the frozen v0.3's plans, read by the tests | `fa7bbcb0a40ed359dbbe4b74f2f373454eceb0240882b257c0fc1c0c35cee1ca` |
| `make_v0_3_plan_baseline.py` | how that baseline was made: **archival source only**. It reads the T040 report and the i5's topology record by paths relative to its original place, which do not exist here; to make the baseline again, run the copy in `exchange/CLAUDE_WEB_TOOLS/worker_spreading/` with the frozen v0.3, never this one | `404cf994e765966b4616a16816536e3cd19abc1f179a1988212b703dc7e8274a` |
| `hwmonitor_log_summary.py` | summarises an HWMonitor CSV log (idle, peaks, 30-second windows, the late minute, per-core power, temperature and use) | `c2b597a903038a2b08e14297b5066947cbda9b190be96e5180c2d12d7a17e1c9` |

**How the owner runs it by hand** (as he ran it on 6 December): a plain Command Prompt window, the per-user Python
3.15 on the PATH, the folder copied to a scratch folder such as `D:\DELETE_ME\probe`, one command at a time:
```
cd /d D:\DELETE_ME\probe
certutil -hashfile worker_spreading_probe.py SHA256
python -I -B worker_spreading_probe.py topology --out topology.json
python -I -B worker_spreading_probe.py run --workers 8 --spread core --tasks 32 --ceiling 60 --task-limit 20 --label S_core --out S_core.json
```
The first two only read and print (the hash must be the one above; `topology` prints the layout Windows reports and
the plans for every count). A `run` with more tasks loads the processor: watch both chiplets in HWMonitor, stop at 90 C
or earlier on a reading that keeps climbing, with Ctrl+C in that window (never by ending processes in Task Manager).
The command files of the original runs, with what each step should print, are
`exchange/Claude_Worker_Spreading_S_core_Commands_v0_1_20261206.md` and `..._C8_Commands_3900X_v0_1_20261206.md`.

**The evidence of 6 December** (consoles, records, screenshots, HWMonitor logs) stays where it was committed,
`exchange/CLAUDE_WEB_TOOLS/worker_spreading/evidence/`, and is not copied here.

**Changes.** The probe's two deferred wording and test points (the reviewer's T26-C01 and T26-C02) wait for its next
real change, if there is one; its bytes are not changed for tidiness.
