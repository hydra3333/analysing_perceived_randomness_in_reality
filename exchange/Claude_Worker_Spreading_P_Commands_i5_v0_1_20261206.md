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
