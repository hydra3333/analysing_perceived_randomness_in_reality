// AV, step 1: the movie's pairing against the study's (movie_pairs.py), number by number, and the words of MV-6.
// Run: node check_movie_pairs.js <DB_MOVIE.html> <pairs.json>. INVENTED draws only.
const root = require('child_process').execSync('npm root -g').toString().trim();
const { chromium } = require(root + '/playwright');
const fs = require('fs');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome' }), p = await browser.newPage({ viewport: { width: 1600, height: 900 } });
  const faults = []; p.on('pageerror', e => faults.push(e.message));
  let bad = 0;
  const ok = (words, good) => { if (!good) bad++; console.log((good ? 'PASS' : 'FAIL') + ': ' + words); };
  await p.goto('file://' + process.argv[2]);
  const theirs = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
  const found = await p.evaluate(theirs => {
    const ways = { DIST: 'distance', SQUARES: 'squares', DRAWN: 'drawn', FAR: 'greatest' };
    let seen = 0, wrong = 0; const first = [];
    GAMES.forEach((entry, g) => {
      $('game').value = g; chooseGame(); $('still').checked = true;
      for (const name in theirs) {
        const [id, shape, way] = name.split(' ');
        if (id !== entry.game) continue;
        $('pairing').value = ways[way];
        const cols = +shape.split('x')[1], spot = n => [(n - 1) % cols + .5, Math.floor((n - 1) / cols) + .5];
        theirs[name].forEach((back, t) => {
          const a = entry.draws[t].slice(1), b = entry.draws[t + 1].slice(1), partner = match(a.map(spot), b.map(spot));
          a.forEach((n, i) => { seen++; if (back[b[partner[i]]] !== n) { wrong++; if (first.length < 3) first.push(name + ' ' + t); } });
        });
      }
    });
    return { seen, wrong, first };
  }, theirs);
  ok(`${found.seen.toLocaleString()} movements in the movie are the study's: ${found.wrong} differ ${found.first}`, !found.wrong && found.seen > 0);
  const words = await p.evaluate(() => { $('game').value = 0; chooseGame(); at = 3; sub = 5; const said = [];
    for (const [c, b] of [[true, true], [true, false], [false, true], [false, false]]) { $('circles').checked = c; $('blobs').checked = b; draw(); said.push($('place').textContent); }
    return said; });
  ok('MV-6: with both layers off it says it is holding: ' + words.join(' | '), words.slice(0, 3).every(w => /moving to/.test(w)) && /holding until/.test(words[3]) && !/moving/.test(words[3]));
  await p.click('#note');
  ok('MV-6: a note gives the size of the picture: ' + (await p.inputValue('#notes')).match(/size \d+%/), /size 100%/.test(await p.inputValue('#notes')));
  ok('no faults in the page: ' + faults, !faults.length);
  console.log(bad ? bad + ' FAILED' : 'ALL PASS');
  await browser.close();
  process.exit(bad ? 1 : 0);
})();
