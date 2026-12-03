# Wynwood Grand EC landing page (new launch test, Dec 2026).
# Project facts: developer info as at Dec 2026 (CDL, 430 units, 99-year EC, est. TOP Q1 2030).
# EC rules: HDB InfoWEB (dispose of HDB within 6 months of EC key collection; $16,000 income ceiling).
# Prices are not on the page on purpose: they are released at the preview.

CHAT = '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 11.5a8.4 8.4 0 0 1-12.3 7.5L3 21l2-5.4A8.4 8.4 0 1 1 21 11.5Z"/></svg>'

UNITS = [
    ("3-bedroom Deluxe", "829", "24"),
    ("3-bedroom Premium + Study", "883 – 915", "136"),
    ("4-bedroom Premium", "1,066 – 1,076", "136"),
    ("4-bedroom Premium + Study", "1,163 – 1,173", "112"),
    ("5-bedroom Premium", "1,313", "22"),
]


def unit_rows():
    return "".join('<tr><td>' + t + '</td><td class="num">' + s + '</td><td class="num">' + n + '</td></tr>' for t, s, n in UNITS)


def seg(name, items):
    return '<div class="seg" role="radiogroup">' + "".join(
        '<label><input type="radio" name="' + name + '" value="' + v + '"><span>' + t + '</span></label>' for v, t in items) + '</div>'


WG_FAQ = [
    ("Is Wynwood Grand an EC?", "Yes. Wynwood Grand is a 99-year leasehold executive condominium by City Developments Limited (CDL) at Woodlands Drive 17, District 25, with 430 homes from three to five bedrooms."),
    ("When is the preview and when can I book?", "The preview is scheduled from 11 December 2026 and booking is targeted for 16 January 2027. The developer can move these dates, so I'll message you if anything changes."),
    ("How much are the units?", "Prices are released at the preview. Book a slot or WhatsApp me and I'll send you the price list as soon as it's out, together with what your HDB sale could fund."),
    ("I own an HDB flat. Can I still buy?", "Usually yes, if you've finished your MOP and meet the EC rules. You keep living in your flat while Wynwood Grand is built, then sell it within 6 months of collecting your EC keys. We plan that sale early so you move once."),
    ("What is the income ceiling for an EC?", "$16,000 a month for the household when you buy from the developer. If you're above it, tell me and we'll look at other options together."),
    ("Do I pay you anything?", "No. For new launches the developer pays my commission, so my help costs you nothing, including the planning of your HDB sale timeline."),
    ("Is this the developer's official website?", "No. This page is by Andik Imran of PropNex Realty. It's here to help HDB families decide whether Wynwood Grand fits them, and to book a preview with someone who'll do the numbers with them."),
]

