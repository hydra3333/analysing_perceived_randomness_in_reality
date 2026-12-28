// AV: who holds the first 50 places in part 11 of a report page, counted by the page's own ranking(). It prints no drawn number.
// node count_first_places.js <page>
const root = require('child_process').execSync('npm root -g').toString().trim();
const { chromium } = require(root + '/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' }), p = await b.newPage({ viewport: { width: 1280, height: 900 } });
  await p.goto('file://' + process.argv[2]);
  const out = await p.evaluate(() => {
    const res = { verdict: document.querySelector('#verdict').textContent, kind: HELD.kind, games: [] };
    for (const [g, held] of HELD.games.entries()) {
      const s = document.querySelector('#game'); s.value = String(g); s.dispatchEvent(new Event('change'));
      for (const kinds of [['TOP', 'COST'], ['TOP', 'DENSITY'], ['TOP', 'COST', 'DENSITY']]) for (const score of ['hits', 'points']) {
        const e = ranking(kinds, score), first = e.filter(x => x.place <= 50), n = {};
        first.forEach(x => n[x.kind] = (n[x.kind] || 0) + 1);
        const top = e.filter(x => x.kind === 'TOP')[0];
        const av = k => { const v = e.filter(x => x.kind === k).map(x => x[score]); return (v.reduce((a, c) => a + c, 0) / v.length).toFixed(1); };
        res.games.push([held.game || g, kinds.join('+'), score, 'shown ' + first.length, JSON.stringify(n), 'first TOP at place ' + top.place + ' with ' + top[score], 'leader ' + e[0].kind + ' ' + e[0][score], 'averages ' + kinds.map(k => k + ' ' + av(k)).join(', ')].join(' | '));
      }
    }
    return res;
  });
  console.log(JSON.stringify(out, null, 1)); await b.close();
})();
