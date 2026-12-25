Rehearsing a Windows task in the cloud, under Wine (first used for TASK_T053, 24 and 25 December 2026).

WHY: the cloud is Linux, and Linux hides a class of faults (an open file can be removed there; a path has no case; a
.bat does not run). A rehearsal found 25 tests that would have ended in an error on the owner's PC, and showed that
the task's own program worked, before he spent any time on it. IT IS A REHEARSAL AND NEVER WINDOWS EVIDENCE.

HOW, in a folder /tmp/w53 (every path in these scripts says so; nothing of it lies in the repository):
 1. apt-get install -y --no-install-recommends wine64 wine gcc-mingw-w64-x86-64;  pip install uv pefile.
    Start Wine with an empty environment (env -i, as w.sh does): with the cloud's own it does not start.
 2. uv python install --install-dir /tmp/w53/py cpython-3.15-windows-x86_64-none; copy that folder to
    prefix/drive_c/Python315, and sitecustomize.py into its Lib (Wine 9 lacks CopyFile2).
 3. pip download the packages of requirements.txt as win_amd64 wheels for that Python into wh/, and unpack each into
    site/.
 4. need.py lists the C functions that numpy and scipy ask for; gen.py writes shim.c and shim.def, a small DLL with the
    complex functions Wine lacks. Build: x86_64-w64-mingw32-gcc -O2 -shared -static-libgcc -o
    fix-ms-win-crt-math-l1-1-0.dll shim.c shim.def -lm; put it in prefix/drive_c/windows/system32, and in every .pyd and
    .dll under site/ change the bytes api-ms-win-crt-math to fix-ms-win-crt-math (the same length).
 5. Link prefix/dosdevices/d: and e: to folders, and clone the repository at the owner's own E: path.
 6. mkvenv.sh makes a tree's .venv (pip does not run there); w.sh runs a .bat with piped streams (Windows Python does
    not start there without them) and prints its exit code.

WHAT WINE CANNOT SHOW: links and junctions (it makes none, and says that it did); icacls; whatever imports Python's
calendar module, so the updater's module (its strftime lacks a format); pip; the speed of anything.
