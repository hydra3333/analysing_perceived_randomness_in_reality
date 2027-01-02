"""PCF (R-062), step 7a, part 1: pcf_flight.c as a 64-bit Windows DLL, and all PCF tests with it under Windows Python, in the cloud.

The DLL is built by Zig's C compiler (the package ziglang) without any library, and its tables of what it gives and what it needs are
read. Then Windows Python runs the PCF tests under Wine with that DLL. IT IS A REHEARSAL AND NO WINDOWS EVIDENCE: the real file is built
on the owner's PC at step 7b, with his compiler, and held to the same tests there.
Wine and a Windows Python as CLAUDE_WEB_TOOLS/windows_rehearsal_under_wine/README.txt has them (/tmp/w53), and ziglang on the path.
Run:   python3 -B part1_windows_rehearsal.py"""
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

REPOSITORY, WINE = Path(__file__).resolve().parents[3], Path('/tmp/w53')
DEV = REPOSITORY / 'a_p_r_i_r_DEV'
# What Windows calls when it loads a DLL that has no C library to do it; and the mark that a file uses floating point.
START = 'int DllMainCRTStartup(void *a, unsigned b, void *c) { (void) a; (void) b; (void) c; return 1; }\nint _fltused = 0;\n'


def main() -> None:
    with tempfile.TemporaryDirectory(dir=WINE) as name:
        folder = Path(name)
        for one in ('DB/PCF', 'DB/AV', 'src/evaluation'):
            shutil.copytree(DEV / one, folder / one, ignore=shutil.ignore_patterns('__pycache__', '*.so', '*.dll'))
        (folder / 'tests').mkdir()
        for file in ('pcf_fixtures.py', 'test_pcf_rules.py', 'test_pcf_path.py', 'test_pcf_flight.py'):
            shutil.copy(DEV / 'tests' / file, folder / 'tests')
        (folder / 'start.c').write_text(START)
        dll = folder / 'DB/PCF/pcf_flight.dll'
        subprocess.run([sys.executable, '-m', 'ziglang', 'cc', '-std=c11', '-target', 'x86_64-windows-gnu', '-mcpu=x86_64', '-O2', '-Wall',
                        '-Wextra', '-Werror', '-ffp-contract=off', '-shared', '-nostdlib', '-o', str(dll), str(DEV / 'DB/PCF/pcf_flight.c'),
                        str(folder / 'start.c')], check=True)
        made = dll.read_bytes()
        header = struct.unpack_from('<I', made, 0x3c)[0]
        machine, kind = struct.unpack_from('<H', made, header + 4)[0], struct.unpack_from('<H', made, header + 24)[0]
        gives, _, _, needs = struct.unpack_from('<IIII', made, header + 24 + 112)
        print(f'{dll.name}: {len(made):,} bytes; 64-bit Windows: {machine == 0x8664 and kind == 0x20b}; gives pcf_fly: '
              f'{gives > 0 and b"pcf_fly" in made}; other DLLs it asks for: {"none" if needs == 0 else "SOME"}')
        inside = 'Z:' + str(folder).replace('/', '\\')
        lines = ('@echo off', 'set PYTHONPATH=Z:\\tmp\\w53\\site', f'cd /d {inside}',
                 'python -B -c "import sys, numpy; print(sys.platform, sys.version.split()[0], numpy.__version__)"',
                 'python -B -m unittest discover -s tests -p "test_pcf_*.py"')
        (folder / 'run.bat').write_text(''.join(line + '\r\n' for line in lines), newline='')
        print(subprocess.run([str(WINE / 'w.sh'), str(folder / 'run.bat')], capture_output=True, text=True).stdout.strip())


if __name__ == '__main__':
    main()
