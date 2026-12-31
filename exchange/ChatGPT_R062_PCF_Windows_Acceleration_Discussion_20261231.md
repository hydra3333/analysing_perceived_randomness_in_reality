# R-062 PCF | Faster simulation on Windows | Discussion paper, 31 December 2026

For the owner and Claude, when PCF resumes. No decision on language, no build request and no
permission to install anything, use the runner, compile, score or access real data. No change
to RAT-202. At the time of writing T057 has passed and the reviewer has accepted sheet 2.
Resume there on the owner's separate GO. Keep helpers 1 and 4 on hold.

## 1. The question

Can we increase the number of seeds or shorten the initial calculation enough to justify a
compiled component, while retaining the owner's simple Windows workflow and all the evidence?

The owner already has Visual Studio Community 2026. He wants to avoid IDE project settings,
deep output directories and the need to remember how to configure x64 after months away.
My first comparison would be batched Python/NumPy against a small native C DLL called by Python.
Keep Cython available. Choose on measured benefit and the effort of maintaining the result.

## 2. Scale and the first measurement

Turn 16 and the review in turn 17 remain the basis, including the corrections kept in R-062.
Two games x two weighting states x 200 targets x 138 settings x five seeds x 10,000 simulated
predicted draws x seven particles gives 38,640,000,000 initial flights. Each can meet many
circles or need relaunches. At 50 seeds the corresponding figure would be 386,400,000,000.
This is a sizing illustration. No increase in seeds is proposed for the first scientific run.

Turn 16 estimated about seven hours on one cloud core and about 46 GB for four initial files.
Those are extrapolations from a trial, not 3900X measurements. Catching up after one draw
is a different workload. More seeds also cost storage. Measure both workloads separately.

The existing complete_evidence.py in exchange/CLAUDE_WEB_TOOLS/pcf_r062 already uses NumPy.
In leg(), a step selects waiting particles, tests eligibility, draws for eligible encounters
and filters the survivors. Measure temporary arrays, indexing and random generation here.
Time path preparation, simulation, evidence packing, SQLite writing and validation separately.
If simulation consumes half the elapsed time, even removing it entirely only halves elapsed
time. That is the reason to measure before choosing a compiler.

## 3. Options to compare

| Route | Potential benefit | Cost or limit |
|---|---|---|
| Python and NumPy | Existing reference, batch work and reuse paths | Repeated small arrays may dominate |
| Native C DLL via ctypes | One coarse call per batch, compact typed loops | Explicit buffer sizes, ownership and errors |
| Cython extension | Typed loops close to Python, importable .pyd | Build dependencies and Python compatibility |
| Separate native executable | Isolates a native failure from Python | Passing large evidence buffers may cost time |

Keep Python responsible for source selection, recipes, progress, work assignment, SQLite and
reporting. If a compiled route earns its place, first try just the expensive particle work.
Let Python own the buffers. Pass lengths and fixed-width values and return a checked status.
No Python callback per circle or flight. Do not silently change implementations after an error.
If NumPy is fast enough, stop there. No obligation to maintain three full implementations.

## 4. The owner's Windows workflow

Inspection now, if desired. In Visual Studio choose Tools > Get Tools and Features. Alternatively
open Visual Studio Installer and choose Modify for Community 2026. Look under Desktop development
with C++ and Individual components for MSVC Build Tools for x64/x86 (Latest) and a Windows 11 SDK.
The C compiler comes with those C++ tools. Inspect the selections and close without applying
changes. The owner's actual components have not been established by this paper.

If authorised later, a single BAT callable from CMD or the VS Code terminal could:

1. Use setlocal and vswhere to find Community 2026 (18.x) with the x86/x64 C++ tools.
   Report the chosen installation, compiler and SDK. Fail clearly if incomplete.
2. Call VC\Auxiliary\Build\vcvars64.bat from that installation in the same command process.
   Select native x64 host and target. Keep any changes to the environment local.
3. Compile ordinary C with cl.exe, selecting C mode, optimisations, warnings and precise
   floating point. Avoid fast maths and CPU-specific tuning initially. For a standalone
   DLL consider /MT, with each side freeing only its own allocations.
4. Keep temporary and compiler outputs in one predictable build folder. Name the object,
   DLL and import library explicitly. Verify x64, exports and dependencies with dumpbin.
   Load the tested DLL by its full path in 64-bit Python. A failed build must not be
   mistaken for success because yesterday's DLL still exists.
5. Prove the same binary works on the 3900X and i5 before proposing distribution. No IDE
   project, persistent PATH changes or compiler on receiving machines should be necessary.

PCF_COMPILE.bat and pcf_compute.dll are illustrative names only. Keep the first trial disposable.
If adopted, agree where source, build recipe and binary live, how to identify their versions,
and what file-form, Git, DB approval and release rules apply. Existing exceptions for the
two SQLite executables do not automatically cover a DLL. No automatic compile at job start.
Check the runner's permissions separately before asking it to invoke any compiler.

## 5. Small proving experiment for a later GO

Use invented histories only, both games, with fixed inputs and a recorded seed list. Include
a narrow and a wide field, weighting on and off, a fixed direction and ANY. Force at least
one wrap, an occupied circle, a near-tangent encounter and a trapped flight with the agreed
one-radian clockwise relaunch. Use a few targets first. Then time representative full batches
at the intended 10,000 simulated draws per seed without doing the full historical sweep.

- Compare with the reference before timing. Check the sequence of eligible encounters,
  consumed random values, catches, relaunches, ordered sevens, packed evidence and SQL
  reconstruction, plus final counts and ties. Preserve all flights. No sampling substitution.
- Equal seeds alone are insufficient. A C loop finishing one particle at a time can assign
  random values differently from NumPy processing a whole group at each encounter.
  First replay an identical small random stream and verify consumption order. Then verify
  the real generator and stream assignment, including changed worker counts and restart.
  Check borderline floating-point decisions explicitly. Stop on unexplained differences.
- Measure one worker first, then a few workers on the 3900X. Avoid multiplying Python workers
  by native thread pools. Keep database writes ordered and measure peak RAM, disk growth,
  elapsed time and throughput. Keep progress at the agreed outer work units.
- Report the cost of the first build and of catch-up with the same evidence retained.
  Give the owner actual time saved and extra maintenance. Do not extrapolate a machine's
  speed from core count alone. Preserve scripts and outputs under the project's evidence rule.

## 6. For joint discussion when PCF resumes

1. Where does the measured time go, including complete evidence and SQLite?
2. Does a C DLL save enough end-to-end time to justify a binary? Would Cython be simpler?
3. Can we reproduce the reference exactly across worker counts and both PCs?
4. If more seeds become attractive, what storage and analysis consequences follow?
   Extra seeds describe simulation variability. They do not add independent real draws.
5. Can R-063 reuse any proven numerical work without merging the two capture experiments?

References for the build discussion:

- https://learn.microsoft.com/en-us/visualstudio/install/modify-visual-studio
- https://learn.microsoft.com/en-us/visualstudio/install/workload-component-id-vs-community
- https://github.com/microsoft/vswhere/wiki/Find-VC
- https://learn.microsoft.com/en-us/cpp/build/building-on-the-command-line
- https://cython.readthedocs.io/en/stable/src/userguide/source_files_and_compilation.html
