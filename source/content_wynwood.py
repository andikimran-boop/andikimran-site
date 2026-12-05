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


def brochure_form(project, ref, beds):
    """One question at a time: home type, name, WhatsApp (the WhatChimp bot then asks about a showflat visit). Ends in a WhatsApp to 8736 8736 (WhatChimp)
    and a copy to the Make lead webhook (email alert)."""
    radios = lambda name, items: "".join('<label><input type="radio" name="' + name + '" value="' + v + '"><span>' + v + '</span></label>' for v in items)
    return """<div class="check">
    <form class="lp-steps" data-project='""" + project + """' data-ref='""" + ref + """' novalidate>
      <div class="lp-step" data-step="1">
        <p class="lp-q">What kind of home are you looking for?</p>
        <div class="seg lp-auto">""" + radios("beds", beds) + """</div>
      </div>
      <div class="lp-step" data-step="2" hidden>
        <label class="lp-q" for="lp-name">Great choice. What's your name?</label>
        <div class="field"><input id="lp-name" name="name" autocomplete="given-name" placeholder="e.g. Siti"></div>
      </div>
      <div class="lp-step" data-step="3" hidden>
        <label class="lp-q" for="lp-mobile">Hi <span class="lp-nm"></span>, what's your WhatsApp number? I'll send the e-brochure there.</label>
        <div class="field"><input id="lp-mobile" name="mobile" type="tel" inputmode="tel" autocomplete="tel-national" placeholder="e.g. 9123 4567"></div>
      </div>
      <p class="err" role="alert"></p>
      <div class="lp-nav"><button class="lp-back" type="button" hidden>Back</button><button class="btn primary lp-next" type="submit" hidden>Next</button></div>
      <p class="fine">By sending, you agree that Andik Imran and Mirta Syazanna (PropNex) may contact you on WhatsApp about """ + project + """, in line with the PDPA. No cold calls.</p>
    </form>
    <div class="done" aria-live="polite">
      <h3>Almost done!</h3>
      <p>Press send in WhatsApp and your e-brochure comes right back. If WhatsApp didn't open, tap below.</p>
      <a class="btn wa wg-open" href="https://wa.me/6587368736">Open WhatsApp</a>
    </div>
  </div>"""

WG_FAQ = [
    ("Is Wynwood Grand an EC?", "Yes. Wynwood Grand is a 99-year leasehold executive condominium by City Developments Limited (CDL) at Woodlands Drive 17, District 25, with 430 homes from three to five bedrooms."),
    ("When is the preview and when can I book?", "The showflat opens to the public on 11 December 2026. E-applications run from 11 to 27 December, prices are released on 14 and 15 January 2027, and booking day is 16 January 2027. The developer can move these dates, so I'll message you if anything changes."),
    ("How much are the units?", "Prices are released on 14 and 15 January 2027. Get the e-brochure and I'll send you the price list as soon as it's out, together with what your HDB sale could fund."),
    ("I own an HDB flat. Can I still buy?", "Usually yes, if you've finished your MOP and meet the EC rules. You keep living in your flat while Wynwood Grand is built, then sell it within 6 months of collecting your EC keys. We plan that sale early so you move once."),
    ("What is the income ceiling for an EC?", "$16,000 a month for the household when you buy from the developer. If you're above it, tell me and we'll look at other options together."),
    ("Do I pay you anything?", "No. For new launches the developer pays my commission, so my help costs you nothing, including the planning of your HDB sale timeline."),
    ("Is this the developer's official website?", "No. This page is by Andik Imran of PropNex Realty. It's here to help HDB families decide whether Wynwood Grand fits them, and to book a preview with someone who'll do the numbers with them."),
]

