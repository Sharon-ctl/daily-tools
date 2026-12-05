(function () {
  const money = n => '₹' + n.toLocaleString('en-IN', { maximumFractionDigits: 0 });
  const num = n => n.toLocaleString('en-IN', { maximumFractionDigits: 2 });
  const date = d => d.toLocaleDateString('en-IN', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });

  // Cover is taken to run up to the day before the same date N months later.
  function warrantyEnd(start, months) {
    const y = start.getUTCFullYear(), m = start.getUTCMonth() + months, d = start.getUTCDate();
    const last = new Date(Date.UTC(y, m + 1, 0)).getUTCDate();
    // If that month has no such date, cover runs to its last day.
    return new Date(Date.UTC(y, m, d > last ? last : d - 1));
  }

  const tools = {
    'repair-or-replace': v => {
      if (!(v.after > 0 && v.life > 0 && v.price > 0)) return { error: 'Years and new price must be more than zero.' };
      const fix = v.quote / v.after, buy = v.price / v.life;
      const close = Math.abs(fix - buy) <= 0.1 * Math.max(fix, buy);
      return {
        big: close ? 'Close call' : fix < buy ? 'Repair costs less' : 'Replacing costs less',
        text: close ? 'The yearly costs are within 10%. Think about reliability and features.' : 'Based on cost per year of use, using your estimates.',
        rows: [['Repair, per year', money(fix)], ['New one, per year', money(buy)], ['Paid today to repair', money(v.quote)], ['Paid today to replace', money(v.price)]]
      };
    },
    'warranty': v => {
      if (!(Number.isInteger(v.months) && v.months >= 1 && v.months <= 600)) return { error: 'Enter whole months from 1 to 600.' };
      const start = new Date(v.bought + 'T00:00:00Z');
      const now = new Date(), today = Date.UTC(now.getFullYear(), now.getMonth(), now.getDate());
      if (start > today) return { error: 'The purchase date is in the future. Check the date.' };
      const end = warrantyEnd(start, v.months), left = Math.round((end - today) / 864e5);
      return {
        big: date(end),
        text: left < 0 ? 'This warranty looks to have ended. Check for extended or part-specific cover.' : left === 0 ? 'Cover looks to end today.' : 'Estimated last day of cover.',
        rows: [[left < 0 ? 'Days since it ended' : 'Days left', num(Math.abs(left))], ['Purchased', date(start)]]
      };
    },
    'electricity-cost': v => {
      if (v.hours > 24 || v.days > 31) return { error: 'Use at most 24 hours a day and 31 days a month.' };
      const units = v.watts * v.count * v.hours * v.days / 1000, cost = units * v.rate;
      return {
        big: money(cost) + ' a month',
        text: 'Estimated energy charge for this appliance.',
        rows: [['Units a month', num(units)], ['Cost for 12 such months', money(cost * 12)]]
      };
    }
  };

  const form = document.querySelector('form[data-tool]');
  const out = document.querySelector('.result');

  function el(tag, text, cls) {
    const e = document.createElement(tag);
    if (text) e.textContent = text;
    if (cls) e.className = cls;
    return e;
  }

  function update() {
    const inputs = [...form.querySelectorAll('input')];
    if (inputs.some(i => i.validity.badInput)) return out.replaceChildren(el('p', 'Check the highlighted entry. It is not a valid value.'));
    if (inputs.some(i => i.value === '')) return out.replaceChildren(el('p', out.dataset.empty));
    const v = {};
    for (const i of inputs) v[i.name] = i.type === 'date' ? i.value : Number(i.value);
    if (Object.values(v).some(x => x < 0)) return out.replaceChildren(el('p', 'Numbers cannot be negative.'));
    const r = tools[form.dataset.tool](v);
    if (r.error) return out.replaceChildren(el('p', r.error));
    const dl = el('dl');
    for (const [k, val] of r.rows) {
      const row = el('div');
      row.append(el('dt', k), el('dd', val));
      dl.append(row);
    }
    out.replaceChildren(el('p', r.big, 'big'), el('p', r.text), dl);
  }

  form.addEventListener('input', update);
  form.addEventListener('submit', e => e.preventDefault());
  form.addEventListener('reset', () => setTimeout(update));
  update();
})();
