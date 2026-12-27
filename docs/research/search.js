// The research records are rendered in HTML. Search works offline.
(() => {
  const filters = document.getElementById('filters');
  const level = filters.querySelector('select');
  const query = filters.querySelector('input');
  const empty = document.getElementById('empty');
  const groups = [...document.querySelectorAll('.research-group')];
  const normalize = text => text.normalize('NFKD').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
  const entries = [...document.querySelectorAll('.research-row')].map(row => ({
    row, text: normalize(row.textContent + ' ' + row.dataset.terms)
  }));
  if (!entries.length) return;
  function apply() {
    const terms = normalize(query.value).split(/\s+/);
    let count = 0;
    for (const {row, text} of entries) {
      row.hidden = (level.value && row.dataset.level !== level.value) || !terms.every(t => text.includes(t));
      if (!row.hidden) count++;
    }
    for (const group of groups) {
      group.hidden = (level.value && group.dataset.group !== level.value) ||
                     (query.value.trim() && !group.querySelector('.research-row:not([hidden])'));
    }
    document.getElementById('count').textContent = count + (count === 1 ? ' record' : ' records');
    empty.hidden = count > 0;
  }
  query.addEventListener('input', apply);
  level.addEventListener('change', apply);
  empty.querySelector('button').addEventListener('click', () => {
    query.value = level.value = '';
    apply();
    query.focus();
  });
  filters.hidden = false;
  apply();
})();
