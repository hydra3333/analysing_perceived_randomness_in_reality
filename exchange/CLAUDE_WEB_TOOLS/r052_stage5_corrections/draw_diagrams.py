import re,subprocess,sys,html
R='/home/claude/analysing_perceived_randomness_in_reality/a_p_r_i_r_DEV/DB/'
for g in ('POWERBALL','OZLOTTO'):
    t=open(R+f'DB_DIAGRAMS_{g}.md',encoding='utf-8').read()
    d=re.findall(r'```mermaid\n(.*?)```',t,re.S)
    body=''.join(f'<h3>{i}</h3><pre class="mermaid">{html.escape(x)}</pre>' for i,x in enumerate(d))
    open(f'/tmp/mm/{g}.html','w').write(f'<body style="background:#fff"><script src="node_modules/mermaid/dist/mermaid.min.js"></script>{body}<p id=o></p><script>mermaid.initialize({{startOnLoad:false}});mermaid.run().then(()=>document.getElementById("o").textContent="DONE "+document.querySelectorAll("svg").length+" of {len(d)}").catch(e=>document.getElementById("o").textContent="BAD "+e.message)</script>')
    o=subprocess.run(['google-chrome','--headless=new','--no-sandbox','--allow-file-access-from-files','--virtual-time-budget=60000','--dump-dom',f'file:///tmp/mm/{g}.html'],capture_output=True,text=True).stdout
    print(g,re.findall(r'<p id="o">(.*?)</p>',o), 'syntax errors:',o.count('Syntax error'))
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--allow-file-access-from-files','--virtual-time-budget=60000','--window-size=1500,6000','--screenshot=/tmp/mm/p.png','file:///tmp/mm/POWERBALL.html'],capture_output=True)
