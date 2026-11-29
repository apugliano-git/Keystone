const actor = document.getElementById('actor');
const buttons = [...document.querySelectorAll('[data-action]')];
const status = document.getElementById('lab-status');
const history = document.getElementById('lab-history');
const resource = document.getElementById('resource-id');
const metricsStatus = document.getElementById('metrics-status');
const metricsResult = document.getElementById('metrics-result');
const metricsSummary = document.getElementById('metrics-summary');
const metricsDetails = document.getElementById('metrics-details');
const refresh = document.getElementById('refresh-metrics');
let uncertain = false;
let connected = false;
let busy = false;
let revision = 0;
let metricsBusy = false;
let metricsTimer;

function clearMetrics() {
  metricsSummary.textContent = '';
  metricsResult.textContent = '';
  metricsDetails.hidden = true;
  metricsDetails.open = false;
}

function controls() {
  actor.disabled = busy || !connected;
  for (const button of buttons) {
    button.disabled = busy || !connected || (uncertain && button.dataset.action !== 'reset');
  }
}

for (const button of buttons) {
  button.addEventListener('click', async () => {
    if (busy || !connected || (uncertain && button.dataset.action !== 'reset')) return;
    const action = button.dataset.action;
    const user = actor.value;
    busy = true;
    revision++;
    clearTimeout(metricsTimer);
    controls();
    status.textContent = 'Waiting for the local services…';
    metricsStatus.textContent = 'Pending · an operation is in progress.';
    clearMetrics();
    try {
      const response = await fetch('/lab/operation', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({action, actor: user}),
      });
      if (!response.ok) throw new Error();
      const result = await response.json();
      if (!result || typeof result !== 'object' || (!result.message && !result.status)) throw new Error();
      if (action === 'reset' && result.ready) {
        sessionStorage.removeItem("unknownResource");
        uncertain = false;
        resource.textContent = result.resource_id;
      } else if (result.uncertain) uncertain = true;
      const outcome = result.status
        ? `${result.service} · HTTP ${result.status}${result.code ? ' · ' + result.code : ''}`
        : result.service || '';
      const message = [outcome, result.message].filter(Boolean).join(' — ');
      const item = document.createElement('li');
      item.textContent = `${action === 'reset' ? 'Reset' : 'User ' + user + ' · ' + action} — ${message}`;
      history.prepend(item);
      status.textContent = message;
    } catch {
      uncertain = true;
      sessionStorage.setItem('unknownResource', resource.textContent);
      status.textContent = 'Outcome unknown. No retry was sent. Prepare a fresh resource before continuing.';
      const item = document.createElement('li');
      item.textContent = `${action === 'reset' ? 'Reset' : 'User ' + user + ' · ' + action} — ${status.textContent}`;
      history.prepend(item);
    } finally {
      busy = false;
      controls();
      readMetrics();
    }
  });
}

async function readMetrics() {
  if (busy || metricsBusy) return;
  clearTimeout(metricsTimer);
  metricsBusy = true;
  refresh.disabled = true;
  const observedRevision = revision;
  try {
    const stateResponse = await fetch('/lab/state', {headers: {'X-Keystone-Read': '1'}});
    if (!stateResponse.ok) throw new Error();
    const state = await stateResponse.json();
    if (state.live !== true || typeof state.resource_id !== 'string') throw new Error();
    if (observedRevision !== revision) return;
    if (!connected) status.textContent = 'Local lab connected. Choose an action; requests are sent only when selected.';
    connected = true;
    uncertain = state.uncertain || sessionStorage.getItem('unknownResource') === state.resource_id;
    resource.textContent = state.resource_id;
    controls();
    if (uncertain) {
      metricsStatus.textContent = 'unknown · An operation had an unknown outcome. Prepare a fresh resource.';
      clearMetrics();
      return;
    }
    const response = await fetch('/lab/metrics', {headers: {'X-Keystone-Read': '1'}});
    if (!response.ok) throw new Error();
    const result = await response.json();
    if (observedRevision !== revision) return;
    if (!['empty', 'pending', 'finalized', 'stale', 'unavailable', 'timeout', 'error', 'unknown'].includes(result.state)) throw new Error();
    metricsStatus.textContent = result.state + ' · ' + result.message;
    const counts = [];
    if (Number.isInteger(result.bronze_records)) counts.push(`Bronze records: ${result.bronze_records}`);
    if (Number.isInteger(result.accepted_events)) counts.push(`Silver events: ${result.accepted_events}`);
    if (Number.isInteger(result.totals?.attempt_count)) counts.push(`Attempts in committed windows: ${result.totals.attempt_count}`);
    metricsSummary.textContent = counts.join(' · ');
    metricsDetails.hidden = !result.totals;
    if (!result.totals) metricsDetails.open = false;
    metricsResult.textContent = result.totals ? JSON.stringify({
      resource_id: state.resource_id, bronze_records: result.bronze_records,
      accepted_events: result.accepted_events, totals: result.totals, windows: result.rows,
      table_version: result.table_version, table_commit_time: result.table_commit_time,
      observed_at: result.observed_at,
    }, null, 2) : '';
    if (!['unavailable', 'timeout', 'error', 'unknown'].includes(result.state)) metricsTimer = setTimeout(readMetrics, 15000);
  } catch {
    if (observedRevision !== revision) return;
    clearMetrics();
    metricsStatus.textContent = 'Pipeline unavailable. No current result is asserted. Refresh after recovery.';
    if (!connected) status.textContent = 'Open this page through the local lab server. The static preview cannot send service requests.';
  } finally {
    metricsBusy = false;
    refresh.disabled = false;
    if (observedRevision !== revision && !busy) readMetrics();
  }
}
const local = location.protocol === 'http:' && location.hostname === '127.0.0.1';
refresh.disabled = !local;
refresh.addEventListener('click', () => local && readMetrics());
controls();
if (local) readMetrics();
