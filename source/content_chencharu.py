# Chencharu Central Residences landing page (new launch test, Dec 2026).
# Facts: developer pre-launch information as at Dec 2026 (Evia Real Estate, Gamuda Land and Ho Lee Group consortium;
# 875 homes, 11 blocks of 12 storeys, 2 to 5 bedrooms about 527 to 1,389 sqft; integrated bus interchange, hawker centre, retail).
# Rules: IRAS ABSD remission for married couples (sell first home within 6 months of TOP/CSC for uncompleted purchases).
# Prices are not on the page on purpose: they are released at the preview.

from content_wynwood import CHAT, seg, brochure_form

CC_FAQ = [
    ("Is Chencharu Central Residences a condo or an EC?", "It's a private condominium with a 99-year lease, so there's no income ceiling and no 10-year wait before it becomes fully private. It's built by a consortium of Evia Real Estate, Gamuda Land and Ho Lee Group at Chencharu Close, Yishun (District 27)."),
    ("When is the preview and when can I book?", "The preview is targeted for 16 January 2027 and booking for 30 January 2027. The developer can move these dates, so I'll message you if anything changes."),
    ("How much are the units?", "Prices are released at the preview. Get the e-brochure and I'll send you the price list as soon as it's out, together with what your HDB sale could fund."),
    ("Can I keep my HDB while it's built?", "If you're a married couple with at least one Singapore Citizen and you've finished your MOP, yes. You pay ABSD when you buy, then get it refunded if you sell your HDB within 6 months of the project's TOP. We plan the cash for that before you book."),
    ("What's special about this project?", "It's an integrated development: the podium is planned to have an air-conditioned bus interchange, a hawker centre and a retail mall, with Khatib MRT a short walk away. You get HDB-town convenience with private condo living."),
    ("Do I pay you anything?", "No. For new launches the developer pays my commission, so my help costs you nothing, including the planning of your HDB sale timeline."),
    ("Is this the developer's official website?", "No. This page is by Andik Imran of PropNex Realty. It's here to help HDB families decide whether Chencharu Central Residences fits them, and to book a preview with someone who'll do the numbers with them."),
]

