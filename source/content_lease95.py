# Short lease calculator: CPF, loan and EHG pro-rated when the lease can't cover the youngest buyer to age 95.
from content import sale_check_form, CHAT, UPDATED

LEASE95_UPDATED = "8 December 2026"  # change when the rules are re-checked

LEASE95_FAQ = [
    ("How is the pro-ration worked out?",
     "Pro-ration = (remaining lease − 20) ÷ (95 − youngest buyer's age − 20), capped at 100%. "
     "Example: two 25-year-olds buying a flat with 65 years left get 90%, the same figure CPF and MND use in their own examples. Below 20 years of lease, no CPF can be used."),
    ("Does the short lease cut my HDB loan?",
     "HDB pro-rates the 75% loan-to-value limit by the same percentage. If the loan your income allows is already below that cap, it isn't cut. "
     "Enter the amount on your HFE letter and the calculator shows which applies."),
    ("Are my grants pro-rated too?",
     "The Enhanced CPF Housing Grant (EHG) is pro-rated when the lease can't cover the youngest buyer to 95. "
     "HDB and CPF don't say the CPF Housing Grant or the Proximity Housing Grant are pro-rated, so the calculator gives those in full."),
    ("Why will I pay cash in the later years of the loan?",
     "The CPF limit is one total for the downpayment, stamp duty and every monthly instalment. Once it's used up, the full instalment is paid in cash for the rest of the loan, even if you still have CPF savings."),
    ("Does buying with an older family member help?",
     "No. The youngest buyer's age is used. Adding a younger buyer lowers the pro-ration."),
]

