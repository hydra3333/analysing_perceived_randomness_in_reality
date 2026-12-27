// AV, step 1: the report's page in a real browser, against the databases it was made from. INVENTED draws only.
// Run: node check_av_page.js <AV_REPORT_INVENTED.html> <facts.json, from av_page_facts.py>
const root = require('child_process').execSync('npm root -g').toString().trim();
const { chromium } = require(root + '/playwright');
const fs = require('fs');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome' }), p = await browser.newPage({ viewport: { width: 1400, height: 900 } });
  const faults = [], net = [];
  p.on('pageerror', e => faults.push(e.message)); p.on('request', r => { if (!/^(file|blob|data):/.test(r.url())) net.push(r.url()); });
  let bad = 0;
  const ok = (words, good) => { if (!good) bad++; console.log((good ? 'PASS' : 'FAIL') + ': ' + words); };
  const facts = JSON.parse(fs.readFileSync(process.argv[3], 'utf8')), text = id => p.locator('#' + id).innerText();
  await p.goto('file://' + process.argv[2]);
  ok('it says what it is: ' + await text('banner'), /^INVENTED DRAWS: PURE CHANCE$/.test(await text('banner')));
  for (const [g, fact] of facts.entries()) {
    await p.selectOption('#game', String(g));
    const found = await p.evaluate(() => ({ hits: game.total.hits, points: game.total.points, keys: game.settings.map(s => s.key),
      worst: Object.fromEntries(Object.entries(game.last_seven).map(([rule, s]) => [rule, game.settings.map((_, m) => sum(s.hits, m, game.targets))])) }));
    const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
    ok(`${fact.game}: the names of the ${fact.keys.length} combinations, their hits and their points are the database's`,
       same(found.keys, fact.keys) && same(found.hits, fact.hits) && same(found.points, fact.points));
    ok(`${fact.game}: WORST's hits by both rules are the database's`, same(found.worst, fact.worst));
    // every goal the page draws is the database's; and the box it wants
    const goals = await p.evaluate(rows => {
      let wrong = 0;
      for (const [m, place, number, start, across, down, goalX, goalY, wanted, given] of rows) {
        const one = forecast(m, place).find(q => q.number === number), s = game.settings[m];
        const near = (a, b) => Math.abs(a - b) < 1e-9;
        if (!one || !near(one.across, across) || !near(one.down, down) || !near(one.goalX, goalX) || !near(one.goalY, goalY)
            || one.wanted !== wanted || one.given !== given || (s.way !== 'TOGETHER' && one.path[s.arrows] !== start)) wrong++;
      }
      return wrong;
    }, fact.landings);
    ok(`${fact.game}: ${fact.landings.length.toLocaleString()} positions drawn as the database has them (path, arrow, goal, boxes): ${goals} differ`, goals === 0);
    await p.fill('#after', String(fact.board.after)); await p.dispatchEvent('#after', 'change');
    const board = await p.locator('#boardhits tr').nth(1).locator('td').allInnerTexts();
    ok(`${fact.game}: after draw ${fact.board.after} the scoreboard is led by ${board[1]}, ${board[2]} hits`, board[1] === fact.board.key && +board[2] === fact.board.hits && /Chosen as it went/.test(await text('afterwords')));
    for (const rule of ['FOLLOW_HITS', 'FOLLOW_POINTS']) {
      await p.selectOption('#which', rule);
      const rows = await p.locator('#bydraw tr').count(), last = await p.locator('#bydraw tr').last().locator('td').allInnerTexts();
      ok(`${fact.game}, ${rule}: ${rows - 1} draws; the last line adds up to ${last[11]} hits and ${last[12]} points`,
         rows - 1 === fact.followers[rule].draws && +last[11] === fact.followers[rule].hits && +last[12] === fact.followers[rule].points && last[1] === fact.followers[rule].last);
    }
    await p.check('#differ');
    ok(`${fact.game}: the two took different combinations on ${await p.locator('#bydraw tr').count() - 1} draws`, await p.locator('#bydraw tr').count() - 1 === fact.differ);
    await p.uncheck('#differ');
    const pictures = new Set();
    for (const step of [0, 1, 2, 3, 4, 5]) { await p.locator('.step').nth(step).click(); pictures.add(await p.locator('#picture').innerHTML()); }
    ok(`${fact.game}: the six steps draw six different pictures; the last has ${await p.locator('#picture rect.given').count()} boxes outlined`, pictures.size === 6 && await p.locator('#picture rect.given').count() === 7);
    const all = await p.evaluate(() => { let n = 0; for (let m = 0; m < game.settings.length; m += 7) for (const t of [0, 57, game.targets - 1]) { choose(m, t); n++; } return n; });
    ok(`${fact.game}: ${all} choices of combination and draw drawn without a fault`, !faults.length);
    for (const score of ['hits', 'points']) {
      await p.selectOption('#score3', score);
      const coloured = await p.evaluate(score => { let n = 0; for (let a = 1; a <= 5; a++) for (const e of game.edges) { $('arrows3').value = a; $('edge3').value = e; all(); n += document.querySelectorAll('.over.pick').length; } return n; }, score);
      ok(`${fact.game}: squares coloured by ${score}: ${coloured}, as the words say`, coloured === fact.above[score] && (await text('coloured')).includes(`Here ${coloured} are`));
    }
    await p.locator('#apart .pick').nth(9).click();
    ok(`${fact.game}: pressing a square shows that combination: ${await text('where7')}`, (await text('result')).startsWith(await text('where7')));
    const words = (await p.locator('body').innerText()).replace(/\s+/g, ' ');
    ok(`${fact.game}: each follower's rule stands beside its result, ties and all`, (words.match(/the first in the published order\. It earned only what that one got on this ONE draw/g) || []).length === 2);
    ok(`${fact.game}: nothing undefined or NaN is shown`, !/undefined|NaN|null/.test(words.replace(/NULL/g, '')));
  }
  await p.setViewportSize({ width: 800, height: 900 });
  ok('at 800 wide nothing but the wide tables runs past the side: ' + await p.evaluate(() => document.documentElement.scrollWidth), await p.evaluate(() => document.documentElement.scrollWidth) <= 1000);
  ok('it asks nothing of the network: ' + net.length, !net.length);
  ok('no faults: ' + faults, !faults.length);
  console.log(bad ? bad + ' FAILED' : 'ALL PASS');
  await browser.close();
  process.exit(bad ? 1 : 0);
})();
