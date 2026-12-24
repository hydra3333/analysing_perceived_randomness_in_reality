"""R-052 stage 4, slice 7: draw the diagrams of a DB_DIAGRAMS document as GitHub would, to see that each can be drawn and read.

What this file is for
    GitHub draws a Mermaid block with the Mermaid program. This draws every block of the named documents with the same
    program in a browser on the cloud machine and writes a picture of each, with its size. It is evidence that the text is
    sound and a way to look at it; GitHub's own version of Mermaid and its page width may differ a little.
Which part of the specification it carries out
    exchange/ChatGPT_R052_DMD_Design_Requirement_20261222.md, section 2 ("Keep diagrams readable").
Which of the project's own modules it uses
    None.
What uses it
    Nothing: it is evidence.   Run:  python render_the_diagrams.py <mermaid.min.js> <folder for the pictures> <document> ...
"""
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

script, folder, documents = Path(sys.argv[1]), Path(sys.argv[2]), [Path(name) for name in sys.argv[3:]]
folder.mkdir(parents=True, exist_ok=True)
with sync_playwright() as playwright:
    browser = playwright.chromium.launch(executable_path='/usr/bin/google-chrome')
    page = browser.new_page(viewport={'width': 1400, 'height': 1000}, device_scale_factor=1.5)
    page.set_content('<body style="margin:0;background:white"><div id="here"></div></body>')
    page.add_script_tag(path=str(script))
    package = script.resolve().parents[1] / 'package.json'          # the program as npm unpacks it
    print('Mermaid', json.loads(package.read_text(encoding='utf-8'))['version'])
    page.evaluate('mermaid.initialize({startOnLoad: false})')
    failed = 0
    for document in documents:
        text = document.read_bytes().decode('utf-8').replace('\r\n', '\n')
        for number, block in enumerate(re.findall(r'(?ms)^```mermaid\n(.*?)^```$', text), 1):
            try:
                svg = page.evaluate('async ([id, text]) => (await mermaid.render(id, text)).svg', [f'd{number}', block])
            except Exception as fault:                          # a block that Mermaid refuses is the finding
                failed += 1
                print(f'  NOT DRAWN  {document.name} diagram {number}: {str(fault)[:200]}')
                continue
            page.evaluate('svg => { document.getElementById("here").innerHTML = svg }', svg)
            box = page.locator('#here svg').first
            wide, high = map(float, re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+) ([\d.]+)"', svg).groups())
            box.screenshot(path=str(folder / f'{document.stem}_{number}.png'))
            print(f'  drawn  {document.name} diagram {number}: {wide:.0f} by {high:.0f}, '
                  f'shown at {min(1.0, 1012 / wide):.0%} on a page 1012 wide')
    browser.close()
print('RENDER - END - ' + ('every diagram was drawn' if not failed else f'{failed} NOT drawn'))
sys.exit(1 if failed else 0)
