// Run from the repository root with Playwright available on NODE_PATH.
const {chromium} = require('playwright');
const assert = require('node:assert/strict');
const {resolve} = require('node:path');
const {readFileSync} = require('node:fs');
const {pathToFileURL} = require('node:url');

async function checkStatic(page) {
  const directory = pathToFileURL(resolve('showcase/dist') + '/');
  const {accepted_events: events} = JSON.parse(readFileSync(resolve(__dirname, 'candidate-gold.json'), 'utf8'));
  for (const width of [320, 390, 1200]) {
    await page.setViewportSize({width, height: 630});
    await page.goto(new URL('home.html', directory).href);
    await page.waitForURL('**/index.html');
    assert.equal(await page.getByRole('heading', {name: 'Explore a case'}).count(), 1);
    await page.getByRole('link', {name: 'Explore the reservation trace'}).click();
    await page.waitForURL('**/trace.html');
    await page.keyboard.press('Tab');
    assert.equal(await page.locator(':focus').innerText(), 'Skip to content');
    await page.keyboard.press('Enter');
    await page.keyboard.press('Tab');
    assert.equal(await page.locator(':focus').getAttribute('data-step'), '0');
    for (let i = 1; i < 4; i++) {
      await page.keyboard.press('Tab');
      assert.equal(await page.locator(':focus').getAttribute('data-step'), String(i));
      await page.keyboard.press('Enter');
      assert.ok(await page.locator('details[open] summary[data-step="' + i + '"]').count());
      assert.equal(await page.locator('details[open]').count(), 1);
    }
    const search = page.getByRole('searchbox');
    await search.fill('INSUFFICIENCY-NO-MATCH');
    assert.equal(await page.getByRole('status').innerText(), 'No recorded events match.');
    await search.fill('REJECTED');
    assert.equal(await page.getByRole('status').innerText(), '1 of 3 recorded events');
    await search.fill('offset 3');
    assert.equal(await page.getByRole('status').innerText(), '1 of 3 recorded events');
    for (const event of events) {
      await search.fill(event.eventId);
      assert.equal(await page.getByRole('status').innerText(), '1 of 3 recorded events');
      assert.match(await page.locator('#events li:visible').innerText(), new RegExp('Offset ' + event.offset));
      assert.ok((await page.locator('#events li:visible').innerText()).includes(event.eventType));
    }
    assert.equal(await page.getByRole('status').innerText(), '1 of 3 recorded events');
    await search.fill('');
    assert.equal(await page.getByRole('status').innerText(), '3 of 3 recorded events');
    await page.getByRole('link', {name: 'Back to cases'}).click();
    await page.getByRole('link', {name: 'Explore the duplicate event case'}).click();
    await page.waitForURL('**/redelivery.html');
    assert.equal(await page.getByRole('heading', {name: 'One event, counted once'}).count(), 1);
    for (const name of ['index.html', 'trace.html', 'redelivery.html', 'live.html']) {
      await page.goto(new URL(name, directory).href);
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), name);
      if (name === 'live.html') assert.ok(await page.locator('[data-action=reserve]').isDisabled());
      if (name === 'trace.html') await page.waitForFunction(() => document.querySelector('video').readyState >= 1);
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
