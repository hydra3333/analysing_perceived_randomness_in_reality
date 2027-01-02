"""Wrap a Markdown paper again at 118 after an edit. joined(text): every bullet and paragraph on one line, so that words can be
replaced; edit(text, [(old, new), ...]): each old exactly once; flow(text): wrapped again. LF in and out; the papers themselves are
CRLF and ASCII. Tables, headings and code stay as they are."""
import re, textwrap
from pathlib import Path
def flow(s):
    """Wrap bullets and paragraphs again; tables, headings and code stay."""
    items=[]; fence=False
    for l in s.split('\n'):
        if l.startswith('```'): fence=not fence; items.append(l); continue
        if fence or not l.strip() or l.startswith(('#','|')): items.append(l); continue
        m=re.match(r'(\s*)(- |\d+\. )',l)
        if m or not items or not items[-1].strip() or items[-1].startswith(('#','|','```')): items.append(l)
        else: items[-1]+=' '+l.strip()
    out=[]; fence=False
    for l in items:
        if l.startswith('```'): fence=not fence; out.append(l); continue
        if fence or not l.strip() or l.startswith(('#','|')): out.append(l); continue
        m=re.match(r'(\s*)(- |\d+\. )?(.*)',l); lead=m[1]+(m[2] or '')
        out.extend(textwrap.wrap(m[3],118,initial_indent=lead,subsequent_indent=' '*len(lead),break_long_words=False,break_on_hyphens=False))
    return '\n'.join(out).rstrip('\n')+'\n'
def joined(s):
    items=[]; fence=False
    for l in s.split('\n'):
        if l.startswith('```'): fence=not fence; items.append(l); continue
        if fence or not l.strip() or l.startswith(('#','|')): items.append(l); continue
        m=re.match(r'(\s*)(- |\d+\. )',l)
        if m or not items or not items[-1].strip() or items[-1].startswith(('#','|','```')): items.append(l)
        else: items[-1]+=' '+l.strip()
    return '\n'.join(items)
def edit(s,pairs):
    for a,b in pairs:
        assert s.count(a)==1,(s.count(a),a[:120]); s=s.replace(a,b)
    return s
