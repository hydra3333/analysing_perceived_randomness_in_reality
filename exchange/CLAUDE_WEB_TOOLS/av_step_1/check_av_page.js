// AV, step 1: the report's page in a real browser, against the databases it was made from. INVENTED draws only.
// Run: node check_av_page.js <AV_REPORT_INVENTED.html> <facts.json, from av_page_facts.py> [<a page of a run with --worst off>]
const root = require('child_process').execSync('npm root -g').toString().trim();
const { chromium } = require(root + '/playwright');
const fs = require('fs');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome' }), p = await browser.newPage({ viewport: { width: 1280, height: 900 } });
  const faults = [], net = [];
  p.on('pageerror', e => faults.push(e.message)); p.on('request', r => { if (!/^(file|blob|data):/.test(r.url())) net.push(r.url()); });
  let bad = 0;
  const same_words = (a, b) => JSON.stringify(a) === JSON.stringify(b);
  const ok = (words, good) => { if (!good) bad++; console.log((good ? 'PASS' : 'FAIL') + ': ' + words); };
  const facts = JSON.parse(fs.readFileSync(process.argv[3], 'utf8')), text = id => p.locator('#' + id).innerText();
  await p.goto('file://' + process.argv[2]);
  ok('it says what it is: ' + await text('banner'), await text('banner') === (facts[0].kind === 'REAL' ? 'REAL DRAWS' : 'INVENTED DRAWS: PURE CHANCE'));
  // the limits are the first run's: said in the answer itself and under it; and luck's places past the counted draws, only where so
  ok('the answer is held to the first run\'s limits, and under it stands that no later run is a test: ' + (await text('verdict')).slice(0, 60),
    /^Against the first run's limits: /.test(await text('verdict')) && /^Only the FIRST run of both games on real draws answers the question\. In a later run these limits are no test/.test(await text('first')));
  for (const [g, fact] of facts.entries()) {
    await p.selectOption('#game', String(g));
    const counted = { POWERBALL: 1597, OZLOTTO: 1714 }[fact.game], note = (await text('where')).includes(`counted to draw ${counted} and carried on to draw ${fact.last}: the average`);
    ok(`${fact.game}: that luck's places are carried on past draw ${counted} is said only in a run past it (this one ends at ${fact.last}): ${note}`, note === fact.last > counted);
  }
  const decided = await p.locator('#decision tr').allInnerTexts();
  ok('the decision is there for both games, the smaller chance first: ' + decided.slice(1).join(' | ').replace(/\t/g, ' '), decided.length === 3
     && /at most 0\.0250/.test(decided[1]) && +decided[1].split('\t')[4] <= +decided[2].split('\t')[4]);
  for (const [g, fact] of facts.entries()) {
    await p.selectOption('#game', String(g));
    // what is drawn: every average arrow points where the database's does, ends inside the picture, and is marked if it was shortened
    const drawn = await p.evaluate(rows => {
      const found = { lines: 0, turned: 0, outside: 0, short: 0, unmarked: 0, ends: 0 }, was = [at, target, step];
      step = 2;
      for (let i = 0; i < rows.length; i += 7) {
        choose(rows[i][0], rows[i][1]);
        const svg = document.querySelector('#picture svg'), unit = +svg.querySelector('rect').getAttribute('width');
        const wide = +svg.getAttribute('width'), tall = +svg.getAttribute('height'), marks = svg.querySelectorAll('.onward').length;
        let shortened = 0;
        for (const [, , number, across, down] of rows.slice(i, i + 7)) {
          const line = svg.querySelector(`line.average[data-from="${number}"]`);
          const [x1, y1, x2, y2] = ['x1', 'y1', 'x2', 'y2'].map(name => +line.getAttribute(name));
          const dx = (x2 - x1) / unit, dy = (y2 - y1) / unit, long = Math.hypot(across, down), here = Math.hypot(dx, dy);
          found.lines++;
          if (Math.abs(dx * down - dy * across) > 1e-6 * Math.max(1, long) || dx * across + dy * down < -1e-9) found.turned++;
          if (x2 < 0 || y2 < 0 || x2 > wide || y2 > tall) found.outside++;
          if (here < long - 1e-6) shortened++; else if (Math.abs(here - long) > 1e-6) found.ends++;
        }
        found.short += shortened;
        if (shortened !== marks) found.unmarked++;
      }
      step = was[2]; choose(was[0], was[1]);
      return found;
    }, fact.arrows);
    ok(`${fact.game}: ${drawn.lines.toLocaleString()} average arrows as drawn: ${drawn.turned} turned from the database's, ${drawn.outside} end outside `
       + `the picture, ${drawn.short.toLocaleString()} shortened (${drawn.unmarked} pictures without their marks), ${drawn.ends} others of the wrong length`,
       drawn.lines === fact.arrows.length && drawn.short > 0 && !drawn.turned && !drawn.outside && !drawn.unmarked && !drawn.ends);
    ok(`${fact.game}: 19 second results listed`, await p.locator('#second tr').count() === 20);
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
    ok(`${fact.game}: after draw ${fact.board.after} the scoreboard is led by ${board[1]}, ${board[2]} hits`, board[1] === fact.board.key && +board[2] === fact.board.hits);
    const next = await text('afterwords');
    ok(`${fact.game}: and it says whom each follower takes next: ${next}`, fact.takes.length === 2 && next.includes('FOLLOW THE MOST HITS takes ' + fact.takes[0])
       && next.includes('FOLLOW THE MOST POINTS takes ' + fact.takes[1]));
    for (const [draw, words] of [[fact.first + 48, /Standings only.*no follower has chosen yet/], [fact.first + 49, /takes .* takes /], [fact.last, /with hindsight/]]) {
      await p.fill('#after', String(draw)); await p.dispatchEvent('#after', 'change');
      ok(`${fact.game}: after draw ${draw}: ${(await text('afterwords')).slice(0, 60)}...`, words.test(await text('afterwords')));
    }
    for (const rule of ['FOLLOW_HITS', 'FOLLOW_POINTS']) {
      await p.selectOption('#which', rule);
      const rows = await p.locator('#bydraw tr').count(), last = await p.locator('#bydraw tr').last().locator('td').allInnerTexts();
      ok(`${fact.game}, ${rule}: ${rows - 1} draws; the last line adds up to ${last[11]} hits and ${last[12]} points`,
         rows - 1 === fact.followers[rule].draws && +last[11] === fact.followers[rule].hits && +last[12] === fact.followers[rule].points && last[1] === fact.followers[rule].last);
    }
    await p.check('#differ');
    ok(`${fact.game}: the two took different combinations on ${await p.locator('#bydraw tr').count() - 1} draws`, await p.locator('#bydraw tr').count() - 1 === fact.differ);
    ok(`${fact.game}: with only those shown, the totals say that the others are in them`, /with the draws not shown/.test(await text('bydraw')));
    await p.uncheck('#differ');
    const kept = [];
    for (const step of [0, 1, 2, 3, 4]) {
      await p.locator('.step').nth(step).click();
      kept.push((await text('outcome')) + /drawn\?/.test(await text('positions')) + /Drawn|got \d/.test(await text('result')));
    }
    await p.locator('.step').nth(5).click();
    ok(`${fact.game}: the outcome is shown at step 6 and not before`, kept.every(words => words === 'falsefalse') && /Then drawn.*hindsight/s.test(await text('outcome')));
    const chosen = await p.evaluate(() => { const rows = [], was = [at, target]; for (let m = 0; m < game.settings.length; m += 23) { choose(m, 5); rows.push([m,
      +$('last').innerText.match(/last draw in (\d+) of/)[1], $('divisions').innerText]); } choose(...was); return rows; });
    ok(`${fact.game}: how often ${chosen.length} combinations repeat the last draw, and what they won, are the database's`, chosen.every(([m, times, won]) =>
      times === fact.repeats[m] && (fact.divisions[m] || '0x0').split(' ').every(one => { const [division, count] = one.split('x');
        return !+division || won.includes(`${+division ? 'Division ' + division : 'no prize'}, ${(+count).toLocaleString('en-AU')} time`); })));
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
    // part 11: every selection by both scores, whole, against SQL's own ranking; then the first 100, and with those level; and under each, the same entries with their sevens for the next draw
    const lines = id => p.evaluate(id => [...document.querySelectorAll(`#${id} tr`)].slice(1).map(tr => [...tr.cells].map((td, i) =>
      i === 1 || i === 2 || i === 5 ? td.innerText : +td.innerText)), id);
    ok(`${fact.game}: the first shown are the first 100 of TOP and both WORSTs together`, await p.inputValue('#ranked') === 'TOP COST DENSITY'
       && await p.inputValue('#howmany') === 'FIRST' && (await lines('bypointstable')).length === 100);
    const options = await p.locator('#ranked option').evaluateAll(list => list.map(one => one.value));
    ok(`${fact.game}: the choices: ${options.join(', ')}`, same(options, Object.keys(fact.rankings)));
    let wrong = 0, compared = 0, cut = 0, whole = 0;
    for (const [kinds, by] of Object.entries(fact.rankings)) {
      await p.selectOption('#ranked', kinds);
      for (const [score, column] of [['points', 3], ['hits', 4]]) {
        const id = `by${score}table`, coming = `next${score}table`, rows = by[score], last = rows[99][column];
        const level = rows.filter(one => one[column] >= last).length;
        for (const [how, many] of [['ALL', rows.length], ['TIES', level], ['FIRST', 100]]) {
          await p.selectOption('#howmany', how);
          const shown = await lines(id), said = await p.locator(`#${id} p`).first().innerText();
          compared += shown.length;
          if (!same(shown, rows.slice(0, many).map(one => [...one.slice(0, 5), one[6]]))) wrong++;
          if (!same(await lines(coming), rows.slice(0, many).map(one => one.slice(0, 6)))) wrong++;
          const names = { 'TOP': 'TOP', 'WORST by cost': 'COST', 'WORST by density': 'DENSITY' }, at = score === 'points' ? 3 : 4;
          for (const name of Object.keys(names).filter(name => kinds.split(' ').includes(names[name]))) {
            const all = rows.filter(one => one[1] === name), held = rows.slice(0, many).filter(one => one[1] === name).length;
            const average = (all.reduce((sum, one) => sum + one[at], 0) / all.length).toFixed(1);
            if (!said.includes(`${held.toLocaleString('en-AU')} ${name}`) || !said.includes(`${name} ${average}`)) wrong++;
          }
          const told = how === 'FIRST' && level > 100;
          if (told !== /stops in the middle of a tie/.test(said) || (told && !said.includes(`: ${level - 100} more with ${last} ${score}`))) wrong++;
          if (!said.startsWith(`${many.toLocaleString('en-AU')} of ${rows.length.toLocaleString('en-AU')} entries`)) wrong++;
          told ? cut++ : whole++;
        }
      }
    }
    ok(`${fact.game}: the rankings: ${options.length} selections by both scores, all, the first 100, and with those level: ${compared.toLocaleString()} rows are `
       + `SQL's, in its order and places, divisions and all; as are the sevens under them; who holds the places, and the averages; the cut of a tie is said ${cut} times and needed as often; ${wrong} wrong`, !wrong && cut > 0 && whole > 0);
    await p.selectOption('#ranked', 'TOP COST DENSITY'); await p.selectOption('#howmany', 'ALL');
    for (const kind of ['TOP', 'COST']) {
      const entry = p.locator(`#byhitstable .entry[data-kind="${kind}"]`).nth(3), key = await entry.innerText();
      await entry.click();
      ok(`${fact.game}: pressing a ${kind} entry shows ${key}`, await text('where7') === key && (await text('worst')).includes(key));
    }
    await p.selectOption('#howmany', 'FIRST');
    const legend = await p.locator('#bypointstable p').last().innerText();
    ok(`${fact.game}: under both rankings: ${legend}`, legend.startsWith('Divisions: ') && legend === await p.locator('#byhitstable p').last().innerText());
    const tops = await p.evaluate(() => ['bypointstable', 'byhitstable', 'nextpointstable', 'nexthitstable'].map(id => $(id).getBoundingClientRect().top));
    ok(`${fact.game}: the two rankings stand side by side, 1280 wide, and so do the sevens for the next draw`, tops[0] === tops[1] && tops[2] === tops[3]);
    ok(`${fact.game}: under them: ${await text('nexthead')}`, await text('nexthead') === `What they give for draw ${fact.last + 1}, not yet drawn`
       && (await text('nextnote')).includes(`from the draws up to ${fact.last} and nothing later`) && /invented, so that draw will never come/.test(await text('nextnote')) === (fact.kind === 'INVENTED'));
    const words = (await p.locator('body').innerText()).replace(/\s+/g, ' ');
    ok(`${fact.game}: each follower's rule stands beside its result, ties and all`, (words.match(/the first in the published order \(this study's fixed list of combinations, not the order the balls came out\)\. It earned only what that one got on this ONE draw/g) || []).length === 2);
    ok(`${fact.game}: nothing undefined or NaN is shown`, !/undefined|NaN|null/.test(words.replace(/NULL/g, '')));
  }
  if (process.argv[4]) {
    const off = await browser.newPage({ viewport: { width: 1400, height: 900 } });
    off.on('pageerror', e => faults.push('worst off: ' + e.message));
    await off.goto('file://' + process.argv[4]);
    const left = await off.locator('#ranked option').allInnerTexts(), kinds = new Set(await off.locator('#byhitstable td:nth-child(2)').allInnerTexts());
    ok(`with --worst off only TOP can be ranked: ${left}; ${await off.locator('#byhitstable p').first().innerText()}`, same_words(left, ['TOP only']) && same_words([...kinds], ['TOP']));
  }
  await p.setViewportSize({ width: 800, height: 900 });
  ok('at 800 wide nothing but the wide tables runs past the side: ' + await p.evaluate(() => document.documentElement.scrollWidth), await p.evaluate(() => document.documentElement.scrollWidth) <= 1000);
  ok('it asks nothing of the network: ' + net.length, !net.length);
  ok('no faults: ' + faults, !faults.length);
  console.log(bad ? bad + ' FAILED' : 'ALL PASS');
  await browser.close();
  process.exit(bad ? 1 : 0);
})();
