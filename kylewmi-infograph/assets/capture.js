// Run from the skill directory with Node.js and Playwright.
const { readFile, mkdir, writeFile } = require('node:fs/promises');
const { dirname } = require('node:path');
const { chromium } = require('playwright');

async function capture() {
  const [input, output, width = '1080', height = '720'] = process.argv.slice(2);
  if (!input || !output?.endsWith('.png') || width !== '1080' || height !== '720') {
    throw new Error('用法：node assets/capture.js input.html output.png 1080 720');
  }
  const html = await readFile(input, 'utf8');
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({
      viewport: { width: 1080, height: 720 },
      deviceScaleFactor: 1,
      offline: true,
      javaScriptEnabled: false
    });
    await page.setContent(html);
    await page.evaluate(async () => {
      await document.fonts.ready;
      const canvas = document.querySelector('.infograph');
      const cards = [...document.querySelectorAll('.grid > .module')];
      if (!canvas || !cards.length) throw new Error('请用技能模板生成信息模块。');

      // Expand an unpaired card before a full-width row or at the end.
      let pending = null;
      for (const card of cards) {
        if (card.matches('.span-2, .mod-highlight, .mod-dark')) {
          pending?.classList.add('span-2');
          pending = null;
        } else {
          pending = pending ? null : card;
        }
      }
      pending?.classList.add('span-2');

      const footer = canvas.querySelector('.footer');
      const bottom = canvas.getBoundingClientRect().bottom - parseFloat(getComputedStyle(canvas).paddingBottom);
      if (!footer || footer.getBoundingClientRect().bottom > bottom + 0.5 ||
          canvas.scrollWidth > 1080 || canvas.scrollHeight > 720) {
        throw new Error('内容溢出，请精简文字或合并模块。');
      }
    });
    const png = await page.screenshot({ type: 'png' });
    await mkdir(dirname(output), { recursive: true });
    await writeFile(output, png, { flag: 'wx' });
    console.log(output);
  } finally {
    await browser.close();
  }
}

capture().catch(error => {
  console.error(error.message);
  process.exitCode = 1;
});
