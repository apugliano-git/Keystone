// Run from the repository root with Playwright available on NODE_PATH.
const {chromium} = require('playwright');
const assert = require('node:assert/strict');
const {resolve} = require('node:path');
const {pathToFileURL} = require('node:url');

async function checkStatic(page) {
  const directory = pathToFileURL(resolve('showcase/dist') + '/');
  for (const width of [320, 390, 1200]) {
    await page.setViewportSize({width, height: 630});
    for (const name of ['home.html', 'trace.html', 'live.html']) {
      await page.goto(new URL(name, directory).href);
      if (name === 'home.html') await page.waitForURL('**/index.html');
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), name);
      if (name === 'live.html') assert.ok(await page.locator('[data-action=reserve]').isDisabled());
      if (name !== 'trace.html') continue;
      await page.keyboard.press('Tab');
      assert.equal(await page.locator(':focus').innerText(), 'Skip to content');
      await page.keyboard.press('Enter');
      for (let i = 0; i < 4; i++) {
        await page.keyboard.press('Tab');
        assert.equal(await page.locator(':focus').getAttribute('data-step'), String(i));
        await page.keyboard.press('Enter');
        assert.equal(await page.locator(':focus').getAttribute('aria-pressed'), 'true');
      }
      await page.waitForFunction(() => document.querySelector('video').readyState >= 1);
    }
  }
}

async function checkLive(page, port) {
  await page.goto('http://127.0.0.1:' + port + '/live.html');
  async function operate(action, actor) {
    await page.selectOption('#actor', actor);
    const response = page.waitForResponse(reply => reply.url().endsWith('/lab/operation'));
    await page.click('[data-action=' + action + ']');
    return (await response).json();
  }

  await operate('reset', 'B');
  assert.match((await operate('release', 'B')).message, /No hold/);
  for (const [action, actor, status] of [
    ['reserve', 'B', 200], ['reserve', 'B', 409], ['release', 'A', 403], ['release', 'B', 200],
  ]) assert.equal((await operate(action, actor)).status, status);

  await page.route('**/lab/operation', async route => {
    await route.fetch();
    await route.abort();
  }, {times: 1});
  await page.click('[data-action=reserve]');
  await page.waitForFunction(() => document.querySelector('#lab-status').textContent.includes('unknown'));
  assert.ok(await page.locator('[data-action=reserve]').isDisabled());
  await page.reload();
  await page.waitForFunction(() => document.querySelector('#metrics-status').textContent.includes('unknown'));
  assert.ok(await page.locator('[data-action=reserve]').isDisabled());
  assert.ok((await operate('reset', 'A')).ready);
}

async function main() {
  const browser = await chromium.launch({executablePath: process.env.CHROMIUM_PATH});
  try {
    const page = await browser.newPage();
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    await checkStatic(page);
    if (process.argv[2]) await checkLive(page, Number(process.argv[2]));
    assert.deepEqual(errors, []);
    console.log('Browser checks passed');
  } finally {
    await browser.close();
  }
}
main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
