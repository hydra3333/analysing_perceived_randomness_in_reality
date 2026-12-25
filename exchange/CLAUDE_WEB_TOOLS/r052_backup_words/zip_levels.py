import zipfile,time,glob,os
f=sorted(glob.glob('/tmp/t5/full_DEV/DB/DB_POWERBALL*.sqlite'))[-1]
for lv in (9,6,1):
    t=time.time()
    with zipfile.ZipFile('/tmp/zt.zip','w',zipfile.ZIP_DEFLATED,compresslevel=lv) as z: z.write(f,'a')
    d=time.time()-t; print(lv, f'{d:.1f}s', f'{os.path.getsize(f)/1e6/d:.0f} MB/s', f'{os.path.getsize("/tmp/zt.zip")/1e6:.1f} MB of {os.path.getsize(f)/1e6:.0f}')
