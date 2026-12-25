# Wine 9 has no CopyFile2: a plain copy in its place (for the cloud rehearsal under Wine only)
import _winapi
def _copy(src, dst, flags=0, progress=None):
    with open(src, 'rb') as a, open(dst, 'wb') as b:
        while part := a.read(1 << 20):
            b.write(part)
_winapi.CopyFile2 = _copy
