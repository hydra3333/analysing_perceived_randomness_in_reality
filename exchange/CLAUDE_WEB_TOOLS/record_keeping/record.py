"""Append an entry to the decision log and bring the continuity page's numbers to it. usage: record.py <entry number> <LF text file>"""
import re, subprocess, sys
from pathlib import Path
n = int(sys.argv[1]); entry = Path(sys.argv[2]).read_text(encoding='utf-8')
root = Path('/home/claude/analysing_perceived_randomness_in_reality')
assert entry.isascii() and entry.startswith(f'\n## {n}. ') and entry.endswith('.\n')
long = [l for l in entry.split('\n') if len(l) > 120]; assert not long, long
nums = entry.rstrip('\n').split('\n')[-1]; assert nums.startswith(f"- Next numbers: EX_") and f'entry {n + 1};' in nums
log = root / 'exchange/DECISIONS/DECISION_LOG.md'; lb = log.read_bytes()
assert f'entry {n};'.encode() in lb.rstrip().split(b'\r\n')[-1] and f'## {n}.'.encode() not in lb
page = root / 'exchange/CONTINUITY_NOW.md'; pt = page.read_bytes().decode('ascii')
old = re.findall(r"Next: (EX_\d+ \(Claude's\); entry \d+; RAT-\d+; task T\d+)\.", pt); assert len(old) == 1
pt = pt.replace('Next: ' + old[0] + '.', 'Next: ' + nums[len('- Next numbers: '):])
clock = subprocess.run(['date', '+%-d %B %Y, %H:%M'], env={'TZ': 'Australia/Adelaide'}, capture_output=True, text=True).stdout.strip()
pt, k = re.subn(r'\*\*Last updated:\*\* \d+ \w+ \d{4}, [\d:]+ \(entries 1116 to \d+', f'**Last updated:** {clock} (entries 1116 to {n}', pt); assert k == 1
for a, b in [tuple(p.read_text().rstrip('\n').replace('\n', '\r\n') for p in (Path(x + '.old'), Path(x + '.new'))) for x in sys.argv[3:]]:
    assert pt.count(a) == 1, (pt.count(a), a[:60]); pt = pt.replace(a, b)
log.write_bytes(lb + entry.replace('\n', '\r\n').encode('ascii')); page.write_bytes(pt.encode('ascii')); print('recorded', n)
