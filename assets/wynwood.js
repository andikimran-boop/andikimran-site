// Wynwood Grand EC page: eligibility check + preview booking (both end in a WhatsApp to 8736 8736).
{
  const WA = '6587368736';
  const waLink = (text) => 'https://wa.me/' + WA + '?text=' + encodeURIComponent(text);

  // Short source tag on every message, so each lead can be counted per channel (Google, Meta, TikTok...).
  const ref = (() => {
    let q = {}; try { q = Object.fromEntries(new URLSearchParams(location.search)); } catch (x) {}
    const r = document.referrer || '';
    if (q.gclid || q.gbraid || q.wbraid) return 'WG-G';
    if (q.fbclid || /facebook|instagram|meta/i.test(q.utm_source || '')) return 'WG-M';
    if (q.ttclid || /tiktok/i.test(q.utm_source || '')) return 'WG-T';
    if (q.utm_source) return 'WG-' + q.utm_source.slice(0, 6).toUpperCase();
    if (/google\./i.test(r)) return 'WG-S';
    if (/facebook\.|instagram\./i.test(r)) return 'WG-M';
    if (/tiktok\./i.test(r)) return 'WG-T';
    return 'WG-D';
  })();
  const track = (method) => { if (window.gtag) { try { window.gtag('event', 'generate_lead', { method }); } catch (x) {} } };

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
      send.onclick = () => track('wynwood_eligibility');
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
      const msg = 'Hi Andik, I\'m ' + v('name') + '. I\'d like to book a Wynwood Grand preview slot.\n' +
        'When: ' + v('when') + '\n' +
        'Living in: ' + v('home') + (v('estate') ? ' in ' + v('estate') : '') + '\n' +
        'My number: ' + mobile.slice(0, 4) + ' ' + mobile.slice(4) + '\n(Ref: ' + ref + ')';
      const url = waLink(msg);
      track('wynwood_preview');
      book.style.display = 'none';
      if (done) { done.classList.add('show'); done.querySelector('.wg-open').href = url; }
      location.href = url;
    });
  }
}
