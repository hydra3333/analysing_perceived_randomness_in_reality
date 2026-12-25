import pefile, glob, subprocess
U='/usr/lib/x86_64-linux-gnu/wine/x86_64-windows/ucrtbase.dll'
raw=open(U,'rb').read(); pe=pefile.PE(U,fast_load=True); pe.parse_data_directories([0])
names={e.name.decode() for e in pe.DIRECTORY_ENTRY_EXPORT.symbols if e.name}
need={}
for f in glob.glob('site/**/*.pyd',recursive=True)+glob.glob('site/**/*.dll',recursive=True):
    p=pefile.PE(f,fast_load=True); p.parse_data_directories([1])
    for d in getattr(p,'DIRECTORY_ENTRY_IMPORT',[]):
        if b'crt-' in d.dll.lower():
            for i in d.imports: need.setdefault(d.dll.decode().lower(),set()).add(i.name.decode())
print({k:len(v) for k,v in need.items()})
c=[n for m in need.values() for n in m if any(w in n for w in ('creal','cimag','cabs','carg','cexp','clog','csqrt','cpow','conj','cproj','csin','ccos','ctan','cacos','casin','catan','_Cbuild','_Cmul'))]
print(sorted(c))
import json; json.dump({k:sorted(v) for k,v in need.items()},open('need.json','w'))
