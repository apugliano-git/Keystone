const assert = require('node:assert/strict');
const {readFileSync} = require('node:fs');
const {join} = require('node:path');
const {test} = require('node:test');
const vm = require('node:vm');
const source = readFileSync(join(__dirname, '../dist/live.js'), 'utf8');

function page(fetch, {protocol = 'http:', lang = 'en'} = {}) {
  const element = (action) => ({
    dataset: {action}, disabled: true, textContent: '', value: 'A', listeners: {}, items: [],
    addEventListener(name, callback) { this.listeners[name] = callback; },
    setAttribute() {}, prepend(item) { this.items.unshift(item); },
  });
  const ids = Object.fromEntries(['actor', 'lab-status', 'lab-history', 'metrics-status', 'metrics-result', 'metrics-summary', 'metrics-details', 'refresh-metrics', 'resource-id'].map(id => [id, element()]));
  const buttons = ['reserve', 'release', 'reset'].map(element);
  const storage = new Map();
  const context = {sessionStorage: {getItem: key => storage.get(key), setItem: (key, value) => storage.set(key, value), removeItem: key => storage.delete(key)}, document: {documentElement: {lang}, getElementById: id => ids[id], querySelectorAll: () => buttons, createElement: () => element()},
    location: {protocol, hostname: '127.0.0.1'}, fetch, setTimeout: () => 1, clearTimeout() {}};
  vm.runInNewContext(source, context);
  return {ids, buttons};
}
const response = data => ({ok: true, json: async () => data});
const settle = async () => { for (let i = 0; i < 10; i++) await new Promise(setImmediate); };
const ready = {live: true, resource_id: 'synthetic-resource', uncertain: false};

test('static preview never enables operations', async () => {
  const ui = page(async () => ({ok: false}));
  await settle();
  assert.ok(ui.buttons.every(button => button.disabled));
  assert.match(ui.ids['lab-status'].textContent, /local lab server/i);
});

test('double activation sends one request and fresh resource clears unknown outcome', async () => {
  let operations = 0;
  let finish;
  const ui = page(async (path, options) => {
    if (path === '/lab/state') return response({...ready, uncertain: operations === 1});
    if (path === '/lab/metrics') return response({state: 'unavailable', message: 'No Nexa'});
    operations++;
    if (JSON.parse(options.body).action === 'reset') return response({ready: true, resource_id: 'fresh', message: 'Ready'});
    return new Promise(resolve => { finish = resolve; });
  });
  await settle();
  assert.equal(ui.buttons[0].disabled, false);
  const first = ui.buttons[0].listeners.click();
  const second = ui.buttons[0].listeners.click();
  assert.equal(operations, 1);
  finish(response({uncertain: true, message: 'Outcome unknown'}));
  await Promise.all([first, second]);
  assert.equal(ui.buttons[0].disabled, true);
  assert.equal(ui.buttons[2].disabled, false);
  await ui.buttons[2].listeners.click();
  assert.equal(ui.buttons[0].disabled, false);
  assert.equal(ui.ids['resource-id'].textContent, 'fresh');
});

test('metrics failure clears a previous finalized result', async () => {
  let fail = false;
  const ui = page(async path => {
    if (path === '/lab/state') return response(ready);
    if (fail) throw new Error('offline');
    return response({state: 'finalized', message: 'Committed', bronze_records: 4, accepted_events: 3, totals: {created_count: 1, attempt_count: 2}, table_commit_time: '2026-11-27'});
  });
  await settle();
  assert.match(ui.ids['metrics-result'].textContent, /created_count/);
  assert.match(ui.ids['metrics-result'].textContent, /table_commit_time/);
  assert.equal(ui.ids['metrics-summary'].textContent, 'Bronze records: 4 · Silver events: 3 · Attempts in committed windows: 2');
  assert.equal(ui.ids['metrics-details'].hidden, false);
  fail = true;
  await ui.ids['refresh-metrics'].listeners.click();
  assert.equal(ui.ids['metrics-result'].textContent, '');
  assert.match(ui.ids['metrics-status'].textContent, /unavailable/i);
  assert.equal(ui.ids['metrics-summary'].textContent, '');
  assert.equal(ui.ids['metrics-details'].hidden, true);
});

test('lost operation response cannot display a finalized result', async () => {
  const ui = page(async path => {
    if (path === '/lab/state') return response(ready);
    if (path === '/lab/operation') throw new Error('response lost');
    return response({state: 'finalized', message: 'Committed', totals: {created_count: 1}});
  });
  await settle();
  await ui.buttons[0].listeners.click();
  await settle();
  assert.match(ui.ids['metrics-status'].textContent, /unknown/i);
  assert.equal(ui.ids['metrics-result'].textContent, '');
});

test('Spanish lab translates known responses and keeps service codes', async () => {
  const ui = page(async path => {
    if (path === '/lab/state') return response(ready);
    if (path === '/lab/metrics') return response({state: 'pending', message: 'Waiting for committed Nexa results.', bronze_records: 1});
    return response({service: 'Ratchet', status: 409, code: 'INSUFFICIENT_AVAILABILITY', message: 'Ratchet protected capacity. The requested unit was unavailable.'});
  }, {lang: 'es'});
  await settle();
  assert.match(ui.ids['metrics-status'].textContent, /Pendiente · Esperando/);
  assert.equal(ui.ids['metrics-summary'].textContent, 'Registros en Bronze: 1');
  await ui.buttons[0].listeners.click();
  assert.equal(ui.ids['lab-history'].items[0].textContent, 'Usuario A · reservar — Ratchet · HTTP 409 · INSUFFICIENT_AVAILABILITY — Ratchet rechazó la solicitud porque no había unidades disponibles.');
});
