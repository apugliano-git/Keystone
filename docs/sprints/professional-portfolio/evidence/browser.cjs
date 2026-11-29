// Run from the repository root with Playwright available on NODE_PATH.
const {chromium} = require('playwright');
const assert = require('node:assert/strict');
const {resolve} = require('node:path');
const {existsSync, readFileSync} = require('node:fs');
const {fileURLToPath, pathToFileURL} = require('node:url');

const directory = pathToFileURL(resolve('showcase/dist') + '/');
const publicPages = ['index.html', 'trace.html', 'redelivery.html'];
const pageNames = [...publicPages, 'live.html'];
const widths = [320, 390, 768, 1024, 1440];
const publicOrigin = 'https://keystone-porftfolio.pages.dev';

function pathFor(language, name) {
  return language === 'es' ? 'es/' + name : name;
}

function canonicalFor(language, name) {
  const prefix = language === 'es' ? '/es/' : '/';
  return publicOrigin + prefix + (name === 'index.html' ? '' : name.replace('.html', ''));
}

async function checkStatic(page) {
  for (const width of widths) {
    await page.setViewportSize({width, height: 850});
    for (const language of ['en', 'es']) {
      for (const name of pageNames) {
        const path = pathFor(language, name);
        await page.goto(new URL(path, directory).href);
        assert.equal(await page.locator('html').getAttribute('lang'), language, path);
        assert.equal(await page.getByRole('heading', {level: 1}).count(), 1, path);
        assert.equal(await page.locator('link[rel="canonical"]').getAttribute('href'), canonicalFor(language, name));
        assert.equal(await page.locator('meta[property="og:url"]').getAttribute('content'), canonicalFor(language, name));
        for (const alternate of ['en', 'es', 'x-default']) {
          assert.equal(await page.locator(`head link[hreflang="${alternate}"]`).getAttribute('href'), canonicalFor(alternate, name));
        }
        const preview = new URL(await page.locator('meta[property="og:image"]').getAttribute('content'));
        assert.equal(preview.origin, publicOrigin);
        assert.ok(existsSync(fileURLToPath(new URL(preview.pathname.slice(1), directory))), path + ' social preview');
        assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), path + ' @ ' + width);
        const switchLink = page.locator('.language-link');
        const target = language === 'en' ? 'es' : 'en';
        assert.equal(await switchLink.getAttribute('hreflang'), target, path);
        assert.equal(await switchLink.getAttribute('lang'), target, path);
        assert.equal(await switchLink.evaluate(link => link.href), new URL(pathFor(target, name), directory).href);
        const box = await switchLink.boundingBox();
        assert.ok(box.width >= 44 && box.height >= 44, path + ' language target');
        if (name === 'live.html') assert.ok(await page.locator('[data-action=reserve]').isDisabled());
        if (name === 'trace.html') await page.waitForFunction(() => document.querySelector('video').readyState >= 1);
      }
    }
  }
  await page.goto(new URL('home.html', directory).href);
  await page.waitForURL(new URL('index.html', directory).href);
  await page.getByRole('link', {name: 'Explore projects', exact: true}).click();
  assert.ok(page.url().endsWith('#projects'));
  await page.getByRole('link', {name: 'Español', exact: true}).click();
  await page.waitForURL(new URL('es/index.html#projects', directory).href);
  await page.getByRole('link', {name: 'Abrir el caso de reservas'}).click();
  await page.waitForURL(new URL('es/trace.html', directory).href);
  await checkTrace(page, 'es');
  await page.getByRole('link', {name: 'English', exact: true}).click();
  await page.waitForURL(new URL('trace.html#main', directory).href);
  await checkTrace(page, 'en');
  await page.getByRole('link', {name: 'Duplicate event case'}).click();
  await page.waitForURL(new URL('redelivery.html', directory).href);
  await page.locator('summary').nth(2).click();
  assert.match(await page.locator('details[open]').innerText(), /31/);
  await page.getByRole('link', {name: 'Español', exact: true}).click();
  await page.waitForURL(new URL('es/redelivery.html', directory).href);
  assert.equal(await page.getByRole('heading', {name: 'Un evento, contado una sola vez'}).count(), 1);
  await page.getByRole('link', {name: 'Volver a los casos'}).click();
  await page.waitForURL(new URL('es/index.html#cases', directory).href);
}

async function checkTrace(page, language) {
  await page.goto(new URL(pathFor(language, 'trace.html'), directory).href);
  await page.reload();
  await page.keyboard.press('Tab');
  assert.equal(await page.locator(':focus').innerText(), language === 'es' ? 'Saltar al contenido' : 'Skip to content');
  await page.keyboard.press('Enter');
  for (let i = 0; i < 4; i++) {
    await page.keyboard.press('Tab');
    assert.equal(await page.locator(':focus').getAttribute('data-step'), String(i));
    if (i) await page.keyboard.press('Enter');
    assert.ok(await page.locator('details[open] summary[data-step="' + i + '"]').count());
    assert.equal(await page.locator('details[open]').count(), 1);
  }
  const {accepted_events: events} = JSON.parse(readFileSync(resolve(__dirname, '../../portfolio-qa/evidence/candidate-gold.json'), 'utf8'));
  const search = page.getByRole('searchbox');
  await search.fill('NO-MATCH');
  assert.equal(await page.getByRole('status').innerText(), language === 'es' ? 'No hay eventos que coincidan.' : 'No recorded events match.');
  await search.fill('offset 4');
  assert.equal(await page.locator('#events li:visible').count(), 1);
  for (const event of events) {
    await search.fill(event.eventId);
    assert.equal(await page.getByRole('status').innerText(), language === 'es' ? '1 de 3 eventos registrados' : '1 of 3 recorded events');
    const match = await page.locator('#events li:visible').innerText();
    assert.match(match, new RegExp('Offset ' + event.offset));
    assert.ok(match.includes(event.eventType));
  }
  await search.fill('');
  assert.equal(await page.locator('#events li:visible').count(), 3);
}

async function checkWithoutJavaScript(browser) {
  const page = await browser.newPage({javaScriptEnabled: false, viewport: {width: 320, height: 850}});
  await page.goto(new URL('index.html', directory).href);
  await page.getByRole('link', {name: 'Español', exact: true}).click();
  await page.waitForURL(new URL('es/index.html', directory).href);
  await page.getByRole('link', {name: 'Abrir el caso de reservas'}).click();
  await page.locator('summary[data-step="2"]').click();
  assert.match(await page.locator('details[open]').innerText(), /403/);
  assert.equal(await page.locator('#events li:visible').count(), 3);
  await page.close();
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
    await checkWithoutJavaScript(browser);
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
