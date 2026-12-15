"""Plant one fault at a time in a copy of DEV's E_074 core (or its test-facing parts), run the E_074 tests, report."""
import shutil, subprocess, sys, tempfile, pathlib
DEV = pathlib.Path('.').resolve()
CORE = 'src/methods/E_074/core_v1.py'
FAULTS = [
 ('route 1 threshold: topples at four (> instead of >=)', 'while heights[place] >= THRESHOLD:', 'while heights[place] > THRESHOLD:'),
 ('route 2 threshold: topples at four', 'unstable = [place for place in range(size) if current[place] >= THRESHOLD]', 'unstable = [place for place in range(size) if current[place] > THRESHOLD]'),
 ('route 2: a neighbour missed at the join of the ring', '            current[(place + 1) % size] += 1', '            if place + 1 < size:\r\n                current[place + 1] += 1'),
 ('route 1: a neighbour missed at the join of the ring', 'for neighbour in ((place - 1) % size, (place + 1) % size):', 'for neighbour in ((place - 1) % size, min(place + 1, size - 1)):'),
 ('the exception of 2.2 dropped', 'whole_ring = length == size - 1 and heights[edge] == FULL - 1', 'whole_ring = False'),
 ('the exception taken for a place of 0 as well', 'whole_ring = length == size - 1 and heights[edge] == FULL - 1', 'whole_ring = length == size - 1'),
 ('runs cut in two at the join (start at place 0)', '    edge = full.index(False)', '    edge = size - 1'),
 ('route 1: the evidence taken after the deposit', '''        probes = probes_by_runs(heights)
        probe_total = sum(probes)
        whole_sum +=''', '''        for number in draw:
            heights[number - offset] += 1
            relax_by_stack(heights)
        probes = probes_by_runs(heights)
        probe_total = sum(probes)
        whole_sum +='''),
 ('route 2: the mean not taken off the drawn probes', 'evidence += sum(probes[number - offset] - mean for number in draw)', 'evidence += sum(probes[number - offset] for number in draw)'),
 ('route 2: c wrong (n in place of n - 1)', 'Fraction(drawn * (size - drawn), size * (size - 1))', 'Fraction(drawn * (size - drawn), size * size)'),
 ('route 1: k (n - k) replaced by k n', 'denominator = drawn * (size - drawn) * square_sum', 'denominator = drawn * size * square_sum'),
 ('route 1: W without the square of the total', 'square_sum += size * sum(probe * probe for probe in probes) - probe_total * probe_total', 'square_sum += size * sum(probe * probe for probe in probes)'),
 ('route 1: the sign of the strength lost', 'whole_sum * (size - 1) * (size * probes[place] - probe_total) / denominator', 'abs(whole_sum) * (size - 1) * (size * probes[place] - probe_total) / denominator'),
 ('the batch check removed', '    if _batch_state(counts) != heights:', '    if False:'),
 ('route 2: a whole draw swept only once', '        heights = relax_by_sweeps(deposited)[0]', '        heights = [h - 3 if h >= 3 else h for h in deposited]'),
 ('verify: MethodFailed not turned into ValueError', "        except MethodFailed as failure:\r\n            raise ValueError(f'{METHOD_ID} check: the second route failed: {failure}') from failure", "        except ZeroDivisionError as failure:\r\n            raise ValueError(f'{METHOD_ID} check: the second route failed: {failure}') from failure"),
 ('verify: the tolerance widened to 1e-3', 'RELATIVE_TOLERANCE = 1e-9', 'RELATIVE_TOLERANCE = 1e-3'),
 ('route 1: W = 0 not refused', '    if square_sum == 0:', '    if square_sum < 0:'),
 ('the minimum read as 103', 'if len(rows) < settings.minimum_earlier_draws:\r\n        return MethodOutput(barrels={})', 'if len(rows) < settings.minimum_earlier_draws - 1:\r\n        return MethodOutput(barrels={})'),
 ('route 1: the draw read one place too high', '            heights[number - offset] += 1\r\n            relax_by_stack(heights)', '            heights[(number - offset + 1) % size] += 1\r\n            relax_by_stack(heights)'),
 ('route 2: the probe adds two grains', '        probe[place] += 1', '        probe[place] += 2'),
]
original = (DEV / CORE).read_bytes().decode('ascii')
caught = 0
for name, old, new in FAULTS:
    if original.count(old) != 1:
        print('NOT PLANTED (text not found exactly once):', name); continue
    with tempfile.TemporaryDirectory() as tmp:
        copy = pathlib.Path(tmp) / 'DEV'
        shutil.copytree(DEV, copy, ignore=shutil.ignore_patterns('.venv', 'results', 'source_data', '__pycache__', 'transitory_data'))
        (copy / CORE).write_bytes(original.replace(old, new).encode('ascii'))
        run = subprocess.run([sys.executable, '-B', '-m', 'unittest', 'tests.test_research_method_E_074'], cwd=copy,
                             capture_output=True, text=True, timeout=600)
        failed = run.returncode != 0
        caught += failed
        last = [l for l in run.stderr.splitlines() if l.startswith(('FAILED', 'OK'))]
        print(('CAUGHT  ' if failed else 'MISSED  ') + name + '  [' + (last[-1] if last else '?') + ']')
print(caught, 'of', len(FAULTS), 'caught')
