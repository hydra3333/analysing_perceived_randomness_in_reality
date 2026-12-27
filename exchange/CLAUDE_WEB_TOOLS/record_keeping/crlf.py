"""Give files the project's form: ASCII, no trailing space, a last line end, CRLF. usage: crlf.py <files>"""
import sys
for p in sys.argv[1:]:
    b=open(p,'rb').read(); t=b.replace(b'\r\n',b'\n'); assert t.isascii() and b'\0' not in t,p
    assert t.endswith(b'\n'),p
    bad=[i for i,l in enumerate(t.split(b'\n'),1) if l.rstrip()!=l]; assert not bad,(p,bad[:5])
    open(p,'wb').write(t.replace(b'\n',b'\r\n'))
