// Check DB_MOVIE.html in a real browser (Playwright), made by DB_MOVIE from INVENTED databases. No real draw is read.
// Run: node check_db_movie_page.js <DB_MOVIE.html> <the study's page of the same game and draws, or -> <picture>.png
const root = require('child_process').execSync('npm root -g').toString().trim();
const { chromium } = require(root + '/playwright');
const fs = require('fs');
(async () => {
  const [, , pageFile, , picture] = process.argv;
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const p = await browser.newPage({ viewport: { width: 1920, height: 950 }, acceptDownloads: true });
  const faults = [], net = [];
  p.on('pageerror', e => faults.push(e.message));
  p.on('request', r => { if (!/^(file|blob|data):/.test(r.url())) net.push(r.url()); });
  let bad = 0;
  const ok = (words, good) => { if (!good) bad++; console.log((good ? 'PASS' : 'FAIL') + ': ' + words); };
  const text = s => p.locator(s).textContent();
  const names = () => p.evaluate(() => boards.map(b => b.shape).join(' '));
  await p.goto('file://' + pageFile);

  ok('opens on ' + await text('#banner') + '; ' + await names(), /^REAL DRAWS: Powerball/.test(await text('#banner'))
     && await names() === '3x12 4x9 5x7 6x6 7x5 9x4 12x3 18x2' && await text('#play') === 'Play');
  ok('a list at the top names the games: ' + await p.locator('#game option').allTextContents(),
     (await p.locator('#game option').allTextContents()).join() === 'Powerball,Oz Lotto');
  await p.click('#note'); await p.keyboard.type('a powerball note');
  await p.click('#play'); await p.waitForTimeout(700);
  const before = await p.evaluate(() => ({ at, sub, playing }));
  await p.selectOption('#game', '1');
  const other = await p.evaluate(() => ({ playing, name: game.game, top: Math.max(...draws.flatMap(d => d.slice(1))), at }));
  ok('choosing the other game stops the first and shows only the other: ' + await text('#banner'),
     before.playing && !other.playing && other.name === 'OZLOTTO' && other.top > 35 && other.at === 0
     && await names() === '4x12 5x10 6x8 7x7 8x6 10x5 12x4 16x3' && await p.locator('canvas:visible').count() === 8);
  ok('the other game has its own notes, empty', await p.inputValue('#notes') === '');
  await p.click('#play'); await p.waitForTimeout(700);
  ok('Play runs the game chosen: ' + await text('#place'), await p.evaluate(() => playing && game.game === 'OZLOTTO' && (at || sub)));
  await p.click('#note'); await p.keyboard.type('an oz lotto note');
  await p.selectOption('#game', '0');
  const back = await p.inputValue('#notes');
  ok('back again: ' + back, back.includes('REAL Powerball') && back.endsWith('a powerball note'));
  await p.reload();
  await p.selectOption('#game', '1');
  ok('each game\'s notes are there after the page is opened again', (await p.inputValue('#notes')).endsWith('an oz lotto note'));
  const [file] = await Promise.all([p.waitForEvent('download'), p.click('#save')]);
  ok('and save as ' + file.suggestedFilename(), fs.readFileSync(await file.path(), 'utf8').endsWith('an oz lotto note'));
  const early = await p.evaluate(() => {
    localStorage.clear(); notesNow.clear();
    localStorage.setItem('MV notes POWERBALL', 'old'); localStorage.setItem('MV notes POWERBALL 1144 to 1446', 'later');
    $('game').value = 0; chooseGame(); return $('notes').value;
  });
  ok('notes made on the study\'s first pages are offered', early === 'later');

  for (const which of ['0', '1']) {
    await p.selectOption('#game', which);
    const name = await p.evaluate(() => game.name);
    // every circle of every board where its own layout and pairing put it; every pairing against all 5,040
    const places = await p.evaluate(() => {
      let wrong = 0, seen = 0, worse = 0, moved = 0, repeats = 0;
      const ways = [];
      const all = (done, rest) => rest.length ? rest.forEach((v, i) => all([...done, v], rest.filter((_, k) => k !== i))) : ways.push(done);
      all([], [0, 1, 2, 3, 4, 5, 6]);
      const key = v => v.map(q => q.map(z => z.toFixed(6)).join()).sort().join(' ');
      for (const still of [true, false]) for (const way of ['distance', 'squares', 'drawn', 'greatest']) {
        $('still').checked = still; $('pairing').value = way; $('pairing').onchange();
        for (let k = 0; k < 6; k++) for (const b of boards) {
          at = k; sub = 5;
          const own = n => [(n - 1) % b.cols + .5, Math.floor((n - 1) / b.cols) + .5];
          const A = draws[k].slice(1).map(own), B = draws[k + 1].slice(1).map(own), m = match(A, B);
          const far = (i, j) => Math.hypot(A[i][0] - B[j][0], A[i][1] - B[j][1]);
          const same = w => w.filter((j, i) => far(i, j) === 0).length;
          const twice = draws[k].slice(1).filter(n => draws[k + 1].slice(1).includes(n)).length;
          const want = A.map((q, i) => [q[0] + (B[m[i]][0] - q[0]) * 5 / 11, q[1] + (B[m[i]][1] - q[1]) * 5 / 11]);
          seen++; if (key(circlesOf(b)) !== key(want) || new Set(m).size !== 7) wrong++;
          repeats += twice; if (still && same(m) !== twice) moved++;
          if (COST[way]) {
            const sum = w => w.reduce((s, j, i) => s + COST[way](far(i, j)), 0);
            let best = 1e9; for (const w of ways) if (!still || same(w) === twice) best = Math.min(best, sum(w));
            if (Math.abs(sum(m) - best) > 1e-6) worse++;
          }
        }
      }
      $('still').checked = true; $('pairing').value = 'distance'; $('pairing').onchange(); go(0);
      return { wrong, seen, worse, moved, repeats };
    });
    ok(`${name}: ${places.seen} boards between draws: circles out of place ${places.wrong}, pairings not the best ${places.worse}, repeats that moved ${places.moved}`,
       !places.wrong && !places.worse && !places.moved && places.repeats > 0);
    // nothing moves while it plays: every layout, four widths
    const steady = { places: 0, steps: 0 };
    const choices = await p.evaluate(() => [...$('layout').options].map(o => o.value));
    for (const width of [900, 1280, 1920]) {
      await p.setViewportSize({ width, height: 950 });
      for (const layout of choices) {
        await p.selectOption('#layout', layout);
        const r = await p.evaluate(() => {
          go(97); const seen = new Set(); let n = 0;
          for (let i = 0; i < 28; i++) { playing = true; step(); draw(); n++;
            seen.add(boards.map(b => { const q = b.canvas.getBoundingClientRect(); return [q.left, q.top, q.width, q.height]; }).join()); }
          stop(); return [seen.size, n];
        });
        steady.places += r[0] - 1; steady.steps += r[1];
      }
    }
    ok(`${name}: the movie stays in one place: ${steady.steps} steps, ${steady.places} other places; layouts ${choices.length}`, steady.places === 0);
    for (const layout of ['eight', 'five', await p.evaluate(() => game.layout)]) {
      await p.selectOption('#layout', layout);
      const r = await p.evaluate(async () => {
        const rects = boards.map(b => b.canvas.getBoundingClientRect());
        $('speed').value = 20; go(0); $('play').click(); const t = performance.now();
        while (performance.now() - t < 3000) await new Promise(requestAnimationFrame);
        const n = at * 14 + (sub ? 3 + sub : held); stop(); draw();
        return { n, low: Math.max(...rects.map(q => q.bottom)), right: Math.max(...rects.map(q => q.right)) };
      });
      ok(`${name}, ${layout}: on a 1920 by 950 window; ${r.n} steps in 3 s at 20 a second`, r.low <= 950 && r.right <= 1920 && r.n > 45 && r.n < 64);
    }
    await p.selectOption('#layout', 'eight');
  }
  await p.selectOption('#show', 'invented'); await p.fill('#seed', '2.7'); await p.dispatchEvent('#seed', 'change');
  ok('invented: ' + await text('#banner') + ', movie ' + await p.inputValue('#seed'), /^INVENTED/.test(await text('#banner')) && await p.inputValue('#seed') === '2');
  const fair = await p.evaluate(() => { const c = new Array(game.numbers + 1).fill(0); let n = 0;
    for (let s = 1; s <= 300; s++) for (const d of invented(s, 40)) { n++; for (const v of d.slice(1)) c[v]++; }
    const e = n * 7 / game.numbers; return c.slice(1).reduce((a, v) => a + (v - e) ** 2 / e, 0) / (game.numbers - 7); });
  ok('invented draws use every number about equally (figure near 1): ' + fair.toFixed(2), fair > .4 && fair < 1.8);
  await p.selectOption('#show', 'real'); await p.selectOption('#game', '0');
  const range = await p.evaluate(() => { $('from').value = draws[20][0]; $('to').value = 99999; $('to').onchange(); go(first);
    const a = [$('from').value, $('to').value, $('place').textContent, draws[20][0], draws[draws.length - 1][0]];
    $('to').value = draws[22][0]; $('to').onchange(); go(first); playing = true; for (let i = 0; i < 200; i++) step(); a.push(playing, draws[at][0]); $('full').click(); return a; });
  ok('a range starts and stops where it is set: ' + range.join(', '), +range[0] === range[3] && +range[1] === range[4]
     && range[2] === 'Draw ' + range[3] && !range[5] && range[6] === range[3] + 2);
  const looks = await p.evaluate(() => { const at0 = [], mid = []; for (const w of ['distance', 'squares', 'drawn', 'greatest']) {
      $('pairing').value = w; $('pairing').onchange(); go(5); at0.push(boards[4].canvas.toDataURL()); sub = 5; draw(); mid.push(boards[4].canvas.toDataURL()); }
    $('pairing').value = 'distance'; $('pairing').onchange(); return [new Set(at0).size, new Set(mid).size]; });
  ok('a draw\'s own picture is the same whatever the pairing; only the movement differs', looks[0] === 1 && looks[1] > 1);
  const study = process.argv[3];                            // the same picture as the study's page draws, to the pixel
  if (study !== '-') {
    const q = await browser.newPage({ viewport: { width: 1920, height: 950 } }); await q.goto('file://' + study);
    await q.selectOption('#show', 'real'); await q.selectOption('#lay', 'two');
    const was = await q.evaluate(() => { const out = []; for (const [a, s] of [[3, 0], [3, 5], [40, 7]]) { at = a; sub = s; draw(); out.push(boards.map(b => b.cv.toDataURL()).join()); } return out; });
    const now = await p.evaluate(() => { const out = []; for (const [a, s] of [[3, 0], [3, 5], [40, 7]]) { at = a; sub = s; draw(); out.push(boards.map(b => b.canvas.toDataURL()).join()); } return out; });
    ok('every board is the study\'s page\'s, to the pixel, at three moments', was.every((v, i) => v === now[i]));
  }
  await p.evaluate(() => { at = 3; sub = 5; draw(); }); await p.screenshot({ path: picture });
  ok('no fault, and nothing asked of the network', !faults.length && !net.length); if (faults.length) console.log(faults);
  console.log(bad ? bad + ' FAILED' : 'ALL PASS'); await browser.close(); process.exitCode = bad ? 1 : 0;
})();
