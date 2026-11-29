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
const spanish = document.documentElement.lang === 'es';
const copy = spanish ? {
  waiting: 'Esperando a los servicios locales…',
  operationPending: 'Pendiente · Hay una operación en curso.',
  unknownOutcome: 'Se desconoce el resultado. El laboratorio no reintentó la solicitud. Prepará un recurso nuevo para continuar.',
  connected: 'Laboratorio local conectado. Elegí una acción para enviar la solicitud.',
  uncertain: 'Resultado desconocido · Prepará un recurso nuevo para continuar.',
  unavailable: 'No se pudo consultar el pipeline. Volvé a consultarlo cuando esté disponible.',
  static: 'Abrí esta página desde el servidor del laboratorio local para enviar solicitudes.',
  reset: 'Preparar recurso', user: 'Usuario', reserve: 'reservar', release: 'liberar',
  bronze: 'Registros en Bronze', silver: 'Eventos en Silver', attempts: 'Intentos en ventanas confirmadas',
} : {
  waiting: 'Waiting for the local services…',
  operationPending: 'Pending · An operation is in progress.',
  unknownOutcome: 'Outcome unknown. No retry was sent. Prepare a fresh resource before continuing.',
  connected: 'Local lab connected. Choose an action to send a request.',
  uncertain: 'unknown · An operation had an unknown outcome. Prepare a fresh resource.',
  unavailable: 'Pipeline unavailable. No current result is asserted. Refresh after recovery.',
  static: 'Open this page through the local lab server. The static preview cannot send service requests.',
  reset: 'Reset', user: 'User', reserve: 'reserve', release: 'release',
  bronze: 'Bronze records', silver: 'Silver events', attempts: 'Attempts in committed windows',
};
const states = {
  empty: 'Sin eventos', pending: 'Pendiente', finalized: 'Confirmado', stale: 'Desactualizado',
  unavailable: 'No disponible', timeout: 'Se agotó el tiempo', error: 'Error', unknown: 'Resultado desconocido',
};
// The local API returns human-readable messages without a stable identifier for each one.
const messages = new Map([
  ['A fresh resource with one unit is ready. Previous resources are no longer observed.', 'El recurso nuevo tiene una unidad disponible. El laboratorio ahora observa ese recurso.'],
  ['The last outcome is unknown. Prepare a fresh resource.', 'Se desconoce el resultado anterior. Prepará un recurso nuevo.'],
  ['No hold to release. Reserve a unit first.', 'Primero reservá una unidad para poder liberarla.'],
  ['Authentication unavailable. No reservation request was sent; try again after recovery.', 'Autenticación no disponible. El laboratorio no envió la solicitud de reserva. Volvé a intentarlo cuando se recupere el servicio.'],
  ['Authentication did not succeed.', 'No se pudo autenticar al usuario.'],
  ['Ratchet did not return a usable response. Outcome unknown; no retry was sent.', 'Ratchet devolvió una respuesta que el laboratorio no pudo interpretar. Se desconoce el resultado y no se reintentó la solicitud.'],
  ['Unusable Ratchet response. Outcome unknown; prepare a fresh resource.', 'El laboratorio no pudo interpretar la respuesta de Ratchet. Se desconoce el resultado. Prepará un recurso nuevo.'],
  ['Ratchet denied release. Only the owner can release this hold.', 'Ratchet rechazó la solicitud. Solo quien hizo la reserva puede liberarla.'],
  ['Ratchet protected capacity. The requested unit was unavailable.', 'Ratchet rechazó la solicitud porque no había unidades disponibles.'],
  ['Authentication was rejected. The next explicit action will sign in again; no retry was sent.', 'Se rechazó la autenticación. La próxima acción iniciará sesión de nuevo. El laboratorio no reintentó esta solicitud.'],
  ['Outcome unknown; prepare a fresh resource.', 'Se desconoce el resultado. Prepará un recurso nuevo.'],
  ['The local services could not complete this operation.', 'Los servicios locales no pudieron completar la operación.'],
  ['An operation had an unknown outcome. Prepare a fresh resource.', 'Se desconoce el resultado de una operación. Prepará un recurso nuevo.'],
  ['The 15-minute observation budget ended. No complete result is asserted.', 'Se agotaron los 15 minutos de observación. No se pudo verificar un resultado completo.'],
  ['Start the lab with --nexa to connect the pipeline.', 'Iniciá el laboratorio con --nexa para conectar el pipeline.'],
  ['Nexa stopped. Inspect the launcher log.', 'Nexa se detuvo. Revisá el registro del lanzador.'],
  ['The pipeline could not be read. No result was invented.', 'No se pudo consultar el pipeline. El laboratorio no pudo verificar el resultado.'],
  ['Waiting for committed Nexa results.', 'Esperando los resultados confirmados de Nexa.'],
  ['Nexa has not refreshed this snapshot recently.', 'Nexa no actualizó esta lectura recientemente.'],
  ['Nexa observed this resource with no events or windows yet.', 'Nexa observó este recurso y todavía no registró eventos ni ventanas.'],
  ['Committed windows match the accepted events.', 'Las ventanas confirmadas coinciden con los eventos aceptados.'],
  ['Events are arriving; target windows are not all finalized.', 'El pipeline está recibiendo eventos y quedan ventanas por confirmar.'],
]);
const translate = message => spanish ? messages.get(message) ?? message : message;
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
    const label = action === 'reset' ? copy.reset : `${copy.user} ${user} · ${copy[action]}`;
    busy = true;
    revision++;
    clearTimeout(metricsTimer);
    controls();
    status.textContent = copy.waiting;
    metricsStatus.textContent = copy.operationPending;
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
      const message = [outcome, translate(result.message)].filter(Boolean).join(' — ');
      const item = document.createElement('li');
      item.textContent = `${label} — ${message}`;
      history.prepend(item);
      status.textContent = message;
    } catch {
      uncertain = true;
      sessionStorage.setItem('unknownResource', resource.textContent);
      status.textContent = copy.unknownOutcome;
      const item = document.createElement('li');
      item.textContent = `${label} — ${status.textContent}`;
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
    if (!connected) status.textContent = copy.connected;
    connected = true;
    uncertain = state.uncertain || sessionStorage.getItem('unknownResource') === state.resource_id;
    resource.textContent = state.resource_id;
    controls();
    if (uncertain) {
      metricsStatus.textContent = copy.uncertain;
      clearMetrics();
      return;
    }
    const response = await fetch('/lab/metrics', {headers: {'X-Keystone-Read': '1'}});
    if (!response.ok) throw new Error();
    const result = await response.json();
    if (observedRevision !== revision) return;
    if (!['empty', 'pending', 'finalized', 'stale', 'unavailable', 'timeout', 'error', 'unknown'].includes(result.state)) throw new Error();
    metricsStatus.textContent = `${spanish ? states[result.state] : result.state} · ${translate(result.message)}`;
    const counts = [];
    if (Number.isInteger(result.bronze_records)) counts.push(`${copy.bronze}: ${result.bronze_records}`);
    if (Number.isInteger(result.accepted_events)) counts.push(`${copy.silver}: ${result.accepted_events}`);
    if (Number.isInteger(result.totals?.attempt_count)) counts.push(`${copy.attempts}: ${result.totals.attempt_count}`);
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
    metricsStatus.textContent = copy.unavailable;
    if (!connected) status.textContent = copy.static;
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
