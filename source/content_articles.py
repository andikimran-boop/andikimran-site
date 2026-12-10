# Weekly articles. Newest FIRST. Each entry becomes /guides/<slug> and appears on /guides under "Latest articles".
# Add one dict per article — see ARTICLES.md for the weekly routine and the rules.
#
# dict(
#     slug="how-much-cash-to-upgrade-from-4-room",        # URL: /guides/<slug>
#     published="2026-12-02",                              # YYYY-MM-DD
#     title="How Much Cash Do You Need to Upgrade From a 4-Room HDB?",   # <title>, ~50-60 chars
#     desc="One or two sentences for Google, 140-160 chars.",
#     h1="How much cash do you need to upgrade from a 4-room HDB?",
#     crumb="Cash to upgrade",                             # short breadcrumb label
#     intro="One-sentence lede under the headline.",
#     toc=[("answer", "Short answer"), ("section-id", "Section label")],
#     body="""<div class="answer"><b>Short answer</b>...</div> <h2 id="section-id">...</h2><p>...</p>""",
#     faq=[("Question?", "Answer.")],
#     related=[("g-upgrade", "Upgrading after MOP"), ("calculator", "Loan calculator")],
# )

from content_extra import tl, table

ARTICLES = [
    dict(
        slug="couple-buy-jumbo-flat-2026",
        published="2026-12-10",
        title="Can a Couple Still Buy a Jumbo HDB Flat After 1 Dec 2026?",
        desc="Yes. Jumbo flats converted before 1 Dec 2026 can still be sold to couples and singles. The 5-person rule bites later, when you sell. Here's what changed.",
        h1="Can a couple still buy a jumbo flat after 1 December 2026?",
        crumb="Couples and jumbo flats",
        intro="A couple I'm helping nearly gave up their jumbo flat search after the 1 December headlines. Here's what the new rules really mean for them, and for you.",
        toc=[("answer", "Short answer"), ("story", "The headline that scared them"), ("changed", "What changed on 1 December"),
             ("still-can", "Why a couple can still buy"), ("catch", "The catch: when you sell"), ("before", "Before you commit"), ("help", "Talk it through")],
        body="""<div class="answer" id="answer"><b>Short answer</b>Yes. Jumbo flats converted before 1 December 2026 can still be sold to eligible buyers, couples and singles included, with no family-size rule on that sale. The catch comes later: when you sell, your buyer must meet the new rule. For a jumbo flat of 114 sqm or more, that means a household of at least five related people.</div>
  <h2 id="story">The headline that scared them</h2>
  <p>A couple I'm working with were searching for a jumbo flat. Then on 1 December, the headlines said jumbo flats now need five people. There are only two of them.</p>
  <p>For a moment, it looked like their search was over. Apparently, they still can. The new rules are real, but they don't hit every buyer the same way. Here's how I explained it to them.</p>
  <h2 id="changed">What changed on 1 December</h2>
  <p>A jumbo flat is what HDB calls a converted flat: two adjoining flats combined into one under the Conversion Scheme. From 1 December 2026, HDB tightened who can buy or create one. For new conversions:</p>
  <ul>
    <li><b>114 sqm and above:</b> at least 5 related owners or occupiers.</li>
    <li><b>Under 114 sqm:</b> at least 2 related owners or occupiers.</li>
  </ul>
  <p>"Related" means family: your spouse, children, parents, siblings, and relatives such as grandparents and grandchildren. A single can still qualify by applying together with enough eligible family members. HDB says the aim is to make better use of limited public housing space.</p>
  <p>Most jumbo flats are on the big side. Based on HDB's figures as reported in the news, there are about 2,600 converted flats in Singapore, and more than nine in ten are 114 sqm or larger. So for most jumbo flats, the 5-person rule is the one that matters.</p>
  <h2 id="still-can">Why a couple can still buy one</h2>
  <p>Jumbo flats that were converted before 1 December can still be sold to the existing pool of eligible buyers. That includes couples and singles. There's no family-size rule on that sale.</p>
  <p>So a couple of two can still buy one, as long as you meet the usual HDB resale conditions. Your HDB Flat Eligibility (HFE) letter will confirm that.</p>
  <div class="note"><b>Check the flat, not just the headline:</b> the rule that applies depends on when the flat was converted and when the seller bought it. Before you fall in love with a unit, confirm its status with HDB or the seller's agent.</div>
  <h2 id="catch">The catch: when it's your turn to sell</h2>
  <p>This is the part most people miss. When you sell, your buyer must meet the new rule. For a jumbo flat of 114 sqm and above, that's a household of 5 related people. Under 114 sqm, it's at least 2.</p>
  <p>In plain terms: fewer people can buy from you. For a jumbo flat of 114 sqm or more, couples can't buy from you, and singles can't either unless they bring enough family. Your buyer is most likely a bigger or multi-generation family.</p>
  <p>That doesn't mean don't buy. A jumbo flat can be a wonderful home if the space fits your life. It means you go in with your eyes open, and you think about your exit on day one, not in year ten. A few questions to ask yourselves:</p>
  <ul>
    <li><b>How long do we plan to stay?</b> The longer you stay, the more the space is worth to you, and the less the resale pool matters.</li>
    <li><b>Will our household grow?</b> Kids, or Mak and Abah moving in later, changes how you use the space.</li>
    <li><b>Who is our buyer when we sell?</b> Picture that family of five, and be ready for the sale to take longer.</li>
  </ul>
  <h2 id="before">Before you commit</h2>
  <ul>
    <li>Confirm the flat's size in sqm and when it was converted.</li>
    <li>Get your HFE letter early, so you know you qualify.</li>
    <li>Plan your stay and your exit together, not separately.</li>
    <li>Check the latest Conversion Scheme rules on HDB's website for your own case. Rules can change.</li>
  </ul>
  <p>So yes, you still can. Just remember the 5-person rule when it's your turn to sell. If you know a couple looking at jumbo flats, send this to them.</p>
  <h2 id="help">Talk it through</h2>
  <p>Weighing a jumbo flat against a 5-room or executive flat? My <a href="{{L:g-hdb2hdb}}">HDB to HDB guide</a> walks through the full buying timeline, and my <a href="{{L:safe}}">SAFE check</a> helps you test whether the numbers work before you commit.</p>
  <div class="note"><b>Already own a jumbo flat?</b> Get a free <a href="{{L:salecheck}}">Sale Check</a> on WhatsApp to see what your flat could sell for, who can buy it under the new rules, and the cash you'd keep. No pressure.</div>""",
        faq=[
            ("Can a couple buy a jumbo flat after 1 December 2026?", "Yes, if the flat was converted before 1 December 2026. Those flats can still be sold to eligible buyers, including couples and singles, with no family-size rule on that sale. New conversions from 1 December need at least 5 related owners or occupiers for flats of 114 sqm and above, and at least 2 for smaller ones."),
            ("Can a single buy a jumbo flat?", "A single can still buy a jumbo flat converted before 1 December 2026 on its next resale. For new conversions, and for later resales, a single must apply together with enough eligible family members to meet the household size for that flat."),
            ("Who counts as related for the 5-person rule?", "Family members such as your spouse, children, parents and siblings, plus relatives like grandparents and grandchildren. They can be owners or occupiers."),
            ("Will the new rule affect my jumbo flat's resale?", "Yes. When the next owner sells, their buyer must meet the new household size. For a jumbo flat of 114 sqm or more, that means at least 5 related people, so the pool of possible buyers is smaller. Check HDB's latest Conversion Scheme rules for your own case."),
        ],
        related=[("g-hdb2hdb", "HDB to HDB upgrade timeline"), ("safe", "The SAFE plan"), ("salecheck", "Free Sale Check")],
    ),
    dict(
        slug="how-long-to-sell-hdb-flat",
        published="2026-12-03",
        title="How Long to Sell an HDB Flat? 2026 Timeline for Upgraders",
        desc="Selling an HDB flat takes about 4 to 6 months: 1 to 3 months to find a buyer, then about 3 months from OTP to completion. Every step, plus how upgraders time it.",
        h1="How long does it take to sell an HDB flat?",
        crumb="How long to sell an HDB flat",
        intro="The step-by-step HDB selling timeline for 2026, and how to time it if you're upgrading to a bigger HDB, condo or new launch.",
        toc=[("answer", "Short answer"), ("timeline", "The timeline at a glance"), ("mop", "Step 1: MOP"),
             ("intent", "Step 2: Intent to Sell"), ("buyer", "Step 3: Finding a buyer"), ("otp", "Step 4: The OTP"),
             ("application", "Step 5: Resale application"), ("completion", "Step 6: Completion"),
             ("upgrade", "Upgrading? Choose your order"), ("help", "Plan your sale")],
        body="""<div class="answer" id="answer"><b>Short answer</b>Selling an HDB flat takes about <strong>4 to 6 months</strong> in total. Expect 1 to 3 months to find a buyer, then about 3 months from granting the Option to Purchase (OTP) to completion. Before you can grant an OTP, you must register an Intent to Sell and wait at least 7 days.</div>
  <p>This is one of the first questions sellers ask me, especially families who are upgrading and need to know when they can move. Here's how the timeline really works, step by step.</p>
  <h2 id="timeline">The HDB selling timeline at a glance</h2>
  """ + tl([
      ("Before you start", "Check your MOP and plan your next home", None, "5 years for most flats, 10 years for Plus and Prime flats.", None),
      ("Day 0, then a 7-day wait", "Register your Intent to Sell", None, "Free on the HDB Flat Portal and valid for 12 months.", None),
      ("1 to 3 months", "Price, list and hold viewings", None, "The stage you control most. Price and presentation decide how long it takes.", None, True),
      ("Up to 21 days", "Grant the OTP", None, "The buyer pays an Option Fee of $1 to $1,000 and has 21 calendar days to exercise.", [("You receive: option fee", False)]),
      ("About 2 to 4 weeks", "Submit the resale application", None, "Both sides submit their parts within 7 calendar days of each other, then HDB reviews.", None),
      ("About 8 weeks after HDB accepts", "Completion", None, "Your loan is paid off, CPF is refunded with interest, you receive the cash balance and hand over the keys.", [("You receive: sale proceeds", False)], True),
  ]) + table(["Stage", "Typical time"], [
      ["Intent to Sell", "At least 7 days before the OTP"],
      ["Finding a buyer", "1 to 3 months"],
      ["OTP period", "Up to 21 days"],
      ["Resale application", "About 2 to 4 weeks"],
      ["Completion", "About 8 weeks after HDB accepts"],
      ["<b>Total</b>", "<b>About 4 to 6 months</b>"],
  ]) + """
  <h2 id="mop">Step 1: Make sure you can sell (MOP)</h2>
  <p>You can only sell after your Minimum Occupation Period (MOP). For most flats it's 5 years. Plus and Prime flats have a 10-year MOP. When you register your Intent to Sell, HDB tells you straight away whether you're eligible.</p>
  <p>This is also the time to plan your next home. If you're upgrading, decide now whether you'll sell first or buy first, because that choice changes your whole timeline.</p>
  <h2 id="intent">Step 2: Register your Intent to Sell (7-day wait)</h2>
  <p>Log in to the HDB Flat Portal with Singpass and register your Intent to Sell. It's free and valid for 12 months. You must wait at least 7 days before you can grant an OTP, so I always get my sellers to register before we start serious marketing. That way you never lose a keen buyer to the waiting period.</p>
  <h2 id="buyer">Step 3: Find a buyer (1 to 3 months)</h2>
  <p>This is the only stage where you really control the time. Four things decide how fast it goes:</p>
  <ul>
    <li><b>Price.</b> Priced in line with recent transactions, most flats get serious offers within weeks. Priced too high, they sit.</li>
    <li><b>Location and the flat itself.</b> Being near the MRT, schools and amenities helps, and so does a good floor or view.</li>
    <li><b>Marketing.</b> Good photos and video, and reaching the right buyers.</li>
    <li><b>Buyer readiness.</b> Buyers who already have their HDB Flat Eligibility (HFE) letter can move fast.</li>
  </ul>
  <div class="note"><b>From our own sales:</b> of the last 10 flats we sold in Tampines and Pasir Ris, most received an OTP within 6 weeks of listing.</div>
  <h2 id="otp">Step 4: Grant the Option to Purchase (up to 21 days)</h2>
  <p>When you agree on a price, you grant the buyer HDB's prescribed OTP. The buyer pays an Option Fee of $1 to $1,000. The OTP lasts 21 calendar days, including weekends and public holidays, and expires at 4pm on the last day. During this time you can't sell to anyone else. The Option Fee and Option Exercise Fee together can't exceed $5,000.</p>
  <h2 id="application">Step 5: Submit the resale application</h2>
  <p>After the buyer exercises the OTP, you both agree when to submit the resale application. Once one side submits, the other must submit within 7 calendar days, or the application is cancelled. Then both parties endorse documents and HDB reviews the case.</p>
  <h2 id="completion">Step 6: Completion (about 8 weeks)</h2>
  <p>Completion is about 8 weeks after HDB accepts the resale application. If you need more time to move out, you can arrange a temporary extension of stay with your buyer, for up to 3 months after completion.</p>
  <h2 id="upgrade">Upgrading to a bigger HDB, condo or new launch? Choose your order</h2>
  <p>For upgraders, the question isn't only how long the sale takes. It's how to avoid two problems: having nowhere to stay, or paying for two homes at once. There are two main routes.</p>
  """ + table(["", "Sell HDB first, then buy", "Buy first, sell HDB later"], [
      ["How it works", "Sell your HDB, bridge with an extension of stay or a short rental, then buy with your CPF refund and cash proceeds", "Buy your next home after MOP, then sell your HDB within 6 months"],
      ["Bigger HDB", "No ABSD", "No ABSD. Sell your current flat within 6 months of completing the new purchase"],
      ["Condo or new launch", "No ABSD if your HDB is sold first", "Married Singaporean couples pay ABSD upfront, then claim it back if the HDB is sold within 6 months (for a new launch, counted from TOP)"],
      ["Good for", "Knowing your exact budget", "Moving only once and locking in the home you want"],
      ["Watch out for", "You may move twice, or miss a launch you like", "You need cash or CPF for two homes, plus ABSD for private, and you sell under a deadline"],
  ]) + """
  <p>Which route fits depends on your cash, CPF, loan eligibility and how much risk you're comfortable with. With every client, we run the move through my <a href="{{L:safe}}">SAFE check</a> first:</p>
  <ul>
    <li><b>S – Sale pays for it:</b> the downpayment and costs come from your sale proceeds and CPF, not your family's savings.</li>
    <li><b>A – Aside first:</b> an emergency fund comes out of the sale before we decide how much home you buy.</li>
    <li><b>F – Four years covered:</b> four years of the new mortgage covered by your CPF and the cash buffer from your sale, not your salary.</li>
    <li><b>E – Even if rates rise:</b> we test your repayments at higher interest rates, so a rate hike is an inconvenience, not a crisis.</li>
  </ul>
  <p>If any one fails, we wait. Not forever, just not yet. It's the same check Mirta and I used before leaving our own 3-room BTO. For the full step-by-step on each route, see my timelines for <a href="{{L:g-hdb2hdb}}">HDB to HDB</a>, <a href="{{L:g-hdb2pvt}}">HDB to private resale</a> and <a href="{{L:g-hdb2nl}}">HDB to new launch</a>.</p>
  <h2 id="help">Plan your sale</h2>
  <p>Rules can change, so check the latest on HDB's and IRAS's websites for your own case before you commit.</p>
  <div class="note"><b>Planning to sell and upgrade?</b> Get a free <a href="{{L:salecheck}}">Sale Check</a> on WhatsApp: what your flat could sell for, how much cash you'd keep after the CPF refund, and a timeline built around your next home.</div>""",
        faq=[
            ("Can I sell my HDB flat after 5 years?", "Yes, once you've met your Minimum Occupation Period (MOP). For most flats the MOP is 5 years. Plus and Prime flats have a 10-year MOP. You can check your exact MOP date when you register an Intent to Sell on the HDB Flat Portal."),
            ("Can I sell my HDB flat without an agent?", "Yes. HDB lets owners sell on their own through the HDB Flat Portal. You handle pricing, listings, viewings, negotiation, the OTP and the resale application yourself. An agent mainly helps with pricing, reaching more buyers, negotiating and timing your sale with your next home. That last part matters most if you're upgrading."),
            ("How long is the HDB Intent to Sell valid?", "12 months. It must still be valid when you grant the OTP and when you submit the resale application. Registering is free, and you must wait at least 7 days after registering before you can grant an OTP."),
            ("How long is an HDB Option to Purchase valid?", "21 calendar days, including weekends and public holidays, expiring at 4pm on the last day. During this time you can't sell to anyone else."),
            ("What happens if I sell my HDB flat after age 55 or 65?", "You can still sell. If you're 55 or older, your CPF housing refund first tops up your Retirement Account to the Full Retirement Sum. Any balance stays in your Ordinary Account, and from 55 you can choose to withdraw it in cash. If you're planning to move to a smaller home, see my <a href=\"{{L:g-rightsize}}\">rightsizing guide</a>."),
        ],
        related=[("g-upgrade", "Upgrading after MOP: sell first or buy first"), ("safe", "The SAFE plan"), ("salecheck", "Free Sale Check")],
    ),
    dict(
        slug="cpf-accrued-interest-never-sell",
        published="2026-12-02",
        title="CPF Accrued Interest: What If I Never Sell My Home?",
        desc="A client paid off his flat fully with CPF and never plans to sell. What accrued interest really means, when you refund it, and the age-55 point to know.",
        h1="CPF accrued interest: what if I never sell my home?",
        crumb="CPF accrued interest",
        intro="A client's flat is fully paid by CPF and he doesn't plan to sell. He asked if the accrued interest should worry him. Here's what I told him.",
        toc=[("answer", "Short answer"), ("what", "What accrued interest is"), ("never-sell", "If you never sell"),
             ("owe", "\"Owe CPF\" is the wrong way to see it"), ("retirement", "Does it affect your retirement?"),
             ("rightsize", "Planning to rightsize?"), ("cash", "Pay the next home with cash"), ("help", "If you're thinking about this")],
        body="""<div class="answer" id="answer"><b>Short answer</b>If you paid for your home with CPF and you don't plan to sell, there's nothing to worry about. The accrued interest keeps growing every year, even after the loan is fully paid. But you only put it back when you sell or transfer the property, and it goes into your own CPF account.</div>
  <p>A client asked me this week: "My flat is fully paid, all by CPF. I don't intend to sell. Will the accrued interest affect my CPF or my retirement?" He'd seen the accrued interest go up on his CPF statement every year, and it worried him. Many people feel the same, so here's what I told him.</p>
  <h2 id="what">What accrued interest actually is</h2>
  <p>When you use CPF to pay for your home, that money leaves your account and stops earning CPF interest. CPF keeps a record of the interest it would have earned if it had stayed in your account. That record is the accrued interest. It's calculated at CPF's interest rates and compounds every year.</p>
  <p>Two things surprise people. First, it keeps running after your loan is fully paid. Fully paid doesn't stop the clock. Second, it compounds, so this year's interest is added on top of last year's. Over 20 or 30 years, the number can get quite big.</p>
  <h2 id="never-sell">If you never sell, what happens?</h2>
  <p>This is what I told my client. You just told me you don't intend to sell, right? Then nothing to worry about.</p>
  <p>The accrued interest is a number on your statement. CPF doesn't deduct it from your account each year, and you don't pay it in cash. You only need to refund the CPF you used, plus accrued interest, when you sell the property or transfer your share to someone else.</p>
  <p>If you pass away still owning the home, CPF's rule is that the CPF used for the property doesn't need to be refunded to your CPF account. The home goes to the other owner or to your estate, depending on how you own it (joint tenancy or tenancy-in-common). If you're not sure which one you have, it's worth checking.</p>
  <h2 id="owe">"Owe CPF" is the wrong way to see it</h2>
  <p>People say "I owe CPF." I say it too sometimes. But the refund goes back into your own CPF account. Below 55, it goes to your Ordinary Account. From 55, it goes to your Retirement Account first, up to your required retirement sum, and the rest to your Ordinary Account. When you sell, you're moving money from the sale back into your own retirement savings.</p>
  <p>The real catch is cash. The more you refund to CPF, the less cash you get in hand from the sale. That's why I always work out the CPF refund before a client sells and buys again. One thing that helps: if you sell at market value and the money isn't enough to cover the loan and the full CPF refund, you don't have to top up the shortfall in cash.</p>
  <h2 id="retirement">Does it affect your retirement?</h2>
  <p>The accrued interest doesn't take anything out of your CPF today. But be honest with yourself: the CPF you used for the house isn't sitting in your account earning interest. Your CPF LIFE payouts later depend on what's actually in your Retirement Account.</p>
  <p>At 55, if your Retirement Account is below the Full Retirement Sum, CPF can count part of what you used for your home towards it. That helps you meet the sum, but it doesn't put more money in your account. If you want to see where you stand, log in to CPF and check your home ownership dashboard and retirement estimates.</p>
  <h2 id="rightsize">Planning to rightsize? Sooner can be better</h2>
  <p>If you're in a 4-room or 5-room flat and already know you want something smaller one day, it may be a good time to sell. Two reasons.</p>
  <p>First, the accrued interest keeps compounding every year. The longer you wait, the more of your sale money goes back to CPF, and the less cash you have in hand.</p>
  <p>Second, age 55. If you sell from 55 onwards, your CPF refund goes into your Retirement Account first, up to the Full Retirement Sum. Only what's left stays in your Ordinary Account for your next home. Money in the Retirement Account is set aside for your monthly payouts, so in a way it's locked. You can't use it for the next flat. CPF does let property owners withdraw Retirement Account savings above the Basic Retirement Sum, with conditions, but that lowers your retirement income. Selling before 55 gives you more room to plan.</p>
  <p>I'm not saying everyone should rush. Sell when your family and your next home are ready. But if you've already decided, waiting usually doesn't help. My <a href="{{L:g-rightsize}}">rightsizing guide</a> goes through the steps.</p>
  <h2 id="cash">Pay for the next home with cash, and let your CPF keep working</h2>
  <p>This is a workaround I share with clients who are downsizing. When you sell, your loan is paid off and your CPF is refunded first. Whatever is left comes to you in cash. If that cash is enough, use it to pay for your next home instead of using CPF again.</p>
  <p>Accrued interest only applies to CPF you use for a property. If you pay with cash, there's no new accrued interest. Your CPF stays in your account, earns CPF interest and keeps building your retirement. Just keep enough cash aside for emergencies, renovation and moving.</p>
  <p>If you're staying put but have spare cash, CPF also lets you make a voluntary housing refund. You put back part of the CPF you used, and it starts earning CPF interest again. If you're below 55, you can't withdraw it in cash until you meet CPF's withdrawal conditions, so keep your emergency cash first.</p>
  <h2 id="help">If you're thinking about this</h2>
  <p>If you're staying put, relax and enjoy your home. If you think you might sell one day, know your numbers early so there are no surprises.</p>
  <div class="note"><b>Know your numbers:</b> get a free <a href="{{L:salecheck}}">Sale Check</a> on WhatsApp to see what your home could sell for and how much cash you'd keep after the CPF refund. No pressure.</div>""",
        faq=[
            ("Does accrued interest stop once my loan is fully paid?", "No. It runs from when you first used CPF for the property until you refund it, even after the loan is paid off."),
            ("Do I have to pay accrued interest in cash?", "No. It's refunded from the sale money when you sell. If you sell at market value and the money isn't enough, you don't top up the shortfall in cash."),
            ("Can I reduce accrued interest without selling?", "Yes, with a voluntary housing refund to your CPF account. Refund only what you can spare."),
            ("What happens to my CPF refund if I sell after 55?", "It goes into your Retirement Account first, up to the Full Retirement Sum. Whatever is left stays in your Ordinary Account, and you can use it for your next home, subject to the housing rules."),
        ],
        related=[("g-rightsize", "Rightsizing your HDB"), ("salecheck", "Free Sale Check"), ("g-upgrade", "Upgrading after MOP")],
    ),
    dict(
        slug="bigger-share-hdb-flat-divorce",
        published="2026-11-25",
        title="Should I Fight for a Bigger Share of Our HDB Flat in a Divorce?",
        desc="A friend wanted 70% of the matrimonial HDB flat. What I told him: how the split is decided, the cost of a long fight, and planning the next home.",
        h1="Should I fight for a bigger share of our HDB flat in a divorce?",
        crumb="Bigger share in a divorce",
        intro="A friend in the middle of a divorce wanted 70% of the matrimonial flat. Here's what I told him.",
        toc=[("answer", "Short answer"), ("why", "Why he wanted 70%"), ("snake", "The snake and the saw"),
             ("instead", "What I suggested instead"), ("next-hdb", "Planning his next HDB"), ("help", "If you're going through this")],
        body="""<div class="answer" id="answer"><b>Short answer</b>You can, but count what the fight costs first. The court doesn't hand anyone 70% by default. It looks at what each of you contributed, in money and in caring for the family, and at the children's needs. In my experience, couples who agree on a fair split and sell together move on sooner, with more of their money and their peace intact.</div>
  <p>A friend called me recently. He and his wife are divorcing, the case is still going, and they're still living under the same roof in their HDB flat. He told me he wanted 70% of the matrimonial home. He felt deeply wronged, and he wanted to fight.</p>
  <p>I'm not a lawyer, and I told him so. But I've seen how property and divorce play out, so I told him what I'd tell anyone in his spot. I've kept him anonymous here, because I know many people are quietly going through the same thing.</p>
  <h2 id="why">Why he wanted 70%</h2>
  <p>He was hurt, and the flat felt like the one thing he could still win. That's very human. When someone feels betrayed, the home stops being a home and becomes a scoreboard.</p>
  <p>But the court doesn't divide matrimonial assets to decide who was hurt more. It looks at what each person put in: money towards the flat, and indirect contributions such as looking after the children and running the household. It also weighs things like the children's needs. Your lawyer can tell you what's realistic for your case.</p>
  <h2 id="snake">The snake and the saw</h2>
  <p>I told him an old story. A snake slid into a carpenter's workshop at night and brushed against a saw. It got a small cut. Angry, it bit the saw, and cut its own mouth. Now furious, it wrapped itself around the saw and squeezed with all its strength to crush it. By morning the saw was fine. The snake was dead.</p>
  <p>Sometimes the fight hurts you more than the other person. Every extra month in court means more legal fees, more stress at home and more time you can't plan your life. Some divorces I've seen dragged on for two to three years. The saw doesn't feel anything. You do.</p>
  <h2 id="instead">What I suggested instead</h2>
  <ul>
    <li><b>Try to agree on 50/50 if you can.</b> A fair split you both accept now beats a bigger number you may or may not win years later, after the fees.</li>
    <li><b>Sell quickly once you agree.</b> They're still living together, and every day under the same roof hurts. A quick, clean sale lets both of them go their separate ways.</li>
    <li><b>Plan your next home on the conservative number.</b> Don't build your plans around the share you hope for. If the outcome is better, that's a bonus.</li>
  </ul>
  <h2 id="next-hdb">Planning his next HDB</h2>
  <p>He wants to buy another HDB flat afterwards. Which flat and scheme he can buy depends on HDB's eligibility rules, including who gets care and control of the children and his age. For him, care and control isn't decided yet, so we're keeping his options open.</p>
  <p>One more thing people forget: when the flat is sold, the CPF each of you used goes back to your own CPF account first, with accrued interest. So the cash you split is less than the sale price suggests. Get those numbers worked out before you commit to anything. My <a href="{{L:g-divorce}}">guide to selling your HDB flat during a divorce</a> covers the steps, MOP and documents.</p>
  <h2 id="help">If you're going through this</h2>
  <p>You don't have to work it all out alone. Talk to your lawyer about the split and the timeline. Then talk to an agent about what your flat is worth and what you can realistically afford next.</p>
  <div class="note"><b>A quiet, no-pressure chat:</b> get a free <a href="{{L:salecheck}}">Sale Check</a> on WhatsApp to see what your flat could sell for and the cash you'd keep. Everything stays confidential.</div>""",
        faq=[
            ("Is the matrimonial flat always split 50/50?", "No. The court looks at each person's direct and indirect contributions and other factors, such as the children's needs. Couples can also agree on a split themselves, which the court can record in its order."),
            ("How long does a contested divorce take?", "It varies. In my experience, contested ones can drag on for two to three years."),
            ("Can I buy another HDB flat after my divorce?", "Often yes, but it depends on HDB's eligibility rules, including your age and who has care and control of the children. Check your eligibility with HDB before you plan."),
        ],
        related=[("g-divorce", "Selling your HDB flat during a divorce"), ("salecheck", "Free Sale Check"), ("safe", "The SAFE plan")],
    ),
]
