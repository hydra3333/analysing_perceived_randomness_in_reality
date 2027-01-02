"""Wrap a decision log entry's bullets at 118, before record.py, so that it never finds a long line. usage: wrap_entry.py <LF text file>"""
import sys,textwrap
from pathlib import Path
p=Path(sys.argv[1]); blocks=[]
for l in p.read_text().strip('\n').split('\n'):
    if not blocks or not l or l.startswith(('- ','  - ','##')) or not blocks[-1][0] or blocks[-1][0].startswith('##'): blocks.append([l])
    else: blocks[-1].append(l.strip())
out=[]
for b in blocks:
    l=' '.join(b); ind='    ' if l.startswith('  - ') else '  '
    out+=[l] if not l or l.startswith('##') else textwrap.wrap(l,118,subsequent_indent=ind,break_long_words=False,break_on_hyphens=False)
assert max(map(len,out))<=120,[l for l in out if len(l)>120]
p.write_text('\n'+'\n'.join(out)+'\n')
