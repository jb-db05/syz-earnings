"""content.py: all text for the Oracle Q2 FY2027 Earnings update (HTML entities; fill.json is unescaped from it)."""

DOC_TYPE = "Earnings update"
DATE = "15 December 2026"
TITLE = "Oracle Q2 FY2027: capacity arrives early, cash comes later"

QUOTE = ("That completes the final capital raise we outlined at our Investor Day, meaning that we are now fully "
         "funded for our fiscal &rsquo;27 through fiscal 2030 investment cycle, excluding the refinancing of existing debt.")
QUOTE_WHO = "Hilary Maxson, CFO, Q2 FY2027 earnings call, 14 December 2026"

COMPANY_INTRO = ("Oracle sells database software, business applications and cloud infrastructure (OCI) to enterprises "
                 "and AI developers. Cloud was 65% of Q2 FY2027 revenue. Listed on the NYSE, market value about USD 300bn.")

TAKEAWAYS = [
    ("pos", "Beat", "Revenue of USD 22.1bn beat consensus by 3.7%; OCI grew 146% as capacity arrived early."),
    ("neg", "Cash", "Capex of USD 30.8bn ran about 50% above consensus; free cash flow was minus USD 24.4bn."),
    ("neg", "Watch", "Backlog fell USD 26bn to USD 638bn as contracts were removed under new US chip rules."),
    ("neu", "Valuation", "10.1x forward earnings, 35% below the 2005 to 2026 average: funding risk is priced."),
]

KPIS = [
    ("Revenue", "USD 22.1bn", "+3.7% vs. consensus", "pos"),
    ("EPS (adjusted)", "USD 2.04", "+3.3% vs. consensus", "pos"),
    ("OCI revenue", "USD 10.0bn", "About +11% vs. expected", "pos"),
    ("Capex", "USD 30.8bn", "About +50% vs. consensus", "neg"),
]

H_P1 = "The quarter de-risks delivery, not funding"
P1_PARAGRAPH = ("Revenue beat consensus by 3.7% and EPS by 3.3%, and the shares rose about 5% after hours on 14 December "
                "before paring gains, after a 68% fall from the September 2025 peak. The quarter de-risks delivery: "
                "Abilene is complete and most capacity came online six weeks early. It does not yet de-risk cash, with "
                "free cash flow at minus USD 24.4bn.")

C1_TITLE = "ORCL: Q2 FY2027 results vs. consensus"
C1_SUB = ("Surprise vs. consensus, % &middot; operating margin in points, labelled in bp &middot; capex inverted "
          "(negative = above consensus) &middot; OCI vs. about USD 9bn expected")
C1_COMMENT = ("Every line of the income statement beat, led by infrastructure revenue of USD 10.0bn, about 11% above "
              "expectations, and a 42.3% adjusted operating margin. The miss is cash: capex of USD 30.8bn exceeded "
              "consensus by about USD 10.6bn as Abilene spending was pulled forward, which management says leaves Q3 and "
              "Q4 lighter.")

BASE_CASE = ("The case remains constructive and the risk/reward skewed to the upside, but the stock now trades as a "
             "credit story as much as a growth story. We underwrite FY2027 revenue above USD 90bn and EPS of at least "
             "USD 8.10, with free cash flow near minus USD 5bn in the second half and positive from the second half of "
             "FY2028. At 10.1x forward earnings, the market prices funding and execution risk, not demand. The next "
             "test is the Q3 report on 11 March 2027.")

UP_HEAD = "What would strengthen our view"
DOWN_HEAD = "What would change our view"
UPSIDE = ("Shackelford delivering Vera Rubin capacity from January on schedule; second-half free cash flow at or "
          "better than minus USD 5bn; final permits in Wisconsin and New Mexico.")
DOWNSIDE = ("Capex above the USD 90&ndash;95bn range or a new external funding need; further backlog removals under "
            "export rules; a credit rating cut below investment grade.")

P2_TITLE = "Beyond the key takeaways"

H_A1 = "Results: OCI at 146% carried the quarter"
A1_PARAGRAPHS = [
    ("Cloud revenue rose 80% to USD 14.3bn. Infrastructure (OCI) revenue reached USD 10.0bn, up 146% in constant "
     "currency after 121% in Q1 and 93% in Q4 FY2026, as 77 projects in seven countries were delivered and most GPUs "
     "arrived at least six weeks early. Abilene is complete with 455,000 GB200s across 832 megawatts, and 70% of Q2 "
     "capacity came from smaller sites. GPU utilisation stayed at 98%; a Microsoft cluster that was not renewed was "
     "resold at a 12% premium within 6.5 hours. Applications grew 10% to USD 4.3bn and database 24%, with multicloud "
     "database up 208%. Adjusted operating income rose 39% to USD 9.3bn."),
    ("Surprise and reaction are aligned: a 3.7% revenue beat lifted the shares about 5% after hours on 14 December, "
     "before they pared gains. The confirmed drags are cash and backlog: free cash flow of minus USD 24.4bn, capex "
     "about USD 10.6bn above consensus, and RPO down USD 26bn to USD 638bn after contracts were removed under the "
     "Commerce Department&rsquo;s new rule on remote access to advanced chips. Management says the removed value was "
     "fully re-contracted in early December. The most likely reading, in our view, is that investors now price "
     "leverage: Oracle&rsquo;s credit default swaps trade at levels more common among sub-investment-grade issuers."),
]

H_A2 = "Outlook: Q2 is the cash trough, H2 is lighter"
A2_PARAGRAPH = ("Q3 guidance calls for revenue growth of 36&ndash;40% and cloud growth of 75&ndash;81% in US dollars, "
                "with EPS of USD 2.03&ndash;2.11 on about 3.15bn shares. The FY2027 EPS floor "
                "rises to USD 8.10 from USD 8.00; revenue stays at USD 90bn-plus and capex at USD 90&ndash;95bn. Margins dip in Q3 and Q4 as Shackelford ramps. The USD 20bn raise, half equity and "
                "half senior notes, is the last planned: about USD 110bn of outlays are deferred through prepayments, "
                "customer-supplied hardware and vendor financing. Medium-term goals are unchanged: free cash flow above USD 30bn "
                "in FY2029 and revenue above USD 225bn in FY2030.")

H_C2 = "Valuation: 10.1x, the lowest since 2012"
C2_TITLE = "ORCL: share price vs. consensus earnings and valuation"
C2_SUB = ("Weekly, Feb 2005 to 14 Dec 2026 &middot; Bloomberg 12m-forward consensus EPS &middot; 40-week MA &middot; "
          "log scale &middot; last price is the 14 December close, before the release")
C2_COMMENT = ("Price and earnings have decoupled: 12m-forward EPS rose 27% over 12 months to USD 9.74, while the share "
              "price fell 48% to USD 98.60. The forward P/E has fallen to 10.1x from a 42.9x peak in September 2025, "
              "after the OpenAI contract, the lowest level since mid-2012, 35% below the 15.5x average since 2005 and "
              "well under the one-year average of 18.4x. The stock trades 33% below its 40-week moving average of "
              "USD 147. Consensus EPS slipped 0.4% on 15 December, consistent with first cuts for dilution and interest cost.")

SOURCE_LINE = ("Source: Syz Research, Bloomberg, company filings, Oracle Q2 FY2027 earnings call transcript of "
               "14 December 2026, Financial Times of 15 December 2026, analyst research notes of 15 December 2026")

W1, W2 = 74, 94            # PDF chart widths, % of text width
W1_PPTX, W2_PPTX = 66, 88  # PPTX chart widths
