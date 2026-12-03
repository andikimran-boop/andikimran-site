// New launch project pages (Wynwood Grand, Chencharu Central Residences): eligibility checks + preview booking.
// Every form ends in a WhatsApp to 8736 8736 with a source ref, e.g. WG-G = Wynwood Grand via Google Ads.
{
  const WA = '6587368736';
  const waLink = (text) => 'https://wa.me/' + WA + '?text=' + encodeURIComponent(text);

  // Short source tag on every message, so each lead can be counted per channel (Google, Meta, TikTok...).
  const cfg = document.querySelector('[data-project]');
  const PROJECT = cfg ? cfg.dataset.project : 'a new launch';
  const P = cfg ? cfg.dataset.ref : 'NL';
  const ref = (() => {
    let q = {}; try { q = Object.fromEntries(new URLSearchParams(location.search)); } catch (x) {}
    const r = document.referrer || '';
    if (q.gclid || q.gbraid || q.wbraid) return P + '-G';
    if (q.fbclid || /facebook|instagram|meta/i.test(q.utm_source || '')) return P + '-M';
    if (q.ttclid || /tiktok/i.test(q.utm_source || '')) return P + '-T';
    if (q.utm_source) return P + '-' + q.utm_source.slice(0, 6).toUpperCase();
    if (/google\./i.test(r)) return P + '-S';
    if (/facebook\.|instagram\./i.test(r)) return P + '-M';
    if (/tiktok\./i.test(r)) return P + '-T';
    return P + '-D';
  })();
  // Only a booking counts as a lead (one conversion). The eligibility check is a step on the way, tracked separately.
  const push = (event, method) => {
    try { (window.dataLayer = window.dataLayer || []).push({ event, lead_method: method, lead_ref: ref }); } catch (x) {}
    if (window.gtag) { try { window.gtag('event', event, { lead_method: method, lead_ref: ref }); } catch (x) {} }
  };
  const track = (method) => push('generate_lead', method);
  let checkSummary = '';

  // ---------- eligibility check
  const elig = document.querySelector('form.wg-elig');
  if (elig) {
    const box = document.querySelector('.wg-result');
    const err = elig.querySelector('.err');
    const LABEL = {
      sc: { yes: 'SC household', no: 'No SC buyer' },
      inc: { yes: 'Income within $16k', no: 'Income above $16k', unsure: 'Income not sure' },
      hdb: { no: 'No HDB now', mop: 'Own HDB, MOP done', nomop: 'Own HDB, before MOP' },
      sub: { no: 'First-timer', yes: 'Second-timer' },
      pvt: { no: 'No private property (30 months)', yes: 'Private property in last 30 months' },
    };
    elig.addEventListener('submit', (e) => {
      e.preventDefault();
      const a = {};
      for (const k of Object.keys(LABEL)) {
        const c = elig.querySelector('input[name="' + k + '"]:checked');
        if (!c) { err.textContent = 'Please answer all five questions.'; return; }
        a[k] = c.value;
      }
      err.textContent = '';
      const stop = [], notes = [];
      if (a.sc === 'no') stop.push('An EC from the developer needs at least one Singapore Citizen, with the other buyer a Citizen or PR.');
      if (a.inc === 'no') stop.push('Your household income is above the $16,000 EC ceiling. A resale EC or a private condo may fit instead.');
      if (a.hdb === 'nomop') stop.push('You need to finish your MOP before you can buy an EC. Tell me your MOP date and we\'ll plan around it.');
      if (a.pvt === 'yes') stop.push('Owning, or selling, private property in the last 30 months usually rules you out of a new EC for now.');
      if (a.inc === 'unsure') notes.push('Not sure about income? We\'ll check it together. It\'s the average gross monthly income of everyone in the application.');
      if (a.sub === 'no') notes.push('As first-timers, you may get up to $30,000 in CPF housing grants, depending on income.');
      else notes.push('As second-timers, you\'d usually pay a resale levy and get no grant. We\'ll plan it into your budget.');
      if (a.hdb === 'mop') notes.push('You keep living in your HDB while Wynwood Grand is built, then sell within 6 months of collecting your keys.');
      const ok = stop.length === 0;
      box.querySelector('.wg-verdict').innerHTML = ok
        ? '<b>Looks like you can buy Wynwood Grand.</b> Here\'s what applies to you:'
        : '<b>A few things to sort out first.</b> It\'s not necessarily a no. Let\'s look at it together:';
      box.querySelector('.wg-notes').innerHTML = (ok ? notes : stop.concat(notes)).map((t) => '<li>' + t + '</li>').join('');
      const summary = Object.keys(LABEL).map((k) => LABEL[k][a[k]]).join(', ');
      checkSummary = summary + (ok ? '' : ' (needs a check)');
      push('eligibility_done', 'ec_check');
      elig.hidden = true; box.hidden = false;
      box.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });
    box.querySelector('.wg-again').addEventListener('click', () => { elig.reset(); box.hidden = true; elig.hidden = false; });
  }

  // ---------- e-brochure form: home type, name, WhatsApp, preview date. Ends in WhatsApp to 8736 8736 (WhatChimp)
  // and a copy to the Make lead webhook, which emails Andik.
  const LEAD_HOOK = 'https://hook.eu1.make.com/behhtu1zhznscgj86duodqck7d3mqles';   // Make: "New launch brochure leads to email"
  const steps = document.querySelector('form.lp-steps');
  if (steps) {
    const err = steps.querySelector('.err');
    const done = steps.parentElement.querySelector('.done');
    const back = steps.querySelector('.lp-back');
    const next = steps.querySelector('.lp-next');
    const all = [...steps.querySelectorAll('.lp-step')];
    let cur = 1;
    const txt = (n) => { const el = steps.querySelector('input[name="' + n + '"]:not([type=radio])'); return el ? el.value.trim() : ''; };
    const pick = (n) => { const c = steps.querySelector('input[name="' + n + '"]:checked'); return c ? c.value : ''; };
    const mobile = () => txt('mobile').replace(/\D/g, '').replace(/^65(?=\d{8}$)/, '');
    const show = (n) => {
      cur = n;
      all.forEach((s) => { s.hidden = Number(s.dataset.step) !== n; });
      back.hidden = n === 1;
      next.hidden = n === 1 || n === 4;      // steps 1 and 4 advance on tap
      steps.querySelector('.lp-nm').textContent = txt('name').split(' ')[0];
      err.textContent = '';
      const f = steps.querySelector('.lp-step[data-step="' + n + '"] input:not([type=radio])'); if (f) f.focus();
    };
    const check = (n) => {
      if (n === 1 && !pick('beds')) return 'Please pick one.';
      if (n === 2 && !txt('name')) return 'Please tell me your name.';
      if (n === 3 && !/^[89]\d{7}$/.test(mobile())) return 'Please enter a Singapore mobile number (8 digits, starting with 8 or 9).';
      if (n === 4 && !pick('visit')) return 'Please pick one.';
      return '';
    };
    const finish = () => {
      const m = mobile();
      const lead = { project: PROJECT, home_type: pick('beds'), name: txt('name'), mobile: m.slice(0, 4) + ' ' + m.slice(4),
        wa_link: 'https://wa.me/65' + m, preview: pick('visit'), check: checkSummary, ref,
        submitted_at: new Date().toLocaleString('en-SG', { timeZone: 'Asia/Singapore' }), page: location.href };
      if (LEAD_HOOK) { try { fetch(LEAD_HOOK, { method: 'POST', mode: 'no-cors', body: new URLSearchParams(lead) }); } catch (x) {} }
      const msg = 'Hi Andik, I\'m ' + lead.name + '. Please send me the ' + PROJECT + ' e-brochure.\n' +
        'Looking for: ' + lead.home_type + '\n' +
        'Showflat: ' + lead.preview + '\n' +
        (checkSummary ? 'My check: ' + checkSummary + '\n' : '') + '(Ref: ' + ref + ')';
      const url = waLink(msg);
      track('launch_brochure');
      steps.style.display = 'none';
      if (done) { done.classList.add('show'); done.querySelector('.wg-open').href = url; }
      setTimeout(() => { location.href = url; }, 250);   // let the webhook call leave first
    };
    back.addEventListener('click', () => show(cur - 1));
    steps.querySelectorAll('input[name="beds"]').forEach((r) => r.addEventListener('change', () => setTimeout(() => show(2), 160)));
    steps.querySelectorAll('input[name="visit"]').forEach((r) => r.addEventListener('change', () => setTimeout(finish, 160)));
    steps.addEventListener('submit', (e) => {
      e.preventDefault();
      const problem = check(cur);
      if (problem) { err.textContent = problem; return; }
      if (cur < 4) show(cur + 1);
    });
  }

  // ---------- private condo upgrade check (ABSD, MOP, loan)
  const pc = document.querySelector('form.pc-check');
  if (pc) {
    const box = document.querySelector('.pc-result');
    const err = pc.querySelector('.err');
    const LABEL = {
      who: { couple: 'Married couple, at least one SC', single: 'Single Singapore Citizen', pr: 'PR or foreigner' },
      hdb: { no: 'No home now', mop: 'Own HDB, MOP done', nomop: 'Own HDB, before MOP', pvt: 'Own private property' },
      loan: { yes: 'Loan on current home', no: 'No loan on current home' },
    };
    pc.addEventListener('submit', (e) => {
      e.preventDefault();
      const a = {};
      for (const k of Object.keys(LABEL)) {
        const c = pc.querySelector('input[name="' + k + '"]:checked');
        if (!c) { err.textContent = 'Please answer all three questions.'; return; }
        a[k] = c.value;
      }
      err.textContent = '';
      const notes = [];
      let verdict = '<b>You can buy ' + PROJECT + '.</b> Here\'s what applies to you:';
      if (a.hdb === 'nomop') {
        verdict = '<b>Finish your MOP first.</b> HDB owners can buy private property only after their MOP. Tell me your MOP date and we\'ll plan around it.';
      } else if (a.hdb === 'no') {
        notes.push(a.who === 'pr' ? 'As PRs or foreigners, ABSD applies even on a first home. I\'ll confirm your rate.' : 'As Singapore Citizens buying your first home, there\'s no ABSD to pay.');
        notes.push('The bank can lend up to 75% of the price if your income supports it.');
      } else {
        if (a.who === 'couple') {
          notes.push('You can keep your current home while ' + PROJECT + ' is built.');
          notes.push('ABSD (20% for a second home) is paid when you buy, then refunded if you sell your first home within 6 months of TOP. We plan that cash before you book.');
        } else {
          notes.push('ABSD on a second home is not refundable for you, so selling first is usually the better route. We\'ll time it so you don\'t rush.');
        }
        if (a.loan === 'yes') notes.push('With a loan still on your current home, the new bank loan is capped at 45% of the price instead of 75%, so more comes from cash and CPF. Selling first, or paying the loan down, changes this.');
        if (a.hdb === 'pvt') notes.push('Owning private property already? We\'ll check your ABSD and loan limits carefully before you book.');
      }
      box.querySelector('.wg-verdict').innerHTML = verdict;
      box.querySelector('.wg-notes').innerHTML = notes.map((t) => '<li>' + t + '</li>').join('');
      const summary = Object.keys(LABEL).map((k) => LABEL[k][a[k]]).join(', ');
      checkSummary = summary;
      push('eligibility_done', 'condo_check');
      pc.hidden = true; box.hidden = false;
      box.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });
    box.querySelector('.wg-again').addEventListener('click', () => { pc.reset(); box.hidden = true; pc.hidden = false; });
  }
}