WYNWOOD = '''<section class="lp-hero"><img class="lp-hero-bg" src="https://s3.ap-southeast-1.amazonaws.com/propnex-xserver-img/pnimgs/fileservice/origin-file/1013566/admin-property/2612/1013566-admin-property-1796190758-image2.jpg" alt="Wynwood Grand pool and blocks, artist's impression" fetchpriority="high"><div class="wrap"><div class="lp-hero-copy">
    <p class="kicker">New EC by CDL · Woodlands Drive 17</p>
    <h1>Wynwood Grand EC. <em>Upgrade now, stay in your HDB while it's built.</em></h1>
    <p class="lede">Planning to move from your HDB to Wynwood Grand? Get the e-brochure on WhatsApp, then I'll check you're eligible and work out what your HDB sale can pay for, so you walk into the showflat already knowing your budget.</p>
    <div class="btns">
      <a class="btn primary" href="#book">''' + CHAT + '''Get the e-brochure</a>
    </div>
    <ul class="wg-dates">
      <li><span>Showflat opens</span><b>11 Dec 2026</b></li>
      <li><span>E-application</span><b>11 to 27 Dec</b></li>
      <li><span>Booking day</span><b>16 Jan 2027</b></li>
    </ul>
    <p class="lp-by">With Andik &amp; Mirta, PropNex · 100+ HDB families helped since 2019</p>
  </div></div><p class="lp-ai">Artist's impression</p></section>

<section class="band paper"><div class="wrap">
  <div class="section-head"><h2>Wynwood Grand at a glance</h2><p class="lede">A 430-home executive condo in Woodlands South, with 3- to 5-bedroom layouts made for growing families.</p></div>
  <div class="grid g4 wg-facts">
    <div class="card"><span>Developer</span><b>CDL</b><p>City Developments Limited</p></div>
    <div class="card"><span>Homes</span><b>430</b><p>3 to 5 bedrooms</p></div>
    <div class="card"><span>Tenure</span><b>99 years</b><p>Executive condominium</p></div>
    <div class="card"><span>Location</span><b>D25</b><p>Woodlands Drive 17, near Woodlands South MRT</p></div>
  </div>
  <div class="grid g2 lp-gallery">
    <figure><img src="https://s3.ap-southeast-1.amazonaws.com/propnex-xserver-img/pnimgs/fileservice/origin-file/1013566/admin-property/2612/1013566-admin-property-1796190736-image.jpg" alt="Wynwood Grand arrival drop-off, artist's impression" loading="lazy"><figcaption>Arrival court · artist's impression</figcaption></figure>
    <figure><img src="https://s3.ap-southeast-1.amazonaws.com/propnex-xserver-img/pnimgs/fileservice/origin-file/1013566/admin-property/2612/1013566-admin-property-1796190758-image2.jpg" alt="Wynwood Grand pool deck, artist's impression" loading="lazy"><figcaption>Pool deck · artist's impression</figcaption></figure>
  </div>
  <div class="split" style="margin-top:48px;align-items:start">
    <div>
      <h3>Unit mix</h3>
      <p>Most homes are 3-bedroom + study and 4-bedroom layouts, the sizes most HDB upgraders are looking for. Prices are released on 14 and 15 January 2027. Get the e-brochure and I'll send you the price list the moment it's out.</p>
    </div>
    <div>
      <table class="tbl stack"><thead><tr><th>Type</th><th class="num">Size (sqft)</th><th class="num">Homes</th></tr></thead>
      <tbody>''' + unit_rows() + '''</tbody></table>
      <p class="fine">From developer information as at December 2026. Sizes, unit mix and dates may change.</p>
    </div>
  </div>
</div></section>

<section class="band"><div class="wrap" style="max-width:900px">
  <div class="section-head"><p class="kicker">Video walkthrough</p><h2>Wynwood Grand: the price I'd book at, and when I'd walk away</h2><p class="lede">EC rules for HDB owners, the deferred payment scheme, my price estimates by unit size, and who this project suits. Prices in the video are my estimates; the official price list is released on 14 and 15 January 2027.</p></div>
  [[VIDEO]]
  <div class="btns"><a class="btn primary" href="#book">''' + CHAT + '''Get the e-brochure</a></div>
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
  <div class="btns"><a class="btn primary" href="#book">''' + CHAT + '''Get the e-brochure</a></div>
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
      <a class="btn primary wg-send" href="#book">''' + CHAT + '''Get the e-brochure</a>
      <button class="wg-again" type="button">Start again</button>
    </div>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <div class="section-head"><h2>Your move, step by step</h2><p class="lede">From the preview to your keys, here's what happens and when your HDB comes into it.</p></div>
  <ol class="tl" style="max-width:760px">
    <li class="key"><p class="when">11 to 27 Dec 2026 · Showflat and e-application</p><h3>See the showflat with your numbers ready, then apply</h3><p>Unit shortlist and a SAFE check on your budget, before you fall in love with a layout. Submit your e-application by 27 December.</p></li>
    <li class="key"><p class="when">14 to 16 Jan 2027 · Prices and booking day</p><h3>Book your unit</h3><p>Prices are released on 14 and 15 January, and booking day is 16 January. The booking fee and downpayment follow the developer's schedule. Part can come from CPF; we plan the cash part with you.</p></li>
    <li><p class="when">2027 to 2030 · Construction</p><h3>Stay in your HDB</h3><p>Progressive payments start small and rise as the project is built. Your family's routine doesn't change.</p></li>
    <li class="key"><p class="when">About 2030 · Keys</p><h3>Collect your keys, then sell your HDB</h3><p>You have 6 months from key collection. We start preparing the sale early so your proceeds land when you need them and you move only once.</p></li>
  </ol>
  <div class="btns"><a class="btn primary" href="#book">''' + CHAT + '''Get the e-brochure</a></div>
</div></section>

<section class="band paper"><div class="wrap">
  <div class="section-head"><h2>Location</h2><p class="lede">Woodlands South: quieter streets, good schools and the Thomson-East Coast Line at your doorstep.</p></div>
  <div class="lp-map"><iframe title="Map of Wynwood Grand, 21 Woodlands Drive 17" src="https://maps.google.com/maps?q=21+Woodlands+Drive+17,+Singapore+738940&amp;z=16&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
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
    <div class="btns"><a class="btn primary" href="#book">''' + CHAT + '''Get the e-brochure</a></div>
  </div>
</div></section>

<section class="band dark" id="book"><div class="wrap split" style="align-items:start">
  <div>
    <h2>Get the Wynwood Grand e-brochure</h2>
    <p class="lede">Four quick questions and it comes straight to your WhatsApp.</p>
    <ul class="ticks lp-ticks"><li>Floor plans and unit mix</li><li>Site plan and facilities</li><li>Price list as soon as it's released</li></ul>
  </div>
  ''' + brochure_form("Wynwood Grand", "WG", ['3-bedroom', '4-bedroom', '5-bedroom', 'Not sure yet']) + '''
</div></section>

<section class="band paper"><div class="wrap prose" style="max-width:860px">
  <h2 id="faq">Wynwood Grand questions</h2>
  [[FAQ]]
  <p class="fine" style="margin-top:24px">This is not the developer's official website. Project details are from developer information as at December 2026 and may change; the developer's sales materials and Option to Purchase prevail. EC eligibility, grants and resale levies are set by HDB and CPF, and we check every case against the rules in force at the time. General information only, not financial advice.</p>
</div></section>'''

WYNWOOD_PAGES = [
    dict(key="wynwood", url="/new-launch/wynwood-grand", file="new-launch/wynwood-grand.html",
         h1_short="Wynwood Grand EC", crumbs=[("newlaunch", "New launch")],
         title="Wynwood Grand EC | Showflat 11 Dec, E-Brochure & Floor Plans | Andik Imran",
         desc="Wynwood Grand EC by CDL at Woodlands Drive 17: 430 homes, 3 to 5 bedrooms. Get the e-brochure and floor plans on WhatsApp and check your EC eligibility.",
         body=WYNWOOD, faq=WG_FAQ,
         video=dict(id="EYxHudL7t_Q", duration="PT7M13S", uploaded="2026-12-04T12:00:00+08:00",
                    title="Wynwood Grand EC: The Price I'd Book At (and When I'd Walk Away)",
                    desc="Andik Imran (PropNex) on Wynwood Grand EC in Woodlands: EC rules for HDB owners, the deferred payment scheme, estimated prices for 3- to 5-bedroom units, cash and CPF needed, and who it suits."), scripts=["launch.js"], landing=True),
]
