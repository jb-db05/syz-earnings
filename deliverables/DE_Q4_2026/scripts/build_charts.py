"""Deere Q4 2026: data -> charts. Price: Yahoo Finance weekly closes (DE, NYSE). EPS: trailing 12m diluted EPS
as reported (Yahoo Finance fundamentals; Q4 FY26 from the 25 Nov 2026 call), stepped in four weeks after quarter end.
No Bloomberg export was provided, so Chart 2 uses trailing reported EPS instead of consensus 12m-forward EPS."""
import json, sys, datetime as dt
import numpy as np, pandas as pd
sys.path.insert(0, "/home/claude")
import syz_charts as sc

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

# Bloomberg export (daily, newest first, Date column mixes Excel serials and datetimes) -> weekly (Friday) closes;
# the last week carries the 25 Nov 2026 close (release day; 26 Nov Thanksgiving, no 27 Nov price in the export).
raw = pd.read_excel("/home/claude/de/DE_bloomberg.xlsx")
raw.columns = ["d", "price", "eps", "ma_bbg", "pe"]
raw["date"] = raw["d"].apply(lambda v: pd.Timestamp("1899-12-30") + pd.Timedelta(days=int(v))
                             if isinstance(v, (int, float)) else pd.Timestamp(v))
daily_bbg = raw.sort_values("date").reset_index(drop=True)
eps_pre, eps_post, eps_last = (float(daily_bbg.loc[daily_bbg["date"] == x, "eps"].iloc[0])
                               for x in ("2026-11-24", "2026-11-25", "2026-11-27"))
px = daily_bbg[daily_bbg["price"].notna()]
df = (px.set_index("date")[["price", "eps"]].resample("W-FRI").last().dropna(subset=["price"]).reset_index())
df["ma40"] = df["price"].rolling(40).mean()        # 40-week simple MA on weekly closes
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
out.update(eps_pre=eps_pre, eps_post=eps_post, eps_last=eps_last, eps_cut_day=(eps_post/eps_pre-1)*100,
           eps_cut_total=(eps_last/eps_pre-1)*100, pe_on_eps_last=last["price"]/eps_last, cons_vs_guide_mid=(eps_last/out["eps_mid"]-1)*100,
           above_ma_pct=(last["price"]/last["ma40"]-1)*100, eps_low=(df["eps"].min(), str(df.loc[df["eps"].idxmin(),"date"].date())))
for k, v in out.items(): print(k, v)

# --- charts
sc.setup_fonts()
def dense_ticks(ax, lo, hi, subs=(1, 2, 5)):
    ticks = [m * 10 ** e for e in range(0, 5) for m in (1, 1.5, 2, 3, 4, 5, 6, 7, 8)]
    ticks = [t for t in ticks if lo * 0.93 <= t <= hi * 1.1]
    ax.set_yticks(ticks); ax.set_yticks([], minor=True)
    ax.yaxis.set_major_formatter(sc.mticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
sc._log_ticks = dense_ticks   # short window: denser ladder than the kit's 1-2-5

foot2 = sc.source_line("Bloomberg", PARAMS["asof"], "DE US Equity, weekly", "BEst 12m-forward consensus",
                       "40-week simple MA", "Log scale", "P/E shaded above (orange) / below (blue) its 2021-26 average")
# shorten the x axis: end in Feb 2027 with no 2027 tick (no empty year) without editing the kit
import matplotlib.figure as _mf
_orig_save = _mf.Figure.savefig
def _save_short(self, *a, **k):
    end = sc.mdates.date2num(pd.Timestamp("2027-02-20"))   # just enough room for the end labels
    ticks = [sc.mdates.date2num(pd.Timestamp(f"{y}-01-01")) for y in range(2022, 2027)]
    for ax in self.axes:
        lo, hi = ax.get_xlim()
        if hi > end and lo > 10000:
            ax.set_xlim(lo, end); ax.set_xticks(ticks)
    return _orig_save(self, *a, **k)
_mf.Figure.savefig = _save_short
c2 = sc.price_eps_pe_chart("/home/claude/de/DE_price_eps_pe.png", df, "DE",
                           "DE: share price vs. consensus earnings and valuation", foot2, ccy="USD",
                           price_lbl=(10, 8), eps_lbl=(10, -18))
_mf.Figure.savefig = _orig_save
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
