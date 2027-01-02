"""PCF (R-062): what does the flight routine in C (pcf_fly.c) ask for on Windows? It is built here, in the cloud, as a 64-bit Windows DLL
with Zig's C compiler (the package ziglang), without any library, and its tables of what it gives and what it needs are
read. It is not loaded: that needs Windows.   python3 -B fly_for_windows.py"""
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

HERE, START = Path(__file__).resolve().parent, 'int DllMainCRTStartup(void *a, unsigned b, void *c) { return 1; }\n'

if __name__ == '__main__':
    folder = Path(tempfile.mkdtemp())
    (folder / 'start.c').write_text(START)
    subprocess.run([sys.executable, '-m', 'ziglang', 'cc', '-target', 'x86_64-windows-gnu', '-mcpu=x86_64', '-O2', '-shared', '-nostdlib',
                    '-Wl,--export-all-symbols', '-o', str(folder / 'pcf_fly.dll'), str(HERE / 'pcf_fly.c'), str(folder / 'start.c')],
                   check=True)
    made = (folder / 'pcf_fly.dll').read_bytes()
    header = struct.unpack_from('<I', made, 0x3c)[0]
    machine, kind = struct.unpack_from('<H', made, header + 4)[0], struct.unpack_from('<H', made, header + 24)[0]
    gives, _, _, needs = struct.unpack_from('<IIII', made, header + 24 + 112)
    print(f'pcf_fly.dll: {len(made):,} bytes; 64-bit Windows: {machine == 0x8664 and kind == 0x20b}; '
          f'gives something: {gives > 0}, the name fly: {b"fly" in made}; the table of other DLLs it needs: {needs} bytes, '
          f'so {"none" if needs == 0 else "SOME"}')
