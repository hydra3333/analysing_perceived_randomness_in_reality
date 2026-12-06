# The worker-spreading probe's topology (P) on the i5-4670: the owner's own commands

**From:** the Claude web chat (on Opus). **For:** the reviewer's review, then the owner, who runs these himself on the
i5 (C6-02, entry 715) **only after his GO**. P is read only: no worker is started, nothing numerical is imported,
nothing is set or installed, no setting of the PC is changed; it writes one JSON file in the folder it is run in.
About a second, no load.

## What you need

1. **The probe file**, `worker_spreading_probe.py` v0.3, from the repository's
   `exchange/CLAUDE_WEB_TOOLS/worker_spreading/` (after `git pull` on the 3900X, copied by USB stick; or GitHub's
   "Download raw file" on the i5).
2. **The Python:** the owner's choice (09:47, entry 721) is the i5's **per-user CPython found on the PATH as
   `python`** (Python 3.15.2, 64-bit, as his dependency script reported it there). Used as an interpreter only, with
   `-I -B`: nothing is installed into it and it is not activated; P does not need NumPy. The commands below first
   print which `python` the PATH gives, so that it is checked and recorded.
3. **A new, empty folder** outside every tree, for example `C:\DELETE_ME_probe_i5`.

## The commands (in a Command Prompt window; one at a time)

```
mkdir C:\DELETE_ME_probe_i5
```
Copy `worker_spreading_probe.py` into that folder, then:
```
cd /d C:\DELETE_ME_probe_i5
certutil -hashfile worker_spreading_probe.py SHA256
```
Expected, as its hash line: `049d4f4e154089fac0f3587eccbd67aa1c77b64645eea7e6da66642be04dd400` (older Windows may
print it in pairs with spaces: the same digits). Anything else: stop; the file is not the reviewed one.
```
where python
python -I -B -c "import sys, struct; print(sys.executable); print(sys.version); print(struct.calcsize('P') * 8, 'bit')"
```
Expected: the first path `where` prints is the per-user Python (ending `\AppData\Local\Programs\Python\Python315\
python.exe`), and the second command prints that same path, `3.15.2 ...` and `64 bit`. If the first path ends
`\WindowsApps\python.exe` (the Microsoft Store stub), or the version is not 3.15, or not 64 bit: stop and tell me.
```
python -I -B worker_spreading_probe.py topology --out topology_i5.json
echo EXIT %ERRORLEVEL%
```
Expected: first line `worker_spreading_probe v0.3 (6 December 2026); topology ...`; the layout (four cores, one
level-3 cache), plans saying "not placed: 1 cache group ...", the raw buffer, `record: ...topology_i5.json`, a
`RESULT:` line and `EXIT` with its code. Whatever the result, do not run it again.

## Sending it back

Attach `topology_i5.json` to the Claude web chat, with the window's text copied (or a screenshot if it fits). I commit
both under `exchange/CLAUDE_WEB_TOOLS/worker_spreading/evidence/` for the reviewer. Then the folder can be deleted
whenever you like.

## S on the i5 (only on the reviewer's PASS and the owner's separate GO)

P on the i5 ran at 10:15 (entry 725): one level-3 cache group of four cores, so nothing is ever placed there. S
still checks, on this PC, that 4 workers start, are proved, do the same invented work with the same answers whether
`off` or `auto`, and end cleanly. Each run takes a few seconds at 4 workers. Watch the package temperature as a
precaution. **To stop a run:** Ctrl+C in that window (the probe stops giving out tasks, waits 5 s, ends its own
workers and reports `RESULT: STOPPED`); never end processes in Task Manager. If it reports `NOT PROVED GONE` or
`UNPROVED END`: run nothing else; look in Task Manager only for the process numbers that run printed on its
`APPLIED` lines, and tell me.

In the same folder, in a new Command Prompt window, one command at a time:

**1. The probe and the Python, checked again.**
```
cd /d D:\DELETE_ME_probe_i5
certutil -hashfile worker_spreading_probe.py SHA256
where python
python -I -B -c "import sys, struct, importlib.metadata as m; print(sys.executable); print(sys.version); print(struct.calcsize('P') * 8, 'bit'); print('numpy', m.version('numpy'), 'threadpoolctl', m.version('threadpoolctl'))"
dir S_*.json
```
Expected: the hash `049d4f4e...04dd400` as before; the per-user Python315 first, `3.15.2 ...`, `64 bit`, the numpy
and threadpoolctl versions; and `dir`
finding no `S_*.json` file ("File Not Found"). Anything else: stop and tell me.

**2. S with spread off.**
```
python -I -B worker_spreading_probe.py run --workers 4 --spread off --tasks 16 --ceiling 60 --task-limit 20 --label S_off_i5 --out S_off_i5.json
echo EXIT %ERRORLEVEL%
```
Expected: `PLAN: workers 4: not placed: spread is off`; four workers `NOT PLACED (as planned)` with `0x00000F (0-3)`
observed before and after importing NumPy; `RESULT: COMPLETE`; every worker `exit 0`; `tasks given out 16, done 16
of 16`; `SAMPLES: 32; outside the worker's expected processors 0`; `EXIT 0`.

**Checkpoint: go on to step 3 only if** step 2 printed `RESULT: COMPLETE` and `EXIT 0`, no `ATTENTION` line, and the
temperature looked normal. Otherwise stop and send me what you have; you may also simply decide not to go on.

**3. S with spread auto (your decision, after the checkpoint).**
```
python -I -B worker_spreading_probe.py run --workers 4 --spread auto --tasks 16 --ceiling 60 --task-limit 20 --label S_auto_i5 --out S_auto_i5.json
echo EXIT %ERRORLEVEL%
```
Expected: as step 2, but `PLAN: workers 4: not placed: 1 cache group with processors this program may use`.

**4. Compare: only if steps 2 and 3 both printed `RESULT: COMPLETE`.**
```
python -I -B worker_spreading_probe.py compare S_off_i5.json S_auto_i5.json
echo EXIT %ERRORLEVEL%
```
Expected: `tasks compared 16; different 0`; `SAME`; `EXIT 0`.

Send back the window's text and whichever JSON files exist; run nothing again; keep the folder (and the P evidence)
until the reviewer has seen it.
