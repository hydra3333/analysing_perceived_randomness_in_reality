"""PCF (R-062), step 7a, part 3: A whole with its report, as the command makes it, on an invented history, in the cloud.

The whole lists, the 200 test draws of both games, two later ones and the next, with two workers; then REPORT from each of the two
databases, to see what a report takes by itself and how large it is. Its times are the cloud's and say nothing of his PC.
Run from anywhere, with 2 GB of disk to spare:   python3 -B part3_whole_run.py"""
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from part2_whole_run import BUILD_C
from part2_windows_rehearsal import short, tree


def start(made: Path, *words) -> str:
    """What one start of the command prints, in a tree."""
    done = subprocess.run([sys.executable, '-I', '-B', str(made / 'DB/PCF/pcf_run.py'), *words], capture_output=True, text=True)
    return short(done.stdout + done.stderr).strip() + f'\nexit code {done.returncode}'


def main() -> None:
    with tempfile.TemporaryDirectory() as name:
        made = tree(Path(name), 'whole_DEV', 2)
        subprocess.run([sys.executable, '-B', '-c', BUILD_C], cwd=made, check=True)
        print(f'> PCF_A.bat INVENTED 6202\n{start(made, "INVENTED", "6202")}', flush=True)
        folder = Path(name) / 'whole_DEV experiments/R_062_PCF/R062A/INVENTED'
        for path in sorted(folder.glob('*.sqlite')):
            print(f'\n> PCF_A.bat REPORT {path.name}\n{start(made, "REPORT", path.name)}', flush=True)
        for path in sorted((folder / 'REPORTS').iterdir()):
            with zipfile.ZipFile(path) as its:
                print(f'{path.name}: {path.stat().st_size:,} bytes; ' + ', '.join(
                    f'{one.filename.rsplit("_", 1)[1]} {one.file_size:,}' for one in its.infolist()))


if __name__ == '__main__':
    main()
