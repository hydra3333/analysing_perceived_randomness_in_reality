"""R-065: what the project's own backup and unpacking do with reports that lie in ZIPs. Invented trees in a temporary folder, in the cloud.

Two trees with the same reports of 449 invented draws: one with loose files, as now; one with a ZIP for each draw. Each is backed up by
infrastructure/backup/backup.py and unpacked by infrastructure/installer/zip_check.py, the code of Backup.bat and Copy_From_Backup.bat, and
every file that comes out is set beside the one that went in. The files of one draw are copied from a folder of reports made by the
project's own program; each copy has its draw's number written into its first line, so that no two are the same.
Run from a_p_r_i_r_DEV with PYTHONPATH=.:src:src/methods:tests:
    python3 -B ../exchange/CLAUDE_WEB_TOOLS/zip_reports/zip_in_a_backup.py <a folder of one draw's reports, d01160>"""
import io
import sys
import tempfile
import zipfile
from datetime import datetime
from pathlib import Path
from time import perf_counter

import research_fixtures as fx
from infrastructure.backup import backup
from infrastructure.installer import zip_check
from infrastructure.shared import settings

DRAWS, PLACE = range(1149, 1598), 'results/research/POWERBALL/reports'
KINDS = {'.txt': 'texts', '.csv': 'csv', '.xlsx': 'workbook'}


def files_of(draw: int, source: list) -> list:
    """[(name, bytes), ...] of one invented draw."""
    return [(name.replace('d01160', f'd{draw:05}'), data if name.endswith('.xlsx') else f'# {draw}\n'.encode() + data)
            for name, data in source]


def filled(root: Path, source: list, zipped: bool) -> tuple:
    """(the tree, how many files it has, their bytes)."""
    tree, count, size = fx.make_tree(root, role='DEV'), 0, 0
    for draw in DRAWS:
        its = files_of(draw, source)
        if zipped:
            inside = io.BytesIO()
            with zipfile.ZipFile(inside, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
                for name, data in its:
                    archive.writestr(f'{KINDS[Path(name).suffix]}/{name}', data)
            its = [(f'draws/POWERBALL_d{draw:05}_REPORTS.zip', inside.getvalue())]
        else:
            its = [(f'rankings/d{draw:05}/{name}', data) for name, data in its]
        for name, data in its:
            path = tree / PLACE / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            count, size = count + 1, size + len(data)
    return tree, count, size


def main(folder: Path) -> None:
    source = [(path.name, path.read_bytes()) for path in sorted(folder.iterdir())]
    for zipped in (False, True):
        with tempfile.TemporaryDirectory() as root:
            tree, count, size = filled(Path(root) / 'x', source, zipped)
            begun = perf_counter()
            made = backup.make_backup(settings.read_settings(tree), 'on demand', datetime.now())
            packed = perf_counter() - begun
            begun = perf_counter()
            out = zip_check.stage_backup(made, Path(root) / 'unpacked')
            unpacked = perf_counter() - begun
            there = sorted(path for path in (tree / PLACE).rglob('*') if path.is_file())
            same = sum((out / path.relative_to(tree)).read_bytes() == path.read_bytes() for path in there)
            more = len([path for path in (out / PLACE).rglob('*') if path.is_file()]) - len(there)
            print(f'{"A ZIP FOR EACH DRAW" if zipped else "LOOSE FILES, as now"}: {count:,} report files, {size / 1e6:.1f} MB')
            print(f'  backed up in {packed:.1f} s: {made.stat().st_size / 1e6:.1f} MB; checked and unpacked in {unpacked:.1f} s')
            print(f'  out of the backup, the same byte for byte and in the same place: {same:,} of {len(there):,}; others: {more}')
            if zipped:
                one = out / there[-1].relative_to(tree)
                with zipfile.ZipFile(one) as archive:
                    names = archive.namelist()
                    print(f'  One of them out of the backup, {one.name}: damaged members {archive.testzip()}; it holds {len(names)} files, '
                          f'such as {names[0]}; and {sum(b"d01597" in name.encode() for name in names)} of them are named by its draw')


if __name__ == '__main__':
    main(Path(sys.argv[1]))
