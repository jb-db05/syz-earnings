"""Deere Q4 2026: data -> charts. Price: Yahoo Finance weekly closes (DE, NYSE). EPS: trailing 12m diluted EPS
as reported (Yahoo Finance fundamentals; Q4 FY26 from the 25 Nov 2026 call), stepped in four weeks after quarter end.
No Bloomberg export was provided, so Chart 2 uses trailing reported EPS instead of consensus 12m-forward EPS."""
import json, sys, datetime as dt
import numpy as np, pandas as pd
sys.path.insert(0, "/home/claude")
import syz_charts_trailing as sc   # kit with "trailing 12m" series labels

PARAMS = dict(
    ticker="DE", asof="25 Nov 2026", reaction_pct=None, market_pct=None, reaction_date="25 November 2026",
    eps_steps=[("2023-10-31", 34.63), ("2024-01-31", 34.31), ("2024-04-30", 33.19), ("2024-07-31", 29.32),
               ("2024-10-31", 25.62), ("2025-01-31", 22.58), ("2025-04-30", 20.70), ("2025-07-31", 19.15),
               ("2025-10-31", 18.50), ("2026-01-31", 17.73), ("2026-04-30", 17.65), ("2026-07-31", 17.99),
               ("2026-11-01", 17.95)],
    lag_days=24,
)

def load_yahoo_weekly(path):
    r = json.load(open(path))["chart"]["result"][0]
    q = r["indicators"]["quote"][0]
    df = pd.DataFrame({"date": pd.to_datetime(r["timestamp"], unit="s").normalize(), "price": q["close"]}).dropna()
    df["date"] = df["date"].astype("datetime64[ns]")
    return df.reset_index(drop=True)

def daily(path):
    r = json.load(open(path))["chart"]["result"][0]
    return pd.Series(r["indicators"]["quote"][0]["close"], index=pd.to_datetime(r["timestamp"], unit="s").date)

de_d, spx_d = daily("/home/claude/de_d.json"), daily("/home/claude/spx_d.json")
d25, d24 = dt.date(2026, 11, 25), dt.date(2026, 11, 24)
PARAMS["reaction_pct"] = (de_d[d25] / de_d[d24] - 1) * 100
PARAMS["market_pct"] = (spx_d[d25] / spx_d[d24] - 1) * 100
run_up = (de_d[d24] / de_d[dt.date(2026, 11, 12)] - 1) * 100
spx_run = (spx_d[d24] / spx_d[dt.date(2026, 11, 12)] - 1) * 100

df = load_yahoo_weekly("/home/claude/de_w.json")
df["ma40"] = df["price"].rolling(40).mean()
# last weekly row = week of 23 Nov, close of 25 Nov (Thanksgiving 26 Nov)
steps = pd.DataFrame([(pd.Timestamp(d) + pd.Timedelta(days=PARAMS["lag_days"]), v) for d, v in PARAMS["eps_steps"]],
                     columns=["eff", "eps"]); steps["eff"] = steps["eff"].astype("datetime64[ns]")
steps.loc[steps.index[-1], "eff"] = pd.Timestamp("2026-11-20")   # Q4 FY26 released 25 Nov 2026 (last weekly row, dated 20 Nov, carries the 25 Nov close)
df = pd.merge_asof(df.sort_values("date"), steps, left_on="date", right_on="eff", direction="backward")
df = df[df["eps"].notna()].reset_index(drop=True)
df["pe"] = df["price"] / df["eps"]

