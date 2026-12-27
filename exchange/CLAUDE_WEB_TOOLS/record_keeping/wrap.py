"""Break the lines of a decision log entry at 118: every line that begins "- " with its text on one line. usage: wrap.py <file>"""
import textwrap,sys
r=[]
for l in open(sys.argv[1]).read().rstrip('\n').split('\n'): r+= textwrap.wrap(l,118,subsequent_indent='  ',break_long_words=False,break_on_hyphens=False) if l.startswith('- ') else [l]
open(sys.argv[1],'w').write('\n'.join(r)+'\n')