CHENCHARU = '''<section class="lp-hero"><img class="lp-hero-bg" src="https://s3.ap-southeast-1.amazonaws.com/propnex-xserver-img/pnimgs/fileservice/origin-file/1013566/admin-property/2610/1013566-admin-property-1793353991-image.jpg" alt="Chencharu Central Residences with its hawker centre and bus interchange podium, artist's impression" fetchpriority="high"><div class="wrap"><div class="lp-hero-copy">
    <p class="kicker">New private condo · Chencharu Close, Yishun</p>
    <h1>Chencharu Central Residences. <em>Condo living, hawker centre downstairs.</em></h1>
    <p class="lede">An integrated condo near Khatib MRT, with a bus interchange, hawker centre and mall planned right below. Get the e-brochure on WhatsApp, then I'll check how ABSD and your HDB sale work for you, so you walk into the showflat knowing your budget.</p>
    <div class="btns">
      <a class="btn primary" href="#book">''' + CHAT + '''Get the e-brochure</a>
    </div>
    <ul class="wg-dates">
      <li><span>Preview (target)</span><b>16 Jan 2027</b></li>
      <li><span>Booking (target)</span><b>30 Jan 2027</b></li>
      <li><span>Homes</span><b>875</b></li>
    </ul>
    <p class="lp-by">With Andik &amp; Mirta, PropNex · 100+ HDB families helped since 2019</p>
  </div></div><p class="lp-ai">Artist's impression</p></section>

<section class="band paper"><div class="wrap">
  <div class="section-head"><h2>Chencharu Central Residences at a glance</h2><p class="lede">One of the first private homes in the new Chencharu estate, built over its transport and food hub.</p></div>
  <div class="grid g4 wg-facts">
    <div class="card"><span>Homes</span><b>875</b><p>11 blocks, up to 12 storeys</p></div>
    <div class="card"><span>Layouts</span><b>2 to 5 bed</b><p>About 527 to 1,389 sqft</p></div>
    <div class="card"><span>Tenure</span><b>99 years</b><p>Private condominium</p></div>
    <div class="card"><span>Location</span><b>D27</b><p>Chencharu Close, near Khatib MRT</p></div>
  </div>
  <div class="grid g3" style="margin-top:18px">
    <div class="card"><h3>Bus interchange downstairs</h3><p>An air-conditioned bus interchange is planned in the podium, with Khatib MRT (North-South Line) a short walk away.</p></div>
    <div class="card"><h3>Hawker centre and mall</h3><p>A hawker centre and retail mall are planned below the homes, so dinner and groceries start at the lift lobby.</p></div>
    <div class="card"><h3>Built by a consortium</h3><p>Evia Real Estate, Gamuda Land and Ho Lee Group won the site from HDB in 2025.</p></div>
  </div>
  <p class="fine" style="margin-top:16px">From the developer's pre-launch information as at December 2026. Unit mix, sizes, facilities and dates may change until the official brochure is out. Get the e-brochure and I'll send you the price list the moment it's out.</p>
</div></section>

<section class="band dark"><div class="wrap">
  <p class="kicker">Condo or EC?</p>
  <div class="section-head"><h2>Why some HDB families pick a private condo</h2><p class="lede">An EC is cheaper to get into. A private condo has fewer rules. Here's the difference that matters for your family.</p></div>
  <div class="grid g3">
    <div class="card"><h3>No income ceiling</h3><p>ECs are capped at $16,000 household income. A private condo has no cap, so a promotion or a second income doesn't rule you out.</p></div>
    <div class="card"><h3>Keep your HDB, with a plan</h3><p>Married Singaporean couples can keep their HDB while the condo is built. ABSD is paid upfront, then refunded if the HDB is sold within 6 months of TOP.</p></div>
    <div class="card"><h3>Fully private from day one</h3><p>No 5-year occupation rule and no 10-year wait to sell to anyone. Your exit options are wider from the start.</p></div>
  </div>
  <h3 style="margin-top:56px">Before you book, I run the SAFE check</h3>
  <div class="safe">
    <div><span class="letter">S</span><h3>Sale pays for it</h3><p>Your HDB sale covers what's due, including the ABSD you'll get back.</p></div>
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
    <h2>Can you keep your HDB while it's built?</h2>
    <p class="lede">Three questions. You'll see how ABSD, your MOP and your current loan affect this purchase.</p>
    <ul class="ticks">
      <li>HDB owners need to finish their MOP first</li>
      <li>Married couples with a Singapore Citizen can get ABSD back</li>
      <li>An outstanding loan lowers how much the bank lends</li>
    </ul>
    <p class="fine">Indicative only. IRAS, HDB and your bank have the final say, and I'll check your case with you before you book.</p>
  </div>
  <div class="check">
    <h3>Upgrade check</h3>
    <form class="pc-check" novalidate>
      <fieldset><legend>Who's buying?</legend>''' + seg("who", [("couple", "Married, at least one Citizen"), ("single", "Single Citizen"), ("pr", "PR or foreigner")]) + '''</fieldset>
      <fieldset><legend>What do you own now?</legend>''' + seg("hdb", [("no", "Nothing"), ("mop", "HDB, MOP done"), ("nomop", "HDB, before MOP"), ("pvt", "Private property")]) + '''</fieldset>
      <fieldset><legend>Is there still a loan on your current home?</legend>''' + seg("loan", [("yes", "Yes"), ("no", "No, or no home")]) + '''</fieldset>
      <p class="err" role="alert"></p>
      <button class="btn primary" type="submit">See my result</button>
    </form>
    <div class="pc-result wg-result" aria-live="polite" hidden>
      <p class="wg-verdict"></p>
      <ul class="wg-notes"></ul>
      <a class="btn primary wg-send" href="#book">''' + CHAT + '''Get the e-brochure</a>
      <button class="wg-again" type="button">Start again</button>
    </div>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <div class="section-head"><h2>Your move, step by step</h2><p class="lede">From the preview to your keys, here's when the money moves and when your HDB comes into it.</p></div>
  <ol class="tl" style="max-width:760px">
    <li class="key"><p class="when">Jan 2027 · Preview</p><h3>See the showflat with your numbers ready</h3><p>Price list, unit shortlist and a SAFE check on your budget, including the ABSD cash.</p></li>
    <li class="key"><p class="when">From 30 Jan 2027 · Booking</p><h3>Book your unit</h3><p>The booking fee and downpayment follow the developer's schedule. If you still own your HDB, ABSD is paid at this stage too.</p></li>
    <li><p class="when">During construction</p><h3>Stay in your HDB</h3><p>Progressive payments start small and rise as the project is built. Your family's routine doesn't change.</p></li>
    <li class="key"><p class="when">At TOP</p><h3>Sell your HDB within 6 months, get your ABSD back</h3><p>We start preparing the sale early, so it completes in time for the refund and you move only once.</p></li>
  </ol>
  <div class="btns"><a class="btn primary" href="#book">''' + CHAT + '''Get the e-brochure</a></div>
</div></section>

<section class="band paper"><div class="wrap">
  <div class="section-head"><h2>Location</h2><p class="lede">Yishun's newest estate, between Khatib and Yishun MRT, with schools close by.</p></div>
  <div class="lp-map"><iframe title="Map of Chencharu Central Residences, Chencharu Close, Yishun" src="https://maps.google.com/maps?q=Chencharu+Close,+Singapore&amp;z=16&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
  <div class="grid g3">
    <div class="card"><h3>Getting around</h3><p>Khatib MRT (North-South Line) is a short walk away, with the planned bus interchange right below. Yishun MRT and Northpoint City are a stop away.</p></div>
    <div class="card"><h3>Schools</h3><p>Peiying Primary is a short walk away, with Naval Base Primary and Secondary, Chung Cheng High (Yishun) and Orchid Park Secondary nearby.</p></div>
    <div class="card"><h3>Daily life</h3><p>The planned hawker centre and mall downstairs, Northpoint City and Wisteria Mall nearby, and Yishun Neighbourhood Park and the reservoirs for weekends.</p></div>
  </div>
  <p class="fine" style="margin-top:16px">Distances vary by block and route. Check school distances on OneMap and the MOE website before you rely on them for registration.</p>
</div></section>

<section class="band"><div class="wrap split">
  <div class="portrait">{{PIC:andik-mirta-park.webp|Andik Imran and Mirta Syazanna}}</div>
  <div>
    <p class="kicker">Why go to the preview with us</p>
    <h2>One plan for your HDB sale and your condo.</h2>
    <p>With a private condo, the order of moves decides how much cash you need. Buy first and you pay ABSD upfront. Sell first and you may need somewhere to stay. Get it wrong and it costs you.</p>
    <p>Mirta and I plan both moves together, in English or Malay. We've helped more than 100 families sell, buy and upgrade since 2019, and we upgraded from a 3-room BTO ourselves.</p>
    <ul class="ticks">
      <li>Price list sent to you the moment it's released</li>
      <li>ABSD, loan and HDB sale worked out before you choose a unit</li>
      <li>We meet you at the showflat and walk you through it</li>
      <li>No fee for you: the developer pays our commission</li>
    </ul>
    <div class="btns"><a class="btn primary" href="#book">''' + CHAT + '''Get the e-brochure</a></div>
  </div>
</div></section>

<section class="band dark" id="book"><div class="wrap split" style="align-items:start">
  <div>
    <h2>Get the Chencharu Central Residences e-brochure</h2>
    <p class="lede">Four quick questions and it comes straight to your WhatsApp.</p>
    <ul class="ticks lp-ticks"><li>Floor plans and unit mix</li><li>Site plan and facilities</li><li>Price list as soon as it's released</li></ul>
  </div>
  ''' + brochure_form("Chencharu Central Residences", "CC", ['2-bedroom', '3-bedroom', '4-bedroom', '5-bedroom', 'Not sure yet'], ['Preview weekend, from 16 Jan', 'A weekday after 16 Jan', 'Before booking day, 30 Jan', 'Brochure first, decide later']) + '''
</div></section>

<section class="band paper"><div class="wrap prose" style="max-width:860px">
  <h2 id="faq">Chencharu Central Residences questions</h2>
  [[FAQ]]
  <p class="fine" style="margin-top:24px">This is not the developer's official website. Project details are from the developer's pre-launch information as at December 2026 and may change; the developer's sales materials and Option to Purchase prevail. ABSD, loan limits and HDB rules are set by IRAS, MAS and HDB, and we check every case against the rules in force at the time. General information only, not financial advice.</p>
</div></section>'''

CHENCHARU_PAGES = [
    dict(key="chencharu", url="/new-launch/chencharu-central-residences", file="new-launch/chencharu-central-residences.html",
         h1_short="Chencharu Central Residences", crumbs=[("newlaunch", "New launch")],
         title="Chencharu Central Residences | E-Brochure, Floor Plans & ABSD Check | Andik Imran",
         desc="Chencharu Central Residences: 875-home integrated condo at Chencharu Close, Yishun, near Khatib MRT. Get the e-brochure on WhatsApp and check ABSD on your upgrade.",
         body=CHENCHARU, faq=CC_FAQ, scripts=["launch.js"], landing=True),
]
