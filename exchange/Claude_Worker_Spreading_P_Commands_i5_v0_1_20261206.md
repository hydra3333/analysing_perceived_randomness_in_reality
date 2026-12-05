# The worker-spreading probe's topology (P) on the i5-4670: the owner's own commands

**From:** the Claude web chat (on Opus). **For:** the reviewer's review, then the owner, who runs these himself on the
i5 (C6-02, entry 715) **only after his GO**. P is read only: no worker is started, nothing numerical is imported,
nothing is set or installed, no setting of the PC is changed; it writes one JSON file in the folder it is run in.
About a second, no load.

## What you need

1. **The probe file**, `worker_spreading_probe.py` v0.3, from the repository's
   `exchange/CLAUDE_WEB_TOOLS/worker_spreading/` (after `git pull` on the 3900X, copied by USB stick; or GitHub's
   "Download raw file" on the i5).
2. **A Python on the i5, 64-bit, 3.10 or later**, used by its full path as an interpreter only: for example the
   `.venv\Scripts\python.exe` of the tree on that PC. Nothing is installed into it and it is not activated; P does
   not need NumPy. **Please tell me which path you will use**, and I will put it into the commands below for the
   reviewer to see before your GO.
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
"<PYTHON>" -I -B worker_spreading_probe.py topology --out topology_i5.json
echo EXIT %ERRORLEVEL%
```
Expected: first line `worker_spreading_probe v0.3 (6 December 2026); topology ...`; the layout (four cores, one
level-3 cache), plans saying "not placed: 1 cache group ...", the raw buffer, `record: ...topology_i5.json`, a
`RESULT:` line and `EXIT` with its code. Whatever the result, do not run it again.

## Sending it back

Attach `topology_i5.json` to the Claude web chat, with the window's text copied (or a screenshot if it fits). I commit
both under `exchange/CLAUDE_WEB_TOOLS/worker_spreading/evidence/` for the reviewer. Then the folder can be deleted
whenever you like.
