(function () {
  const form = document.querySelector('.record');
  let dirty = false;
  // Grow note boxes so the whole note shows on the printout.
  form.addEventListener('input', e => {
    dirty = true;
    const t = e.target;
    if (t.tagName === 'TEXTAREA') { t.style.height = 'auto'; t.style.height = t.scrollHeight + 2 + 'px'; }
  });
  form.addEventListener('submit', e => e.preventDefault());
  form.addEventListener('reset', e => {
    if (dirty && !confirm('Clear everything you typed?')) return e.preventDefault();
    dirty = false;
    form.querySelectorAll('textarea').forEach(t => t.style.height = '');
  });
  window.addEventListener('beforeunload', e => { if (dirty) e.preventDefault(); });
  document.getElementById('print').addEventListener('click', () => window.print());
})();
