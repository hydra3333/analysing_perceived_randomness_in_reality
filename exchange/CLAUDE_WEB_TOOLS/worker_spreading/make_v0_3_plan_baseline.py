"""Make the regression baseline of probe v0.3's plans (spread off and auto), from the frozen v0.3 file itself.

What this file is for
    Probe v0.4 adds a `core` spread mode and must leave `off` and `auto` exactly as v0.3 made them (the reviewer's
    turn 24). This script imports the FROZEN v0.3 probe (git blob f21419021e16f73e31118d67f9920764e4434727, SHA-256
    049d4f4e...04dd400), never v0.4, and records every plan v0.3 makes on a fixed set of layout buffers (invented ones
    built by v0.3's own fixture builder, and the two real buffers P read on the 3900X and the i5), for every allowed-
    processor mask listed, every worker count from 1 to the cap, both `off` and `auto`, on and off Windows. The
    buffers themselves are stored in the baseline (hexadecimal), so that the check parses exactly the same bytes.
    worker_spreading_probe_tests.py (case `plan_regression`) compares v0.4's plans with this baseline.

How it is run (offline, once; anyone may repeat it to check the committed baseline)
    git show f21419021e16f73e31118d67f9920764e4434727 > v03_frozen.py
    python -I -B make_v0_3_plan_baseline.py v03_frozen.py worker_spreading_probe_v0_3_plan_baseline.json
    It refuses unless the file's SHA-256 is v0.3's. Written on Opus, 6 December 2026.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
from pathlib import Path

V03_SHA256 = '049d4f4e154089fac0f3587eccbd67aa1c77b64645eea7e6da66642be04dd400'
EVIDENCE = Path(__file__).resolve().parent / 'evidence'


def load_v03(path: Path):
    """The frozen v0.3 module, after checking its SHA-256."""
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != V03_SHA256:
        raise SystemExit(f'REFUSED: {path} is not probe v0.3 (SHA-256 {digest})')
    spec = importlib.util.spec_from_file_location('probe_v03_frozen', path)
    module = importlib.util.module_from_spec(spec)
    sys.modules['probe_v03_frozen'] = module                  # dataclasses look their module up while defining
    spec.loader.exec_module(module)
    return module


def real_buffers() -> dict:
    """The raw buffers P read on the two PCs (from the committed evidence)."""
    report = (Path(__file__).resolve().parents[3] / 'CLAUDE_CODE_WORKING_FOLDER_TREE' / 'outbox' / 'REPORT_T040.md')
    text = report.read_text(encoding='ascii')
    marker = '"raw_buffer_hex": "'
    start = text.index(marker) + len(marker)
    ryzen = text[start:text.index('"', start)]
    i5 = json.loads((EVIDENCE / 'topology_i5.json').read_text(encoding='ascii'))['raw_buffer_hex']
    return {'real_3900X_P': ryzen, 'real_i5_P': i5}


def fixtures(v03) -> list:
    """(name, buffer hex, [allowed masks]) for every layout in the baseline."""
    smt = v03.smt_cores
    build = v03.built_buffer
    ryzen_caches = [0x3F, 0xFC0, 0x3F000, 0xFC0000]
    whole24, half24 = 0xFFFFFF, 0x555555
    items = [
        ('3900X_no_dies', build(smt(12), ryzen_caches), [whole24, half24, 0x3F | 0x3F000, 0x3F, 0xFFF]),
        ('3900X_dies', build(smt(12), ryzen_caches, [0xFFF, 0xFFF000]), [whole24, half24, 0x3F | 0x3F000]),
        ('3900X_one_die', build(smt(12), ryzen_caches, [whole24]), [whole24]),
        ('9900X_like', build(smt(12), [0xFFF, 0xFFF000], [0xFFF, 0xFFF000]), [whole24]),
        ('unequal_2_6', build(smt(8), [0xF, 0xFFF0]), [0xFFFF]),
        ('partial_smt', build([0b1, 0b10, 0b1100, 0b110000], [0b11, 0b111100]), [0b111111]),
        ('hybrid', build(smt(4), [0x0F, 0xF0], efficiency=[1, 1, 0, 0]), [0xFF]),
        ('legacy_cache_form', build(smt(12), ryzen_caches, legacy=True), [whole24]),
        ('i5_built', build([1, 2, 4, 8], [0xF]), [0xF]),
        ('untrusted_overlap', build(smt(4), [0x0F, 0x3C]), [0xFF]),
    ]
    result = [(name, buffer.hex(), masks) for name, buffer, masks in items]
    real = real_buffers()
    result.append(('real_3900X_P', real['real_3900X_P'], [whole24, half24, 0x3F | 0x3F000]))
    result.append(('real_i5_P', real['real_i5_P'], [0xF]))
    return result


def main(argv: list) -> int:
    """Write the baseline."""
    if len(argv) != 2:
        print(__doc__)
        return 2
    v03 = load_v03(Path(argv[0]))
    entries = []
    for name, buffer_hex, masks in fixtures(v03):
        layout = v03.parse_layout(bytes.fromhex(buffer_hex))
        for usable in masks:
            for count in range(1, v03.worker_cap(usable) + 1):
                for spread in ('off', 'auto'):
                    for windows64 in (True, False):
                        plan = v03.make_plan(layout, usable, count, spread, windows64)
                        entries.append({'fixture': name, 'usable': usable, 'workers': count, 'spread': spread,
                                        'windows64': windows64, 'placed': plan.placed, 'masks': plan.masks,
                                        'domains': plan.domains, 'counts': plan.counts,
                                        'die_counts': plan.die_counts, 'words': plan.words})
    baseline = {'made_by': 'make_v0_3_plan_baseline.py from probe v0.3', 'v03_sha256': V03_SHA256,
                'buffers': {name: buffer_hex for name, buffer_hex, _ in fixtures(v03)}, 'plans': entries}
    text = json.dumps(baseline, indent=1, ensure_ascii=True)
    Path(argv[1]).write_bytes(text.replace('\n', '\r\n').encode('ascii') + b'\r\n')
    print(f'baseline: {len(entries)} plans from {len(baseline["buffers"])} buffers written to {argv[1]}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
