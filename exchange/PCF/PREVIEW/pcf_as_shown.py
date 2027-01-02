"""The words and tables of the sample report as they show on opening (Powerball), as text, for a reader who cannot open the page.
usage: pcf_as_shown.py <the page> <the text file>   (needs playwright and Google Chrome)"""
import sys
from playwright.sync_api import sync_playwright
from pathlib import Path
import unicodedata
JS='''() => { const out=[]; const top=8;
 const walk=e=>{ if(e.tagName==='TABLE'){ const rows=[...e.rows]; if(!rows.length) return; rows.slice(0,top+1).forEach(r=>out.push('  | '+[...r.cells].map(c=>c.innerText.replace(/\\s+/g,' ').trim()).join(' | ')+' |')); if(rows.length>top+1) out.push('  ... '+(rows.length-top-1)+' more rows'); return; }
  if(['H1','H2','H3','P','SUMMARY'].includes(e.tagName)){ const t=e.innerText.replace(/\\s+/g,' ').trim(); if(t) out.push((e.tagName[0]==='H'?'\\n'+'#'.repeat(+e.tagName[1])+' ':'')+t); return; }
  if(e.tagName==='LABEL'){ const s=e.querySelector('select'); out.push('  [choice] '+e.firstChild.textContent.trim()+': '+[...s.options].map(o=>o.text).join(' / ')); return;}
  if(e.tagName==='svg'||e.tagName==='SCRIPT'||e.tagName==='STYLE'){ if(e.tagName==='svg') out.push('  [chart: one line, running hits less what luck gives, draw by draw, with a shaded band]'); return;}
  if(e.id==='order'){ out.push('  [buttons] '+e.innerText.replace(/\\s+/g,' ')); return;}
  if(e.tagName==='PRE'){ out.push(e.textContent.split('\\n').map(x=>'    '+x).join('\\n')); return;}
  if(e.tagName==='LI'){ out.push('  - '+e.innerText.replace(/\\s+/g,' ')); return;}
  if(!e.children.length){ const t=e.innerText&&e.innerText.trim(); if(t) out.push(t); return;}
  if(e.id==='named'){ out.push('  [box] '+e.innerText.replace(/\\s+/g,' ')); return;}
  if(e.id==='top') {out.push('[bar at the top] '+e.innerText.replace(/\\s+/g,' ')); return;}
  [...e.children].forEach(walk); };
 document.querySelectorAll('details').forEach(d=>d.open=true); walk(document.body); return out.join('\\n'); }'''
with sync_playwright() as p:
    import glob
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_page(viewport={'width':1400,'height':900})
    g.goto('file://' + sys.argv[1]); g.wait_for_timeout(1500)
    t=g.evaluate(JS); b.close()
t=t.replace('\u2212','-').replace('\u203a','>').replace('\u2039','<')
t=unicodedata.normalize('NFKD',t); print([c for c in t if ord(c)>126][:5])
import textwrap
lines=[]
for l in t.split('\n'):
    lines+= [l] if l.startswith('  |') or len(l)<=120 else textwrap.wrap(l,120,subsequent_indent='  ' if l.startswith('  ') else '')
head='''THE SAMPLE REPORT AS IT SHOWS ON OPENING (Powerball), copied from the page PCF_SAMPLE_REPORT_A_INVENTED.html as text.
Invented draws: pure chance. Long tables are cut after eight rows; the page has them whole, and the same for Oz Lotto.
'''
Path(sys.argv[2]).write_bytes((head+'\n'.join(lines)+'\n').replace('\n','\r\n').encode('ascii')); print(len(lines))
