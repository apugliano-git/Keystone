const actor = document.getElementById('actor');
const buttons = [...document.querySelectorAll('[data-action]')];
const status = document.getElementById('lab-status');
const history = document.getElementById('lab-history');
let uncertain = false;

function controls(busy) {
  actor.disabled = busy;
  for (const button of buttons) {
    button.disabled = busy || (uncertain && button.dataset.action !== 'reset');
  }
}

if (location.protocol === 'http:' && location.hostname === '127.0.0.1') {
  status.textContent = 'Choose an action. Results appear here.';
  controls(false);
  for (const button of buttons) {
    button.addEventListener('click', async () => {
      const action = button.dataset.action;
      const user = actor.value;
      controls(true);
      status.textContent = 'Waiting for the local services…';
      try {
        const response = await fetch('/lab/operation', {
          method: 'POST',
          headers: {'Content-Type': 'application/json'},
          body: JSON.stringify({action, actor: user}),
        });
        if (!response.ok) throw new Error();
        const result = await response.json();
        if (action === 'reset' && result.ready) uncertain = false;
        else if (result.uncertain) uncertain = true;
        const outcome = result.status
          ? `${result.service} · HTTP ${result.status}${result.code ? ' · ' + result.code : ''}`
          : '';
        const message = [outcome, result.message].filter(Boolean).join(' — ');
        const item = document.createElement('li');
        item.textContent = `${action === 'reset' ? 'Reset' : 'User ' + user + ' · ' + action} — ${message}`;
        history.prepend(item);
        status.textContent = message;
      } catch {
        uncertain = true;
        status.textContent = 'No usable response. No retry was sent. Use a fresh resource before continuing.';
      } finally {
        controls(false);
      }
    });
  }
}

const metricsStatus = document.getElementById('metrics-status');
const metricsResult = document.getElementById('metrics-result');
const refresh = document.getElementById('refresh-metrics');
let metricsTimer;
async function readMetrics() {
  clearTimeout(metricsTimer);
  refresh.disabled = true;
  try {
    const response = await fetch('/lab/metrics', {headers: {'X-Keystone-Read': '1'}});
    if (!response.ok) throw new Error();
    const result = await response.json();
    metricsStatus.textContent = result.state + ' · ' + result.message;
    metricsResult.textContent = result.totals ? JSON.stringify({
      bronze_records: result.bronze_records, accepted_events: result.accepted_events,
      totals: result.totals, windows: result.rows,
      table_version: result.table_version, observed_at: result.observed_at,
    }, null, 2) : '';
    if (!['unavailable', 'timeout', 'error', 'unknown'].includes(result.state)) metricsTimer = setTimeout(readMetrics, 15000);
  } catch {
    metricsStatus.textContent = 'Pipeline unavailable. Open this page through the live lab server.';
  } finally {
    refresh.disabled = false;
  }
}
refresh.addEventListener('click', readMetrics);
if (location.protocol === 'http:' && location.hostname === '127.0.0.1') readMetrics();
