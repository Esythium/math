// The full catalog is rendered in HTML. Search does not require a fetch.
(() => {
  const filters = document.getElementById('filters');
  const subject = filters.querySelector('select');
  const query = filters.querySelector('input');
  const empty = document.getElementById('empty');
  const normalize = text => text.normalize('NFKD').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
  const entries = [...document.querySelectorAll('.record')].map(row => ({
    row, text: normalize(row.textContent + ' ' + row.dataset.terms)
  }));
  function apply() {
    const terms = normalize(query.value).split(/\s+/);
    let count = 0;
    for (const {row, text} of entries) {
      row.hidden = (subject.value && row.dataset.subject !== subject.value) ||
                   !terms.every(t => text.includes(t));
      if (!row.hidden) count++;
    }
    document.getElementById('count').textContent = count + (count === 1 ? ' paper' : ' papers');
    empty.hidden = count > 0;
  }
  query.addEventListener('input', apply);
  subject.addEventListener('change', apply);
  empty.querySelector('button').addEventListener('click', () => {
    query.value = subject.value = '';
    apply();
    query.focus();
  });
  filters.hidden = false;
  apply();
})();
