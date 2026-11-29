const filter = document.querySelector('.event-filter');
const query = filter.querySelector('input');
const status = filter.querySelector('[role="status"]');
const events = [...document.querySelectorAll('#events li')];

query.addEventListener('input', () => {
  const term = query.value.toLowerCase().trim();
  let matches = 0;
  for (const event of events) {
    const text = event.textContent.toLowerCase();
    event.hidden = !text.includes(term);
    if (!event.hidden) matches++;
  }
  status.textContent = matches
    ? status.dataset.count.replace('{count}', matches).replace('{total}', events.length)
    : status.dataset.empty;
});
filter.hidden = false;
