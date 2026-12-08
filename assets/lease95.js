{
  // ---- Short lease rules (HDB, CPF, MAS). Update here if rules change. ----
  const R = { hdbLtv: 0.75, bankHigh: 0.75, bankLow: 0.55, cashHigh: 0.05, cashLow: 0.10, ageCap: 65, minLease: 20, coverAge: 95 };

  const form = document.getElementById('l95');
  if (form) {
    const $ = (id) => document.getElementById(id);
    const n = (v) => { const x = parseFloat(String(v).replace(/[^0-9.]/g, '')); return isFinite(x) ? x : 0; };
    const num = (id) => n($(id).value);
    const fmt = (x) => (x < 0 ? '-' : '') + '$' + Math.round(Math.abs(x)).toLocaleString('en-SG');
    const pct = (x) => (Math.round(x * 1000) / 10) + '%';
    const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    const now = new Date(), yr = now.getFullYear() + now.getMonth() / 12;
    const pick = (name) => (form.querySelector('input[name=' + name + ']:checked') || {}).value;

    let buyers = [{ age: '35', oa: '50000', oam: '1100' }, { age: '38', oa: '30000', oam: '900' }];

    function bsd(p) {
      const b = [[180000, .01], [180000, .02], [640000, .03], [500000, .04], [1500000, .05], [Infinity, .06]];
      let t = 0, r = p;
      for (const [s, q] of b) { const x = Math.min(r, s); t += x * q; r -= x; if (r <= 0) break; }
      return Math.floor(t);
    }

    function stats() {
      const ages = buyers.map((b) => n(b.age)).filter((a) => a > 0);
      return {
        age: ages.length ? Math.min(...ages) : 0,
        avg: ages.length ? ages.reduce((s, a) => s + a, 0) / ages.length : 0,
        oa: buyers.reduce((s, b) => s + n(b.oa), 0),
        oam: buyers.reduce((s, b) => s + n(b.oam), 0),
      };
    }

    function drawBuyers() {
      $('l-buyers').innerHTML = buyers.map((b, i) => `<div class="row2 buyer buyer3">
        <div class="field"><label for="lb${i}a">Buyer ${i + 1} age</label><div class="age-row"><input id="lb${i}a" data-i="${i}" data-k="age" inputmode="numeric">${buyers.length > 1 ? `<button type="button" class="rm-buyer" data-rm="${i}" aria-label="Remove buyer ${i + 1}">✕</button>` : ''}</div></div>
        <div class="field"><label for="lb${i}o">CPF OA now</label><div class="money"><input id="lb${i}o" data-i="${i}" data-k="oa" inputmode="numeric"></div></div>
        <div class="field"><label for="lb${i}m">OA inflow / month</label><div class="money"><input id="lb${i}m" data-i="${i}" data-k="oam" inputmode="numeric"></div></div>
      </div>`).join('');
      buyers.forEach((b, i) => { $('lb' + i + 'a').value = b.age; $('lb' + i + 'o').value = b.oa; $('lb' + i + 'm').value = b.oam; });
      $('l-add').style.display = buyers.length >= 4 ? 'none' : '';
    }

    function run(f, I) {
      const VL = Math.min(I.P, I.V), cov = Math.max(0, I.P - I.V);
      const cap = I.L >= R.minLease ? VL * f : 0;
      let ltv = 0, ten = 0, minPct = 0, note = '';
      if (I.lender === 'hdb' && I.ptype === 'hdb') {
        ten = Math.floor(Math.min(25, R.ageCap - I.avg, I.L - R.minLease));
        if (I.L < R.minLease || ten < 1) { ten = 0; note = 'An HDB loan isn\'t possible at this age or lease.'; } else ltv = R.hdbLtv * f;
      } else {
        ten = Math.max(1, Math.round(I.ten));
        const low = ten > (I.ptype === 'hdb' ? 25 : 30) || I.avg + ten > R.ageCap;
        minPct = low ? R.cashLow : R.cashHigh;
        ltv = I.L < R.minLease ? 0 : (low ? R.bankLow : R.bankHigh) * (I.pr ? f : 1);
        if (low) note = 'The tenure and age push the bank loan down to 55% LTV.';
      }
      const lim = Math.floor(VL * ltv);
      const loan = I.known > 0 && ltv > 0 ? Math.min(lim, I.known) : lim;
      const capped = I.known > 0 && lim < I.known;
      const stamp = bsd(Math.max(I.P, I.V));
      const ehg = I.ptype === 'hdb' && I.L >= R.minLease ? I.ehg * f : 0;
      const oth = I.ptype === 'hdb' && I.L >= R.minLease ? I.chg + I.phg : 0;
      const minC = minPct * VL, forced = cov + minC;
      const cpfOk = Math.max(0, I.P - loan - forced) + stamp;
      const avail = I.oa + ehg + oth;
      const upCPF = Math.min(avail, cpfOk, cap);
      const shortUp = cpfOk - upCPF, upCash = forced + shortUp;
      const months = ten * 12, i = I.rate / 1200;
      const M = loan > 0 && months > 0 ? (i > 0 ? loan * i / (1 - Math.pow(1 + i, -months)) : loan / months) : 0;
      let left = cap - upCPF, oa = avail - upCPF, cash = 0;
      const ph = [], yrs = [];
      for (let m = 1; m <= months; m++) {
        oa += I.oam;
        const c = Math.min(M, oa, left); oa -= c; left -= c;
        const k = M - c; cash += k;
        const y = Math.ceil(m / 12) - 1; yrs[y] = yrs[y] || [0, 0]; yrs[y][0] += c; yrs[y][1] += k;
        const r = Math.round(k), last = ph[ph.length - 1];
        if (last && last.a === r) last.to = m; else ph.push({ from: m, to: m, a: r });
      }
      return { VL, cov, cap, ltv: VL ? loan / VL : 0, ten, loan, capped, stamp, ehg, minC, shortUp, upCash, M, months, cash, total: upCash + cash, ph, yrs, note };
    }

    function syncLoan() {
      const ptype = pick('ptype');
      const hdbRadio = form.querySelector('input[name=lender][value=hdb]');
      hdbRadio.disabled = ptype !== 'hdb';
      if (ptype !== 'hdb' && hdbRadio.checked) form.querySelector('input[name=lender][value=bank]').checked = true;
      const lender = pick('lender');
      $('l-grants').style.display = ptype === 'hdb' ? '' : 'none';
      $('l-prw').style.display = lender === 'bank' ? 'flex' : 'none';
      $('l-ten').disabled = lender === 'hdb';
      if (lender === 'hdb') {
        $('l-ten').value = Math.max(0, Math.floor(Math.min(25, R.ageCap - stats().avg, num('l-lease') - R.minLease)));
        $('l-tenhint').textContent = '(set by HDB)';
      } else $('l-tenhint').textContent = '';
    }

    function calc() {
      syncLoan();
      const S = stats();
      const I = { P: num('l-price'), V: num('l-val') || num('l-price'), L: num('l-lease'), age: S.age, avg: S.avg, oa: S.oa, oam: S.oam,
        lender: pick('lender'), ptype: pick('ptype'), rate: num('l-rate'), ten: num('l-ten'), known: num('l-known'), pr: $('l-pr').checked,
        ehg: num('l-ehg'), chg: num('l-chg'), phg: num('l-phg') };
      const need = R.coverAge - I.age;
      const f = I.L < R.minLease ? 0 : (I.L >= need ? 1 : Math.max(0, (I.L - R.minLease) / (need - R.minLease)));
      const a = run(f, I), b = run(1, I);

      $('r-cash').textContent = fmt(a.upCash);
      $('r-fac').textContent = pct(f) + ' · covers to age ' + Math.floor(I.age + I.L);
      $('r-cap').textContent = fmt(a.cap);
      $('r-loan').textContent = fmt(a.loan) + ' · ' + pct(a.ltv) + ' · ' + a.ten + ' yrs';
      $('r-m').textContent = fmt(a.M);
      $('r-total').textContent = fmt(a.total);
      $('r-extra').textContent = fmt(a.total - b.total);

      const ym = (m) => { const y = Math.ceil(m / 12); return 'year ' + y + ', month ' + (m - (y - 1) * 12); };
      const W = [];
      if (a.cov > 0) W.push(['Cash over valuation', 'Before completion', fmt(a.cov)]);
      if (a.minC > 0) W.push(['Minimum cash downpayment', 'Bank loan, before completion', fmt(a.minC)]);
      if (a.shortUp > 0.5) W.push(['Downpayment and stamp duty CPF can\'t cover', 'At completion', fmt(a.shortUp)]);
      if (!W.length) W.push(['Nothing upfront', 'CPF covers the downpayment and stamp duty', '$0']);
      a.ph.forEach((p) => {
        const len = p.to - p.from + 1;
        const t = p.a <= 0 ? 'Instalments paid by CPF' : p.a >= Math.round(a.M) - 1 ? 'Full instalment in cash' : len === 1 ? 'Part cash (CPF limit runs out)' : 'Cash top-up each month';
        W.push([t, ym(p.from) + ' to ' + ym(p.to), p.a > 0 ? fmt(p.a) + (len > 1 ? '/mth' : '') : '$0']);
      });
      $('r-when').innerHTML = W.map(([t, s, v]) => `<li><span>${esc(t)}<br><small style="color:#C3D0DF">${esc(s)}</small></span><b>${esc(v)}</b></li>`).join('');
      $('r-years').innerHTML = a.yrs.map((r, i) => `<tr><td>Year ${i + 1}</td><td class="num">${fmt(r[0])}</td><td class="num">${fmt(r[1])}</td></tr>`).join('');

      const F = [];
      if (I.L < R.minLease) F.push(['warn', 'Under 20 years of lease left: no CPF, no HDB loan and no grants. It\'s all cash.']);
      else if (f < 1) F.push(['', `To cover the youngest buyer to 95 the lease needs ${Math.ceil(need)} years. This one has ${I.L.toFixed(1)}, so CPF, the loan and the EHG are cut to ${pct(f)}.`]);
      if (a.note) F.push(['warn', a.note]);
      if (I.known > 0) F.push(['', a.capped ? `The short lease caps your loan at ${fmt(a.loan)}, ${fmt(I.known - a.loan)} below the ${fmt(I.known)} you're eligible for.` : `Your eligible loan of ${fmt(I.known)} is already under the pro-rated cap, so it isn't cut.`]);
      $('r-flags').innerHTML = F.map(([c, t]) => `<div class="flag ${c}">${esc(t)}</div>`).join('');

      const later = a.ph.find((p) => p.a > 0 && p.a >= Math.round(a.M) - 1);
      const msg = `Hi Andik, I used your short lease calculator and would like you to check my numbers.\n\nPrice ${fmt(I.P)},\nValuation ${fmt(I.V)},\n${I.L.toFixed(1)} yrs lease left,\nyoungest buyer ${I.age}.\nPro-rated to ${pct(f)}.\nCash upfront ${fmt(a.upCash)}${later ? `,\nfull instalment in cash from ${ym(later.from)}.` : '.'}`;
      $('r-wa').href = $('r-wa').href.split('?')[0] + '?text=' + encodeURIComponent(msg);
    }

    drawBuyers();
    $('l-buyers').addEventListener('input', (e) => { const t = e.target; if (t.dataset.k) buyers[+t.dataset.i][t.dataset.k] = t.value; });
    $('l-buyers').addEventListener('click', (e) => { const t = e.target.closest('[data-rm]'); if (t) { buyers.splice(+t.dataset.rm, 1); drawBuyers(); calc(); } });
    $('l-add').addEventListener('click', () => { if (buyers.length < 4) { buyers.push({ age: '', oa: '', oam: '' }); drawBuyers(); $('lb' + (buyers.length - 1) + 'a').focus(); calc(); } });
    $('l-start').addEventListener('input', () => { const s = num('l-start'); if (s > 1900) $('l-lease').value = Math.max(0, s + 99 - yr).toFixed(1); });
    form.addEventListener('input', calc);
    form.addEventListener('change', calc);
    form.addEventListener('submit', (e) => e.preventDefault());
    const s0 = num('l-start'); if (s0 > 1900) $('l-lease').value = Math.max(0, s0 + 99 - yr).toFixed(1);
    calc();
  }
}
