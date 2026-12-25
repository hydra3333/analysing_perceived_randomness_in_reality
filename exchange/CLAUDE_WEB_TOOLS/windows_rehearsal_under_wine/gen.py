import json
need=json.load(open('need.json'))['api-ms-win-crt-math-l1-1-0.dll']
import re
CX={'cabs','carg','catan','ccos','ccosh','cexp','cimag','clog','cpow','creal','csin','csinh','csqrt','ctan','ctanh'}
defs=[];code=['#include <complex.h>','#include <math.h>','typedef struct{double r,i;}D;typedef struct{float r,i;}F;',
 'static double complex dc(D a){return a.r+I*a.i;} static D cd(double complex z){D a={__real__ z,__imag__ z};return a;}',
 'static D up(F a){D b={a.r,a.i};return b;} static F dn(D a){F b={(float)a.r,(float)a.i};return b;}']
for n in need:
    b=n.rstrip('fl') if n not in CX else n
    suf='' if n in CX else n[-1]
    if n in CX or (n[:-1] in CX and n[-1] in 'fl'):
        base=n if n in CX else n[:-1]
        T='F' if suf=='f' else 'D'; S='float' if suf=='f' else 'double'
        a='dc(up(a))' if T=='F' else 'dc(a)'; b2=a.replace('(a)','(b)')
        if base in('cabs','carg','creal','cimag'):
            code.append(f'{S} w_{n}({T} a){{return ({S}){base}({a});}}')
        elif base=='cpow':
            code.append(f'{T} w_{n}({T} a,{T} b){{D r=cd(cpow({a},{b2}));return '+('dn(r)' if T=='F' else 'r')+';}')
        else:
            code.append(f'{T} w_{n}({T} a){{D r=cd({base}({a}));return '+('dn(r)' if T=='F' else 'r')+';}')
        defs.append(f'  {n}=w_{n}')
    else: defs.append(f'  {n}=ucrtbase.{n}')
open('shim.c','w').write('\n'.join(code)); open('shim.def','w').write('LIBRARY "fix-ms-win-crt-math-l1-1-0.dll"\nEXPORTS\n'+'\n'.join(defs)+'\n')
