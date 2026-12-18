"""content.py: all text for the Micron Q1 FY2027 Earnings update (HTML entities; fill.json is unescaped from it)."""

DOC_TYPE = "Earnings update"
DATE = "18 December 2026"
TITLE = "Micron Q1 FY2027: sold out for 2027, priced for a peak"

QUOTE = ("We see &rsquo;27 and &rsquo;28 tighter than even 2026. We do not see when supply catches up with demand "
         "as we look out in the future.")
QUOTE_WHO = "Sanjay Mehrotra, Chairman and CEO, Q1 FY2027 earnings call, 17 December 2026"

COMPANY_INTRO = ("Micron makes memory chips: DRAM, including high-bandwidth memory (HBM) for AI accelerators, and NAND "
                 "flash storage. DRAM was 73% of Q1 FY2027 revenue of USD 63.6bn. Listed on Nasdaq.")

TAKEAWAYS = [
    ("pos", "Beat", "Revenue of USD 63.6bn beat consensus by 2.3% and EPS by 4.0%; gross margin reached 87.0%."),
    ("pos", "Contracts", "HBM is sold out for 2027 and over 80% of FY2027 bit volume is committed."),
    ("neg", "Watch", "NAND bit shipments fall in Q2; Micron expects to grow below the industry in 2027."),
    ("neu", "Valuation", "4.7x forward earnings, 63% below the 12.7x average since 2022: the market prices a peak."),
]

KPIS = [
    ("Revenue", "USD 63.6bn", "+2.3% vs. consensus", "pos"),
    ("EPS (adjusted)", "USD 39.93", "+4.0% vs. consensus", "pos"),
    ("Gross margin", "87.0%", "+73bp vs. consensus", "pos"),
    ("Q2 EPS guide", "USD 43.50", "+2.6% vs. consensus", "pos"),
]

H_P1 = "Visibility extends, the market still prices a peak"
P1_PARAGRAPH = ("Revenue beat consensus by 2.3% and EPS by 4.0%, after the shares had risen 7.1% on 17 December and "
                "16% over three sessions into the release; the US session of 18 December had not opened at the "
                "time of writing. The quarter extends visibility: HBM is sold out for 2027, customer deposits reach "
                "USD 41bn and remaining performance obligations rose USD 22bn to USD 172bn.")

C1_TITLE = "MU: Q1 FY2027 results and Q2 guide vs. consensus"
C1_SUB = "Surprise vs. consensus, % &middot; gross margin in points, labelled in bp &middot; Q2 guide midpoints"
C1_COMMENT = ("Every reported line beat. DRAM revenue rose 17% quarter on quarter and NAND 18%, lifting gross margin "
              "73bp above consensus to 87.0%. The Q2 guide is firmer on earnings than on revenue: the USD 43.50 EPS "
              "midpoint is 2.6% above consensus, revenue only 0.7%, and gross margin is guided flat at about 87%.")

BASE_CASE = ("According to analysts, the case remains constructive: contracted volumes and USD 41bn of deposits give "
             "Micron unusual visibility into 2027. We underwrite Q2 revenue near USD 68bn with gross margin around "
             "87%, a supportive HBM price reset on 1 January and capex discipline, with first-half spending of about "
             "USD 24bn. At 4.7x forward earnings, the market prices a cyclical peak in memory margins rather than a "
             "weaker franchise. The next test is the Q2 report, expected in March 2027, and the durability of HBM pricing.")

UP_HEAD = "What would strengthen our view"
DOWN_HEAD = "What would change our view"
UPSIDE = ("An HBM price reset on 1 January above expectations; HBM4 share gains toward 20%-plus; NAND pricing "
          "stabilising as Q2 bit shipments trough.")
DOWNSIDE = ("Gross margin guided below 85%; wider export restrictions in Southeast Asia; NAND contract prices "
            "following spot prices lower into 2027.")

P2_TITLE = "Beyond the key takeaways"

H_A1 = "Results: DRAM and HBM did the work"
A1_PARAGRAPHS = [
    ("DRAM revenue rose 17% quarter on quarter to USD 46.5bn, 73% of the total, and NAND 18% to USD 16.6bn. Total "
     "revenue rose 366% from USD 13.6bn a year ago, and adjusted EPS reached USD 39.93 against USD 4.66. HBM drove "
     "the mix: volumes and pricing are locked for calendar 2027, HBM4 overtakes HBM3E early in the year, HBM4E is "
     "sampling and the next generation is being co-developed with NVIDIA. Management sizes the HBM market at about "
     "USD 200bn and targets a share above 20% within about eight quarters. The wafer trade ratio for HBM rises from "
     "about 3:1 to above 5:1, tightening conventional DRAM supply."),
    ("Surprise and reaction cannot yet be paired: the shares rose 7.1% on 17 December, before the after-close "
     "release, and 16% over three sessions, so part of the beat was anticipated. The US session of 18 December "
     "had not opened at the time of writing. The confirmed strengths are contractual: more than 80% of FY2027 DRAM and "
     "NAND volume is committed, customer deposits total USD 41bn and take-or-pay agreements rose to 29 from 26. The "
     "most likely reading, in our view, is that the debate shifts from demand to how long memory pricing holds through 2028."),
]

H_A2 = "Outlook: flat margins, NAND the soft spot"
A2_PARAGRAPH = ("Q2 guidance calls for revenue of USD 68.0bn, plus or minus USD 1.5bn, gross margin of about 87%, "
                "operating expenses of about USD 2.39bn and EPS of USD 43.50, plus or minus USD 1.00. NAND is the soft "
                "spot: bit shipments decline in Q2, industry bit growth for 2027 and 2028 is cut to the low-to-mid "
                "20s, Micron grows below it, and Southeast Asia export restrictions cost a single-digit share of "
                "revenue. First-half capex of about USD 24bn is below prior estimates, with the full-year plan "
                "unchanged. Micron bought back USD 19bn of shares from 9 to 17 December; USD 52bn remains authorised.")

H_C2 = "Valuation: 4.7x, 63% below the average"
C2_TITLE = "MU: share price vs. consensus earnings and valuation"
C2_SUB = ("Weekly, Jul 2022 to 17 Dec 2026 &middot; Bloomberg 12m-forward consensus EPS &middot; 40-week MA &middot; "
          "log scale &middot; loss weeks blanked, P/E above 40x excluded &middot; last price is the 17 December "
          "close, before the release")
C2_COMMENT = ("Earnings have outrun the price: 12m-forward EPS rose almost ninefold over 12 months to USD 183.9, while "
              "the shares gained 257% to USD 859.81. The forward P/E of 4.7x sits near its 3.2x trough of 20 November, "
              "63% below the 12.7x average since 2022 and under the one-year average of 7.1x. The shares trade 24% "
              "below the June high and 6% above the 40-week average of USD 814. The short window, which includes "
              "the loss-recovery multiples of 2022 to 2024, flatters the average, but the discount shows investors pricing peak earnings.")

SOURCE_LINE = ("Source: Syz Research, Bloomberg, company filings, Micron Q1 FY2027 earnings call transcript of "
               "17 December 2026, analyst research notes of 17 to 18 December 2026")

W1, W2 = 74, 94            # PDF chart widths, % of text width
W1_PPTX, W2_PPTX = 66, 88  # PPTX chart widths
