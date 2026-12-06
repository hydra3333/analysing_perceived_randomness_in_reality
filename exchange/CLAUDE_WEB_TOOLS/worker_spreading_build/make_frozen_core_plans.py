"""Make the suite's table of the frozen probe v0.4's `core` plans (RAT-154 section 7), for the regression test of
a_p_r_i_r_DEV/src/research/processor_layout.py.

What this file is for
    The production planner is the probe v0.4's `core` mode carried across. This program runs the FROZEN probe
    itself (its SHA-256 checked first) on every fixture the suite uses - the two real buffers (the 3900X's from
    TASK_T040's report, the i5's from P's record) and the probe's own built fixtures, plus one new fixture with a
    core of three logical processors (its expected plans made here, by the frozen probe, not claimed from its old
    self-test) - and writes, for each fixture, its buffer, the probe's reading of it, and for every count 1 to the
    cap the probe's plan: placed or not, the masks, the per-group counts and the per-die counts.

How to run it (in the cloud, from the repository's root; never on the owner's PCs)
    python -I -B exchange/CLAUDE_WEB_TOOLS/worker_spreading_build/make_frozen_core_plans.py
    It writes a_p_r_i_r_DEV/tests/processor_layout_frozen_plans.json (UTF-8, CRLF, sorted keys).

Which of the project's own modules it uses
    None; it loads the frozen probe from exchange/CLAUDE_WEB_TOOLS/worker_spreading/ by its path.
"""
import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PROBE = ROOT / 'exchange/CLAUDE_WEB_TOOLS/worker_spreading/worker_spreading_probe.py'
PROBE_SHA = 'cf6a37b379d4e045df942f671d186d5e6b9da44de6fc4a93f9360738d94bbf57'
OUTPUT = ROOT / 'a_p_r_i_r_DEV/tests/processor_layout_frozen_plans.json'


def load_probe():
    if hashlib.sha256(PROBE.read_bytes()).hexdigest() != PROBE_SHA:
        raise SystemExit('the probe is not the frozen v0.4')
    spec = importlib.util.spec_from_file_location('frozen_probe', PROBE)
    probe = importlib.util.module_from_spec(spec)
    sys.modules['frozen_probe'] = probe
    spec.loader.exec_module(probe)
    return probe


def fixtures(probe) -> list:
    """(name, buffer, usable mask) for every fixture."""
    report = (ROOT / 'CLAUDE_CODE_WORKING_FOLDER_TREE/outbox/REPORT_T040.md').read_text(encoding='utf-8')
    real_3900x = bytes.fromhex(re.search(r'"raw_buffer_hex": "([0-9a-f]+)"', report).group(1))
    real_i5 = bytes.fromhex(json.loads((ROOT / 'exchange/CLAUDE_WEB_TOOLS/worker_spreading/evidence/'
                                                'topology_i5.json').read_text(encoding='utf-8'))['raw_buffer_hex'])
    built, smt = probe.built_buffer, probe.smt_cores
    caches = [0x3F, 0xFC0, 0x3F000, 0xFC0000]
    all24, half24 = 0xFFFFFF, 0x555555
    return [
        ('3900X real (T040)', real_3900x, all24),
        ('i5-4670 real (P)', real_i5, 0xF),
        ('3900X without dies', built(smt(12), caches), all24),
        ('3900X with dies', built(smt(12), caches, [0xFFF, 0xFFF000]), all24),
        ('3900X one thread per core', built(smt(12), caches), half24),
        ('3900X two groups', built(smt(12), caches), 0x3F | 0x3F000),
        ('9900X-like', built(smt(12), [0xFFF, 0xFFF000], [0xFFF, 0xFFF000]), all24),
        ('unequal 2 and 6 cores', built(smt(8), [0xF, 0xFFF0]), 0xFFFF),
        ('partial SMT', built([0b1, 0b10, 0b1100, 0b110000], [0b11, 0b111100]), 0b111111),
        ('single and double cores in one group', built([0b1, 0b110, 0b1000, 0b110000], [0b111, 0b111000]),
         0b111111),
        ('unequal dies', built(smt(9), [0x3F, 0xFC0, 0x3F000], [0xFFF, 0x3F000]), 0x3FFFF),
        ('interleaved dies', built(smt(12), caches, [0x3F | 0xFC0000, 0xFC0 | 0x3F000]), all24),
        ('three-processor cores (new)', built([0x7, 0x38, 0x1C0, 0xE00], [0x3F, 0xFC0]), 0xFFF),
        ('i5 built', built([1, 2, 4, 8], [0xF]), 0xF),
        ('two efficiency classes', built(smt(4), [0x0F, 0xF0], efficiency=[1, 1, 0, 0]), 0xFF),
        ('untrusted', built(smt(4), [0x0F, 0x3C]), 0xFF),
    ]


def main() -> int:
    probe = load_probe()
    table = {'probe': 'worker_spreading_probe v0.4', 'probe_sha256': PROBE_SHA, 'fixtures': []}
    for name, buffer, usable in fixtures(probe):
        layout = probe.parse_layout(buffer)
        entry = {'name': name, 'buffer': buffer.hex(), 'usable': usable,
                 'reading': {'cores': layout.cores, 'caches_l3': layout.caches_l3, 'dies': layout.dies,
                             'efficiency': layout.efficiency, 'problems': len(layout.problems),
                             'notes': len(layout.notes)},
                 'plans': []}
        for count in range(1, probe.worker_cap(usable) + 1):
            made = probe.make_plan(layout, usable, count, 'core', True)
            entry['plans'].append({'workers': count, 'placed': made.placed,
                                   'masks': made.masks if made.placed else None,
                                   'counts': made.counts if made.placed else None,
                                   'die_counts': made.die_counts if made.placed else None})
        table['fixtures'].append(entry)
    text = json.dumps(table, sort_keys=True, indent=1) + '\n'
    OUTPUT.write_bytes(text.replace('\n', '\r\n').encode('utf-8'))
    print(f'{OUTPUT}: {len(table["fixtures"])} fixtures, '
          f'{sum(len(entry["plans"]) for entry in table["fixtures"])} plans')
    return 0


if __name__ == '__main__':
    sys.exit(main())