LEASE95 = '''<section class="article-head"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{{L:home}}">Home</a> / <a href="{{L:calculator}}">Loan calculator</a> / Short lease</nav>
  <h1>Lease can't cover you to 95? See the cash you'll really need.</h1>
  <p class="lede">When an older flat's remaining lease can't cover the youngest buyer to age 95, your CPF, HDB loan and EHG are all pro-rated. This shows the cash you pay upfront, and the month you start paying instalments in cash.</p>
  <p class="hint" style="margin:14px 0 0">Last updated ''' + LEASE95_UPDATED + ''' · rules checked against HDB, CPF and MAS</p>
</div></section>
<section class="band paper" style="padding-top:40px"><div class="wrap calc">
  <form id="l95" novalidate>
    <fieldset><legend>The property</legend>
      <div class="seg" role="radiogroup" aria-label="Property type">
        <label><input type="radio" name="ptype" value="hdb" checked><span>HDB resale</span></label>
        <label><input type="radio" name="ptype" value="pvt"><span>Private leasehold</span></label>
      </div>
      <div class="row2">
        <div class="field"><label for="l-price">Price</label><div class="money"><input id="l-price" inputmode="numeric" value="430000"></div></div>
        <div class="field"><label for="l-val">Valuation</label><div class="money"><input id="l-val" inputmode="numeric" value="430000"></div></div>
      </div>
      <div class="row2">
        <div class="field"><label for="l-start">Lease start year</label><input id="l-start" inputmode="numeric" value="1980"></div>
        <div class="field"><label for="l-lease">Remaining lease (years)</label><input id="l-lease" inputmode="decimal" value="53"></div>
      </div>
    </fieldset>
    <fieldset><legend>The buyers</legend>
      <div id="l-buyers"></div>
      <button type="button" class="add-buyer" id="l-add">+ Add another buyer</button>
    </fieldset>
    <fieldset><legend>The loan</legend>
      <div class="seg" role="radiogroup" aria-label="Loan type">
        <label><input type="radio" name="lender" value="hdb" checked><span>HDB loan</span></label>
        <label><input type="radio" name="lender" value="bank"><span>Bank loan</span></label>
      </div>
      <div class="field"><label for="l-known">Loan you're eligible for <span class="hint">(from your HFE letter or bank IPA, optional)</span></label><div class="money"><input id="l-known" inputmode="numeric" placeholder="Leave blank to use the maximum"></div></div>
      <div class="row2">
        <div class="field"><label for="l-rate">Interest rate (% a year)</label><input id="l-rate" inputmode="decimal" value="2.6"></div>
        <div class="field"><label for="l-ten">Tenure (years) <span class="hint" id="l-tenhint"></span></label><input id="l-ten" inputmode="numeric" value="25"></div>
      </div>
      <label class="hint" id="l-prw" style="display:flex;gap:8px;align-items:center;margin:-4px 0 16px"><input type="checkbox" id="l-pr" checked style="width:20px;height:20px"> The bank pro-rates its loan for a short lease (most do)</label>
    </fieldset>
    <fieldset id="l-grants"><legend>Grants <span class="hint">(full amounts you qualify for)</span></legend>
      <div class="row2">
        <div class="field"><label for="l-ehg">Enhanced CPF Housing Grant</label><div class="money"><input id="l-ehg" inputmode="numeric" value="0"></div></div>
        <div class="field"><label for="l-chg">CPF Housing Grant</label><div class="money"><input id="l-chg" inputmode="numeric" value="0"></div></div>
      </div>
      <div class="field"><label for="l-phg">Proximity Housing Grant</label><div class="money"><input id="l-phg" inputmode="numeric" value="0"></div></div>
    </fieldset>
  </form>
  <aside class="result" aria-live="polite">
    <h2>Your estimate</h2>
    <p class="big-label">Cash needed upfront</p>
    <p class="big" id="r-cash">–</p>
    <ul class="rows">
      <li><span>Pro-ration</span><b id="r-fac">–</b></li>
      <li><span>CPF you can use in total</span><b id="r-cap">–</b></li>
      <li><span>Loan</span><b id="r-loan">–</b></li>
      <li><span>Monthly instalment</span><b id="r-m">–</b></li>
      <li><span>Total cash over the loan</span><b id="r-total">–</b></li>
      <li><span>Extra cash vs a flat that covers you to 95</span><b id="r-extra">–</b></li>
    </ul>
    <h2 style="margin-top:26px">When you pay cash</h2>
    <ul class="rows" id="r-when"></ul>
    <div id="r-flags"></div>
    <a class="btn primary" id="r-wa" style="width:100%;margin-top:20px" href="{{WA:Hi Andik, I used your short lease calculator and would like you to check my numbers.}}">''' + CHAT + '''Ask Andik to check my numbers</a>
  </aside>
</div>
<div class="wrap">
  <details class="mini" style="margin-top:30px"><summary style="cursor:pointer;font-weight:700">Year by year: paid by CPF vs paid in cash</summary>
    <table class="tbl" style="margin-top:12px"><thead><tr><th>Loan year</th><th class="num">CPF</th><th class="num">Cash</th></tr></thead><tbody id="r-years"></tbody></table>
  </details>
  <div class="disclaimer">
    <b>Important: please read</b>
    <ul>
      <li>Estimates for planning only, not a loan offer or financial advice. HDB, CPF and the banks decide your actual figures. Confirm with your HFE letter, the CPF housing usage calculator and a bank in-principle approval.</li>
      <li>Rules as at ''' + LEASE95_UPDATED + ''': pro-ration = (lease − 20) ÷ (75 − youngest age); CPF limit = lower of price or valuation × pro-ration, covering downpayment, stamp duty and instalments; HDB loan up to 75% × pro-ration, tenure the shortest of 25 years, 65 minus average age, or lease minus 20; bank loan 75% (55% if tenure exceeds 25 years for HDB or 30 for private, or the loan runs past 65) with 5% (10%) minimum cash.</li>
      <li>Only the EHG is treated as pro-rated. Grants are assumed to count within the CPF limit. CPF OA balances are pooled across buyers, and OA interest is ignored.</li>
      <li>Private property: using CPF above the limit may also need the Basic Retirement Sum set aside. Not modelled here.</li>
    </ul>
  </div>
  <div class="prose" style="max-width:860px;margin-top:30px">
    <h2 id="faq">About these numbers</h2>
    [[FAQ]]
  </div>
</div></section>
<section class="band dark"><div class="wrap split">
  <div><h2>Selling your current flat first?</h2><p class="lede">What you keep from the sale decides how much cash you have for the next one. Send your postal code and I'll work it out.</p></div>
  <div>''' + sale_check_form() + '''</div>
</div></section>'''

LEASE95_PAGES = [
    dict(key="lease95", url="/short-lease-calculator", file="short-lease-calculator.html", h1_short="Short lease calculator",
         crumbs=[("calculator", "Loan calculator")],
         title="Short Lease HDB Calculator: CPF, Loan & Grants When Lease Can't Cover Age 95",
         desc="Remaining lease can't cover the youngest buyer to 95? See your pro-rated CPF, HDB loan and EHG, the cash you need upfront, and when instalments switch to cash.",
         faq=LEASE95_FAQ, scripts=["lease95.js"], body=LEASE95),
]