# --- numbers for the text
last = df.iloc[-1]
yago = df.iloc[(df["date"] - (last["date"] - pd.Timedelta(days=364))).abs().idxmin()]
peak = df.loc[df["pe"].idxmax()]
low = df.loc[df["pe"].idxmin()]
one_y = df[df["date"] > last["date"] - pd.Timedelta(days=365)]["pe"].mean()
out = dict(window=(str(df["date"].iloc[0].date()), str(last["date"].date())), price=last["price"], eps=last["eps"],
           ma40=last["ma40"], pe=last["pe"], pe_avg=df["pe"].mean(), pe_1y=one_y,
           pe_peak=(peak["pe"], str(peak["date"].date())), pe_low=(low["pe"], str(low["date"].date())),
           price_12m=(last["price"] / yago["price"] - 1) * 100, eps_12m=(last["eps"] / yago["eps"] - 1) * 100,
           price_hi=(df["price"].max(), str(df.loc[df["price"].idxmax(), "date"].date())),
           reaction=PARAMS["reaction_pct"], spx=PARAMS["market_pct"], prev=de_d[d24], close=de_d[d25],
           run_up=run_up, spx_run=spx_run)
# forward reads on the FY27 net income guide (diluted shares = FY26 net income / FY26 diluted EPS)
sh = 4.86e9 / 17.95
for ni in (4.5e9, 4.875e9, 5.25e9):
    out[f"pe_on_{ni/1e9:.3f}"] = last["price"] / (ni / sh)
out["eps_mid"] = 4.875e9 / sh; out["eps_mid_ex_pension"] = (4.875e9 + 0.325e9) / sh
out["pe_mid_ex_pension"] = last["price"] / out["eps_mid_ex_pension"]
out["mcap_bn"] = last["price"] * sh / 1e9
for k, v in out.items(): print(k, v)

# --- charts
sc.setup_fonts()
def dense_ticks(ax, lo, hi, subs=(1, 2, 5)):
    ticks = [m * 10 ** e for e in range(0, 5) for m in (1, 1.5, 2, 3, 4, 5, 6, 7, 8)]
    ticks = [t for t in ticks if lo * 0.93 <= t <= hi * 1.1]
    ax.set_yticks(ticks); ax.set_yticks([], minor=True)
    ax.yaxis.set_major_formatter(sc.mticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
sc._log_ticks = dense_ticks   # short window: denser ladder than the kit's 1-2-5

foot2 = sc.source_line("Yahoo Finance, company filings", PARAMS["asof"], "DE, weekly",
                       "Trailing 12m diluted EPS as reported", "40-week MA", "Log scale",
                       "P/E shaded vs. its 2023-26 average")
c2 = sc.price_eps_pe_chart("/home/claude/de/DE_price_eps_pe.png", df, "DE",
                           "DE: share price vs. trailing earnings and valuation", foot2, ccy="USD",
                           p1_title="Share price and trailing 12m diluted EPS (log scale)", p2_title="Trailing 12m P/E",
                           price_lbl=(10, 8), eps_lbl=(10, -18))
print("chart2", c2)
# relabel legend entries generated by the kit (it says 12m-forward): regenerate via matplotlib text replace is not possible
# after save, so we patch the label strings at source instead (see sed in build step)

labels = ["PPA Q4 26", "SAT Q4 26", "C&F Q4 26", "PPA FY27e", "SAT FY27e", "C&F FY27e"]
vals = [-15, 10, 12, 10, 0, 5]
sc.bar_chart("/home/claude/de/DE_segments.png", labels, vals,
             "DE: segment sales growth, Q4 2026 and FY2027 guide",
             "Net sales, % year on year; FY2027 = midpoint of the company guide",
             sc.source_line("company filings", PARAMS["asof"], "Q4 FY2026 release and call of 25 Nov 2026",
                            "FY27e = guide midpoint (PPA +5% to +15%, SAT about flat, C&F flat to +10%)"),
             colors=[sc.ORANGE, sc.BLUEB, sc.BLUEB, sc.BLUEB, sc.GREY, sc.BLUEB], fmt="{:+.0f}%")
sc.crop_for_pdf("/home/claude/de/DE_price_eps_pe.png", "/home/claude/de/c2_crop.png", "price_eps_pe")
sc.crop_for_pdf("/home/claude/de/DE_segments.png", "/home/claude/de/c1_crop.png", "bar")
json.dump({k: (v if not isinstance(v, (np.floating,)) else float(v)) for k, v in out.items()},
          open("/home/claude/de/numbers.json", "w"), default=float, indent=1)
