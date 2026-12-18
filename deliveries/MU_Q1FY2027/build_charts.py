"""build_charts.py: Micron Q1 FY2027 charts (Chart 1 surprises vs. consensus, Chart 2 price vs. EPS and P/E)."""
import sys
sys.path.insert(0, "/home/claude")
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from syz_charts import (style_ax, header, NAVY, AXIS_TXT, setup_fonts, load_bloomberg_sheet, price_eps_pe_chart, crop_for_pdf,
                        source_line, BLUEB, ORANGE)

PARAMS = {
    "xlsx": "/root/.claude/uploads/015ea66a-f78f-5253-91c0-18552fcdb878/0b5dc010-MU_us.xlsx",
    "ticker": "MU", "ccy": "USD", "asof": "18 Dec 2026",
    # results after the 17 Dec close; the 18 Dec move is not in the export and could not be fetched
    "reaction_pct": None, "reaction_date": "18 December 2026", "market_pct": None,
    "prerelease_1d_pct": 859.81 / 801.79 - 1, "prerelease_2d_pct": 859.81 / 743.26 - 1,
    # Chart 1: Q1 surprises (Bloomberg) and Q2 guide midpoints vs. consensus (USD 67.5bn, USD 42.41, 87.0%)
    "c1": [("Revenue", 0.023), ("EPS", 0.040), ("Gross margin", None),
           ("Q2 revenue guide", 68.0 / 67.5 - 1), ("Q2 EPS guide", 43.50 / 42.41 - 1), ("Q2 margin guide", "gm2")],
    "gm_pts": 87.0 - 86.27, "gm2_pts": 87.0 - 87.0,
    "pe_clip": 40.0,   # SK hynix rule: P/E above 40x (loss-to-profit transition) blanked and excluded from the average
}


def weekly(d):
    """The MU export is daily with a 200-day MA: keep the last valid day of each week (its own date, so the
    last point is the 14 Dec close) and compute the 40-week simple MA on those weekly closes."""
    d = d.dropna(subset=["price"]).copy()
    w = d.groupby(d["date"].dt.to_period("W-FRI")).last().reset_index(drop=True)
    w["ma40"] = w["price"].rolling(40).mean()
    w.loc[w["eps"] <= 0, "eps"] = np.nan                                   # loss-making weeks: blank on log axis
    w.loc[(w["pe"] <= 0) | (w["pe"] > PARAMS["pe_clip"]), "pe"] = np.nan   # P/E above 40x excluded
    return w


def bar_chart_padded(path, labels, values, lbls, title, subtitle, footnote, ylabel=""):
    """Kit bar_chart with custom value labels and extra room under the lowest bar, so a large negative
    value label does not collide with its category label."""
    vals = np.asarray(values, float)
    colors = [ORANGE if v < 0 else BLUEB for v in vals]
    fig, ax = plt.subplots(figsize=(12.5, 5.0), dpi=200)
    fig.subplots_adjust(top=0.80, bottom=0.16, left=0.07, right=0.96)
    style_ax(ax)
    ax.tick_params(labelsize=12)
    bars = ax.bar(range(len(vals)), vals, color=colors, width=0.62, linewidth=0, zorder=3)
    ax.axhline(0, color=NAVY, linewidth=1.0, zorder=2)
    for b, v, t in zip(bars, vals, lbls):
        ax.annotate(t, (b.get_x() + b.get_width() / 2, v), xytext=(0, 5 if v >= 0 else -17),
                    textcoords="offset points", ha="center", fontsize=12, fontweight="bold", color=NAVY)
    lo, hi = vals.min(), vals.max()
    ax.set_ylim(lo - 0.16 * (hi - lo), hi + 0.14 * (hi - lo))
    ax.set_xticks(range(len(vals))); ax.set_xticklabels(labels, fontsize=12, color=NAVY, fontweight="bold")
    ax.set_ylabel(ylabel, fontsize=10.5, color=AXIS_TXT, fontweight="bold")
    header(fig, title, subtitle, footnote)
    fig.savefig(path, dpi=200, facecolor="white"); plt.close(fig)


def main():
    setup_fonts()
    P = PARAMS
    # ---- Chart 1
    labels = [l for l, _ in P["c1"]]
    pts = lambda v: P["gm_pts"] if v is None else P["gm2_pts"]
    vals = [pts(v) if v is None or v == "gm2" else v * 100 for l, v in P["c1"]]
    lbls = [f"{pts(v)*100:+.0f}bp".replace("+0bp", "0bp") if v is None or v == "gm2" else f"{v*100:+.1f}%"
            for l, v in P["c1"]]
    lbls = [s.replace("-", "−") for s in lbls]
    bar_chart_padded("/home/claude/mu/c1.png", labels, vals, lbls,
              "MU: Q1 FY2027 results and Q2 guide vs. consensus",
              "Surprise vs. consensus, % · gross margin in points, labelled in bp · Q2 guide midpoints",
              source_line("Bloomberg", P["asof"], "Company filings", "Consensus: Bloomberg pre-results",
                          "Q2 consensus: USD 67.5bn revenue, USD 42.41 EPS, 87.0% gross margin"),
              ylabel="Surprise vs. consensus (%)")
    crop_for_pdf("/home/claude/mu/c1.png", "/home/claude/mu/c1_crop.png", "bar")

    # ---- Chart 2
    df = weekly(load_bloomberg_sheet(P["xlsx"]))
    stats = price_eps_pe_chart(
        "/home/claude/mu/c2.png", df, "Micron", "MU: share price vs. consensus earnings and valuation",
        source_line("Bloomberg", P["asof"], "MU US Equity, weekly", "12m-fwd consensus",
                    "40-week MA", "Log scale", "P/E shaded vs. 2022-26 average",
                    "Loss weeks blanked, P/E above 40x excluded"),
        ccy="USD", price_lbl=(10, -22), eps_lbl=(10, 10))
    crop_for_pdf("/home/claude/mu/c2.png", "/home/claude/mu/c2_crop.png", "price_eps_pe")


    last = df.iloc[-1]
    yr = df[df["date"] >= last["date"] - pd.Timedelta(days=365)]
    ago = df[df["date"] <= last["date"] - pd.Timedelta(days=364)].iloc[-1]
    stats.update({
        "window": (str(df["date"].iloc[0].date()), str(last["date"].date())),
        "pe_1y_avg": float(yr["pe"].mean()), "pe_min": float(df["pe"].min()),
        "pe_peak": float(df["pe"].max()), "pe_peak_date": str(df.loc[df["pe"].idxmax(), "date"].date()),
        "price_12m": float(last["price"] / ago["price"] - 1) * 100, "eps_12m": float(last["eps"] / ago["eps"] - 1) * 100,
        "price_peak": float(df["price"].max()), "price_peak_date": str(df.loc[df["price"].idxmax(), "date"].date()),
        "ma_gap": float(last["price"] / last["ma40"] - 1) * 100,
    })
    for k, v in stats.items():
        print(f"{k}: {v}")
    return stats


if __name__ == "__main__":
    main()