WYNWOOD = '''<section class="hero wg-hero"><div class="wrap hero-grid">
  <div class="hero-copy">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="{{L:home}}">Home</a> / <a href="{{L:newlaunch}}">New launch</a> / Wynwood Grand</nav>
    <p class="kicker">New EC by CDL · Woodlands Drive 17</p>
    <h1>Wynwood Grand EC. <em>Upgrade now, stay in your HDB while it's built.</em></h1>
    <p class="lede">Planning to move from your HDB to Wynwood Grand? Before the preview, I'll check you're eligible, work out what your HDB sale can pay for and book your slot. You walk into the showflat already knowing your budget.</p>
    <div class="btns">
      <a class="btn primary" href="#book">''' + CHAT + '''Book a preview slot</a>
      <a class="btn ghost" href="#eligible">Am I eligible?</a>
    </div>
    <ul class="wg-dates">
      <li><span>Preview</span><b>11 Dec 2026</b></li>
      <li><span>Booking (target)</span><b>16 Jan 2027</b></li>
      <li><span>Est. completion</span><b>2030</b></li>
    </ul>
  </div>
  <div class="door-wrap">
    <div class="door">{{PIC:andik-mirta-hero.webp|Andik Imran and Mirta Syazanna, PropNex}}<p class="ph">Andik &amp; Mirta</p></div>
    <div class="door-tag"><b>100+</b><span>HDB families helped to sell, buy and upgrade</span></div>
  </div>
</div>[[SKYLINE]]</section>

<section class="band paper"><div class="wrap">
  <div class="section-head"><h2>Wynwood Grand at a glance</h2><p class="lede">A 430-home executive condo in Woodlands South, with 3- to 5-bedroom layouts made for growing families.</p></div>
  <div class="grid g4 wg-facts">
    <div class="card"><span>Developer</span><b>CDL</b><p>City Developments Limited</p></div>
    <div class="card"><span>Homes</span><b>430</b><p>3 to 5 bedrooms</p></div>
    <div class="card"><span>Tenure</span><b>99 years</b><p>Executive condominium</p></div>
    <div class="card"><span>Location</span><b>D25</b><p>Woodlands Drive 17, near Woodlands South MRT</p></div>
  </div>
  <div class="split" style="margin-top:48px;align-items:start">
    <div>
      <h3>Unit mix</h3>
      <p>Most homes are 3-bedroom + study and 4-bedroom layouts, the sizes most HDB upgraders are looking for. Prices are released at the preview.</p>
      <a class="btn ghost" href="{{WA:Hi Andik, please send me the Wynwood Grand price list when it's out.}}">Send me the price list</a>
    </div>
    <div>
      <table class="tbl stack"><thead><tr><th>Type</th><th class="num">Size (sqft)</th><th class="num">Homes</th></tr></thead>
      <tbody>''' + unit_rows() + '''</tbody></table>
      <p class="fine">From developer information as at December 2026. Sizes, unit mix and dates may change.</p>
    </div>
  </div>
</div></section>

<section class="band dark"><div class="wrap">
  <p class="kicker">Why an EC suits HDB upgraders</p>
  <div class="section-head"><h2>Book now, keep your home, move once.</h2><p class="lede">An EC is the one upgrade where you don't have to sell first and rent in between.</p></div>
  <div class="grid g3">
    <div class="card"><h3>Stay in your HDB while it's built</h3><p>HDB gives you 6 months from collecting your EC keys to sell your flat. You keep living at home through construction, with no rent and no double move.</p></div>
    <div class="card"><h3>More home for your money</h3><p>ECs are usually priced below private condos nearby, with the same full condo facilities. After 10 years, an EC becomes fully private.</p></div>
    <div class="card"><h3>Grants if it's your first home</h3><p>Eligible first-timer families can get up to $30,000 in CPF housing grants, depending on income. Second-timers pay a resale levy instead, which we plan for upfront.</p></div>
  </div>
  <h3 style="margin-top:56px">Before you book, I run the SAFE check</h3>
  <div class="safe">
    <div><span class="letter">S</span><h3>Sale pays for it</h3><p>Your HDB sale covers what's due at completion, not your savings.</p></div>
    <div><span class="letter">A</span><h3>Aside first</h3><p>An emergency fund is set aside before we pick a unit size.</p></div>
    <div><span class="letter">F</span><h3>Four years covered</h3><p>Four years of the new loan covered by CPF and your sale buffer.</p></div>
    <div><span class="letter">E</span><h3>Even if rates rise</h3><p>Repayments tested at higher rates, so a hike doesn't hurt.</p></div>
  </div>
  <div class="btns"><a class="btn ghost" href="{{L:safe}}">How the SAFE plan works</a><a class="btn ghost" href="{{L:chencharu}}">Compare: Chencharu Central Residences</a></div>
  <p class="fine" style="margin-top:18px">A planning framework, not a guarantee. Your numbers depend on your sale price, loan and CPF.</p>
</div></section>

<section class="band paper" id="eligible"><div class="wrap split" style="align-items:start">
  <div>
    <p class="kicker">Quick check</p>
    <h2>Can you buy Wynwood Grand?</h2>
    <p class="lede">Five questions, about 30 seconds. You'll see right away whether you're likely eligible and what applies to you.</p>
    <ul class="ticks">
      <li>Household income up to $16,000 a month</li>
      <li>At least one Singapore Citizen in the family</li>
      <li>HDB owners must have finished their MOP</li>
      <li>No private property owned or sold in the last 30 months</li>
    </ul>
    <p class="fine">Indicative only. HDB confirms your eligibility when you apply, and I'll check it with you before you book.</p>
  </div>
  <div class="check">
    <h3>EC eligibility check</h3>
    <form class="wg-elig" novalidate>
      <fieldset><legend>Is at least one buyer a Singapore Citizen, with the other a Citizen or PR?</legend>''' + seg("sc", [("yes", "Yes"), ("no", "No")]) + '''</fieldset>
      <fieldset><legend>Is your household income $16,000 a month or less?</legend>''' + seg("inc", [("yes", "Yes"), ("no", "No, above"), ("unsure", "Not sure")]) + '''</fieldset>
      <fieldset><legend>Do you own an HDB flat now?</legend>''' + seg("hdb", [("no", "No"), ("mop", "Yes, MOP done"), ("nomop", "Yes, before MOP")]) + '''</fieldset>
      <fieldset><legend>Have you bought from HDB, an EC from a developer, or a resale flat with a grant before?</legend>''' + seg("sub", [("no", "No, first time"), ("yes", "Yes")]) + '''</fieldset>
      <fieldset><legend>Do you own, or have you sold, private property in the last 30 months?</legend>''' + seg("pvt", [("no", "No"), ("yes", "Yes")]) + '''</fieldset>
      <p class="err" role="alert"></p>
      <button class="btn primary" type="submit">See my result</button>
    </form>
    <div class="wg-result" aria-live="polite" hidden>
      <p class="wg-verdict"></p>
      <ul class="wg-notes"></ul>
      <a class="btn wa wg-send" href="#">''' + CHAT + '''Send my result to Andik</a>
      <button class="wg-again" type="button">Start again</button>
    </div>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <div class="section-head"><h2>Your move, step by step</h2><p class="lede">From the preview to your keys, here's what happens and when your HDB comes into it.</p></div>
  <ol class="tl" style="max-width:760px">
    <li class="key"><p class="when">Dec 2026 · Preview</p><h3>See the showflat with your numbers ready</h3><p>Price list, unit shortlist and a SAFE check on your budget, before you fall in love with a layout.</p></li>
    <li class="key"><p class="when">From 16 Jan 2027 · Booking</p><h3>Book your unit</h3><p>The booking fee and downpayment follow the developer's schedule. Part can come from CPF; we plan the cash part with you.</p></li>
    <li><p class="when">2027 to 2030 · Construction</p><h3>Stay in your HDB</h3><p>Progressive payments start small and rise as the project is built. Your family's routine doesn't change.</p></li>
    <li class="key"><p class="when">About 2030 · Keys</p><h3>Collect your keys, then sell your HDB</h3><p>You have 6 months from key collection. We start preparing the sale early so your proceeds land when you need them and you move only once.</p></li>
  </ol>
  <p>Every payment, in order: <a href="{{L:g-hdb2nl}}">HDB to new launch timeline</a>.</p>
</div></section>

<section class="band paper"><div class="wrap">
  <div class="section-head"><h2>Location</h2><p class="lede">Woodlands South: quieter streets, good schools and the Thomson-East Coast Line at your doorstep.</p></div>
  <div class="grid g3">
    <div class="card"><h3>Getting around</h3><p>Woodlands South MRT (TEL) is a short walk away. One stop to Woodlands MRT and Causeway Point, with the RTS Link to Johor Bahru at Woodlands North.</p></div>
    <div class="card"><h3>Schools</h3><p>Innova, Woodgrove and Si Ling Primary are nearby, and Singapore Sports School is close by.</p></div>
    <div class="card"><h3>Daily life</h3><p>Vista Point for groceries and food, with Woodlands Health Campus and the Woodlands Regional Centre close by.</p></div>
  </div>
  <p class="fine" style="margin-top:16px">Distances vary by block and route. Check school distances on OneMap and the MOE website before you rely on them for registration.</p>
</div></section>

<section class="band" id="book-intro"><div class="wrap split">
  <div class="portrait">{{PIC:andik-mirta-park.webp|Andik Imran and Mirta Syazanna}}</div>
  <div>
    <p class="kicker">Why go to the preview with us</p>
    <h2>One plan for your HDB sale and your EC.</h2>
    <p>Most upgraders walk into a showflat on their own and sort out the HDB sale later. That's how cash gaps, rushed sales and stretched budgets happen.</p>
    <p>Mirta and I plan both moves together, in English or Malay. We've helped more than 100 families sell, buy and upgrade since 2019, and we upgraded from a 3-room BTO ourselves.</p>
    <ul class="ticks">
      <li>Price list sent to you the moment it's released</li>
      <li>Your HDB sale worked out before you choose a unit</li>
      <li>We meet you at the showflat and walk you through it</li>
      <li>No fee for you: the developer pays our commission</li>
    </ul>
    <div class="btns"><a class="btn ghost" href="{{L:reviews}}">Read client stories</a></div>
  </div>
</div></section>

<section class="band dark" id="book"><div class="wrap split" style="align-items:start">
  <div>
    <h2>Book your Wynwood Grand preview</h2>
    <p class="lede">Tell me when suits you and where you live now. I'll confirm your slot on WhatsApp and send the price list once it's out.</p>
    <p>Prefer to call? <a href="tel:+6587368736">+65 8736 8736</a></p>
  </div>
  <div class="check">
    <h3>Preview booking</h3>
    <form class="wg-book" data-project="Wynwood Grand" data-ref="WG" novalidate>
      <div class="row2">
        <div class="field"><label for="wg-name">Your name</label><input id="wg-name" name="name" autocomplete="given-name" required></div>
        <div class="field"><label for="wg-mobile">WhatsApp number</label><input id="wg-mobile" name="mobile" type="tel" inputmode="tel" autocomplete="tel-national" placeholder="e.g. 9123 4567" required></div>
      </div>
      <div class="field"><label for="wg-when">When would you like to visit?</label>
        <select id="wg-when" name="when">
          <option>Preview weekend (Fri 11 to Sun 13 Dec)</option>
          <option>Weekday after the preview opens</option>
          <option>The following weekend (19 to 20 Dec)</option>
          <option>Send me the price list first</option>
        </select></div>
      <div class="row2">
        <div class="field"><label for="wg-home">Where do you live now?</label>
          <select id="wg-home" name="home">
            <option>3-room HDB</option><option selected>4-room HDB</option><option>5-room HDB</option><option>Executive HDB</option>
            <option>Condo or EC</option><option>Renting</option><option>With parents</option>
          </select></div>
        <div class="field"><label for="wg-estate">Estate <span class="hint">(optional)</span></label><input id="wg-estate" name="estate" placeholder="e.g. Yishun"></div>
      </div>
      <p class="err" role="alert"></p>
      <button class="btn primary" type="submit">''' + CHAT + '''Book my slot on WhatsApp</button>
      <p class="fine">This opens WhatsApp with your details filled in. By sending, you agree that Andik Imran and Mirta Syazanna (PropNex) may contact you on WhatsApp about Wynwood Grand, in line with the PDPA. No cold calls.</p>
    </form>
    <div class="done" aria-live="polite">
      <h3>Almost done!</h3>
      <p>Press send in WhatsApp and I'll confirm your slot. If WhatsApp didn't open, tap below.</p>
      <a class="btn wa wg-open" href="https://wa.me/6587368736">''' + CHAT + '''Open WhatsApp</a>
    </div>
  </div>
</div></section>

<section class="band paper"><div class="wrap prose" style="max-width:860px">
  <h2 id="faq">Wynwood Grand questions</h2>
  [[FAQ]]
  <p class="fine" style="margin-top:24px">This is not the developer's official website. Project details are from developer information as at December 2026 and may change; the developer's sales materials and Option to Purchase prevail. EC eligibility, grants and resale levies are set by HDB and CPF, and we check every case against the rules in force at the time. General information only, not financial advice.</p>
</div></section>'''

WYNWOOD_PAGES = [
    dict(key="wynwood", url="/new-launch/wynwood-grand", file="new-launch/wynwood-grand.html",
         h1_short="Wynwood Grand EC", crumbs=[("newlaunch", "New launch")],
         title="Wynwood Grand EC | Preview 11 Dec, Eligibility & Booking | Andik Imran",
         desc="Wynwood Grand EC by CDL at Woodlands Drive 17: 430 homes, 3 to 5 bedrooms. Check your EC eligibility, plan your HDB sale and book a preview slot.",
         body=WYNWOOD, faq=WG_FAQ, scripts=["launch.js"]),
]
