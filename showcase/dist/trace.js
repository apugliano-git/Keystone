const steps = [
  [200, 'Hold created', 'A takes the only available unit. Ratchet accepts the hold and records the creation event.', '1 → 0', 'RESERVATION_HOLD_CREATED'],
  [409, 'Insufficient availability', 'B requests the same resource while A’s hold is active. Ratchet returns INSUFFICIENT_AVAILABILITY and leaves the stock unchanged.', '0 → 0', 'RESERVATION_REJECTED'],
  [403, 'Release forbidden', 'B is authenticated but does not own A’s hold. Ratchet denies the release and the unit stays reserved.', '0 → 0', 'None reported'],
  [200, 'Hold released', 'A releases their own hold. Ratchet restores the unit to available inventory and records the release.', '0 → 1', 'RESERVATION_RELEASED'],
];

const buttons = document.querySelectorAll('[data-step]');
const fields = Object.fromEntries(['step-number', 'status', 'step-title', 'description', 'stock', 'event'].map(id => [id, document.getElementById(id)]));

for (const button of buttons) {
  button.addEventListener('click', () => {
    const index = Number(button.dataset.step);
    const [code, title, description, stock, event] = steps[index];
    for (const item of buttons) item.setAttribute('aria-pressed', String(item === button));
    fields['step-number'].textContent = `STEP 0${index + 1} / 04`;
    fields.status.textContent = `HTTP ${code}`;
    fields.status.className = code === 200 ? 'good' : 'warn';
    fields['step-title'].textContent = title;
    fields.description.textContent = description;
    fields.stock.textContent = stock;
    fields.event.textContent = event;
  });
}
