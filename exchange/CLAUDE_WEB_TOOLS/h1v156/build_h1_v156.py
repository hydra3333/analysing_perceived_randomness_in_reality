"""Builds H-1 v156 from v155. The words of section 6ZZB in /tmp/w/h156_section.txt."""
import sys; sys.path.insert(0,'/home/claude/analysing_perceived_randomness_in_reality/exchange/CLAUDE_WEB_TOOLS/record_keeping')
from flow import flow
from pathlib import Path
H=Path('/home/claude/analysing_perceived_randomness_in_reality/doc/HANDOVER')
t=(H/'Claude_Primary_Handover_H1_v155.md').read_bytes().decode('ascii').replace('\r\n','\n')
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]); t=t.replace(a,b)
WHEN=sys.argv[1]; LAST=sys.argv[2]
new_head=flow(f"""# H-1 v156 - the Claude web chat's handover (H-1 v155 with a new section 6ZZB: PCF's A built, step 7a at its end)

Version v156, {WHEN}: H-1 v155 with a new section 6ZZB (entries 1666 to {LAST}) and the lines of sections 0, 6ZZA, 7, 8 and 9 that it touches put right: **PCF's A is built in the cloud: the rules and the flight in C, the database and the command, the report, and the whole tried on fair histories and on two worlds with a pattern put in. Every recipe has an ID that never changes (RAT-209). The reviewer reads parts 3 and 4. Nothing has run on the owner's PC; before his GO for 7b, how he compiles the C file is talked over with him**. Nothing else changed. Read 6A to 6ZZB after section 6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at entry 1417, in a session that reported Opus 5.6.

H-1 v155's header, kept:
""").rstrip('\n')
i=t.index('\n\n')
t=new_head+t[i+1:]
r("11. **For where the project stands now, section 6ZZA first, then 6ZZ,","11. **For where the project stands now, section 6ZZB first, then 6ZZA, 6ZZ,")
r("**This is the latest. Read it first, then 6ZZ, 6ZY, 6ZX, 6ZW, 6ZV, 6ZU and 6ZT.**","**What came after it is section 6ZZB: A built, in four parts.**")
i=t.index('## 7. Where everything is')
t=t[:i]+flow(Path('/tmp/w/h156_section.txt').read_text()).rstrip('\n')+'\n\n'+t[i:]
r("| PCF (R-062), his experiment | `exchange/PCF/` (section 6ZZA): `PCF_BASELINE.md`, `PCF_OPEN_ITEMS.md`, `DESIGN/`, `PREVIEW/`;","| PCF (R-062), his experiment | `exchange/PCF/` (sections 6ZZB and 6ZZA): `PCF_BASELINE.md`, `PCF_OPEN_ITEMS.md`, `DESIGN/`, `PREVIEW/`, `BUILD/` (the evidence of step 7a, a script and its output each);")
r("`tools/cc_clone.py`; next task T056;","`tools/cc_clone.py`; next task T058;")
r("(H-1 v155; H-2 v169 or later)","(H-1 v156; H-2 v170 or later)")
a=t.index("**0. NEWEST (entry 1665):"); b=t.index("The one lottery (R-063) is",a)
t=t[:a]+f"""**0. NEWEST (entry {LAST}): his experiment PCF (R-062): A is built in the cloud (step 7a, its four parts); the
reviewer reads parts 3 and 4; then how he compiles the C file, talked over with him; then his GO for 7b, the first run
on his PC, on invented draws; section 6ZZB. """+t[b:]
(H/'Claude_Primary_Handover_H1_v156.md').write_bytes(t.replace('\n','\r\n').encode('ascii'))
long=[(n,len(l)) for n,l in enumerate(t.split('\n'),1) if len(l)>120 and not l.startswith('|')]; print('lines over 120:',long[:10])
b=(H/'Claude_Primary_Handover_H1_v155_introductory_blurb.md').read_bytes().decode('ascii').replace('\r\n','\n')
def q(x,y,n=1):
    global b
    assert b.count(x)==n,(b.count(x),x[:90]); b=b.replace(x,y)
b=b.replace('H-1 v155','H-1 v156').replace('Handover_H1_v155','Handover_H1_v156')
q('H-2 v169 or later','H-2 v170 or later')
q('with sections 6A to 6ZZA added since 13 December','with sections 6A to 6ZZB added since 13 December')
q('Its sections 0 to 10 and 6A to 6ZZA are current','Its sections 0 to 10 and 6A to 6ZZB are current')
q('WHERE THINGS STAND (2 January 2027, 16:02)',f'WHERE THINGS STAND ({WHEN})')
q('RESEARCH (H-1 v156 sections 6A to 6ZZA)','RESEARCH (H-1 v156 sections 6A to 6ZZB)')
q('READ H-1 v156 SECTION 6ZZA FIRST','READ H-1 v156 SECTION 6ZZB FIRST')
q('IN HAND (sections 6ZZA and 6ZZ)\nMY OWN','IN HAND (sections 6ZZB, 6ZZA and\n6ZZ) MY OWN')
q('exchange/PCF/PCF_BASELINE.md (v1.0)','exchange/PCF/PCF_BASELINE.md (v1.2)')
q("FOR STEP 7a: A's programs are built in the cloud, in four parts, the reviewer reading each. NOTHING RUNS ON MY PC AND","FOR STEP 7a. A's PROGRAMS ARE BUILT in the cloud, in four parts, and tried there; the reviewer reads each part. NOTHING\nHAS RUN ON MY PC AND")
q('H-1 v156 sections 6ZZA, 6ZZ,','H-1 v156 sections 6ZZB, 6ZZA, 6ZZ,')
i=b.index('---'); b=b[:i]+flow(b[i:])
(H/'Claude_Primary_Handover_H1_v156_introductory_blurb.md').write_bytes(b.replace('\n','\r\n').encode('ascii')); print([(n,len(l)) for n,l in enumerate(b.split('\n'),1) if len(l)>120])
