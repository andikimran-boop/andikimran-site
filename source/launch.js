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
  const track = (method) => { try { (window.dataLayer = window.dataLayer || []).push({ event: 'generate_lead', lead_method: method, lead_ref: ref }); } catch (x) {} };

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
      const msg = 'Hi Andik, I did the Wynwood Grand eligibility check: ' + summary + '. ' +
        (ok ? 'Looks eligible. Can you help me book a preview slot?' : 'Can you help me check my options?') + ' (Ref: ' + ref + ')';
      const send = box.querySelector('.wg-send');
      send.href = waLink(msg);
      send.onclick = () => track('launch_eligibility');
      elig.hidden = true; box.hidden = false;
      box.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });
    box.querySelector('.wg-again').addEventListener('click', () => { elig.reset(); box.hidden = true; elig.hidden = false; });
  }

  // ---------- preview booking
  const book = document.querySelector('form.wg-book');
  if (book) {
    const err = book.querySelector('.err');
    const done = book.parentElement.querySelector('.done');
    book.addEventListener('submit', (e) => {
      e.preventDefault();
      const v = (n) => (book.elements[n] ? book.elements[n].value.trim() : '');
      const mobile = v('mobile').replace(/\D/g, '').replace(/^65(?=\d{8}$)/, '');
      if (!v('name')) { err.textContent = 'Please tell me your name.'; book.elements.name.focus(); return; }
      if (!/^[89]\d{7}$/.test(mobile)) { err.textContent = 'Please enter a Singapore mobile number (8 digits, starting with 8 or 9).'; book.elements.mobile.focus(); return; }
      err.textContent = '';
      const msg = 'Hi Andik, I\'m ' + v('name') + '. I\'d like to book a ' + PROJECT + ' preview slot.\n' +
        'When: ' + v('when') + '\n' +
        'Living in: ' + v('home') + (v('estate') ? ' in ' + v('estate') : '') + '\n' +
        'My number: ' + mobile.slice(0, 4) + ' ' + mobile.slice(4) + '\n(Ref: ' + ref + ')';
      const url = waLink(msg);
      track('launch_preview');
      book.style.display = 'none';
      if (done) { done.classList.add('show'); done.querySelector('.wg-open').href = url; }
      location.href = url;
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
      const send = box.querySelector('.wg-send');
      send.href = waLink('Hi Andik, I did the ' + PROJECT + ' upgrade check: ' + summary + '. Can you help me plan it and book a preview slot? (Ref: ' + ref + ')');
      send.onclick = () => track('launch_eligibility');
      pc.hidden = true; box.hidden = false;
      box.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });
    box.querySelector('.wg-again').addEventListener('click', () => { pc.reset(); box.hidden = true; pc.hidden = false; });
  }
}
