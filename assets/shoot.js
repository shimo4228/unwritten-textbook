// README の画像を撮り直す。 node assets/shoot.js [欧文の書体の woff2（400）] [出力の場所]
// lesson-*.png は体験ページ（demo/index.html）の三つの場面、cover と social-preview は cover.html から。
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
const [,, woff = '', out = __dirname] = process.argv;
const root = path.dirname(__dirname);
// 講義の画面と同じ欧文の書体（STIX Two Text）で撮る。渡さなければ、その端末の書体で撮る
const face = woff ? `@font-face{font-family:Shot;src:url(data:font/woff2;base64,${fs.readFileSync(woff).toString('base64')})}` : '';
const W = 390, H = 880;
(async () => {
  const b = await chromium.launch();
  for (const lang of ['en', 'ja']) {
    const tail = lang === 'ja' ? '.ja.png' : '.png';
    const p = await b.newPage({viewport: {width: W, height: H}, deviceScaleFactor: 2, colorScheme: 'light', reducedMotion: 'reduce'});
    await p.goto('file://' + path.join(root, 'demo/index.html') + '#' + lang);
    await p.addStyleTag({content: `${face}:root{--font-text:Shot,Georgia,"Noto Serif CJK JP",serif}body{font-size:17px}:root:lang(ja){--leading:1.75}
      section{gap:.9em;padding-block:1.6em 2em}header{display:none}main{padding-bottom:60rem}body::after{content:"";position:fixed;inset:0;border:1px solid var(--line-strong);pointer-events:none}#dock .btn{min-height:3rem}`});
    const shot = async (name, sel) => {
      await p.evaluate(s => { const e = document.querySelector(s); scrollTo(0, e.getBoundingClientRect().top + scrollY - 16); }, sel);
      await p.evaluate(() => document.fonts.ready);
      await p.waitForTimeout(300);
      await p.screenshot({path: path.join(out, name + tail)});
    };
    await shot('lesson-1', 'section:nth-of-type(1) > :first-child');
    const go = async n => { await p.click('#next'); await p.click(`section:last-of-type .choice[data-n="${n}"]`); };
    await go(2);
    await go(2);
    await shot('lesson-2', 'section:last-of-type > .rule');
    await p.click('#next');
    await shot('lesson-3', 'section:last-of-type > :first-child');
    await p.close();
    for (const [name, z, w, h] of [['cover', '', 1600, 800], ['social-preview', '&z=1', 1280, 640]]) {
      const c = await b.newPage({viewport: {width: w, height: h}});
      await c.goto('file://' + path.join(__dirname, 'cover.html') + '?l=' + lang + z);
      if (face) await c.addStyleTag({content: face + '.en,.en *,.name{--latin:Shot}'});
      await c.evaluate(() => document.fonts.ready);
      await c.waitForTimeout(200);
      await c.screenshot({path: path.join(out, name + tail)});
      await c.close();
    }
  }
  await b.close();
})();
