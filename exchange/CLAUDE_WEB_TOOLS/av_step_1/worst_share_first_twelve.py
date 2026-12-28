"""AV: who holds the first 50 places in each of the first twelve INVENTED fair histories (worst_share.py, one by one).
Run from a_p_r_i_r_DEV: python3 -B <this file>"""
import sys; sys.path[:0]=['src','src/methods','DB/system','DB/AV','../exchange/CLAUDE_WEB_TOOLS/av_step_1']
import worst_share
from multiprocessing import Pool
with Pool(2) as p:
    for g in ('POWERBALL','OZLOTTO'):
        for n,r in zip(range(1,13),p.map(worst_share.one,[(g,n) for n in range(1,13)],chunksize=1)): print(g,n,'WORST of 50 by hits %.0f, points %.0f; averages TOP %.1f WORST %.1f gap %+.1f'%(r[0],r[1],r[2],r[3],r[3]-r[2]))
