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

ARTICLES = [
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
