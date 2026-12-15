import numpy as np
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt
from scipy import stats
from statsmodels.tsa.stattools import adfuller, acf

# 1. Fetch Data
tickers = [
    "RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", "ICICIBANK.NS", "INFY.NS",
    "BHARTIARTL.NS", "ITC.NS", "SBIN.NS", "LT.NS", "HINDUNILVR.NS"
]
prices = yf.download(tickers, start="2016-01-01", end="2026-12-11", auto_adjust=True)["Close"].dropna()

# 2. Compute Simple & Log Returns
simple_returns = prices.pct_change().dropna()
log_returns = np.log(prices / prices.shift(1)).dropna()

# 3. Stylized Facts & Risk Summary Table
summary_rows = []
for col in log_returns.columns:
    r = log_returns[col]
    p = prices[col].dropna()
    
    # Stationarity (ADF p-values)
    adf_price_p = adfuller(p)[1]
    adf_ret_p = adfuller(r)[1]
    
    # Moments & Jarque-Bera
    skew = stats.skew(r)
    ex_kurt = stats.kurtosis(r)  # Fisher's definition (Normal = 0)
    jb_stat, jb_p = stats.jarque_bera(r)
    
    # Annualized Risk Metrics (assuming Rf = 6.5% for India)
    rf_daily = 0.065 / 252
    ann_ret = r.mean() * 252
    ann_vol = r.std() * np.sqrt(252)
    sharpe = (r.mean() - rf_daily) / r.std() * np.sqrt(252)
    
    downside = r[r < rf_daily] - rf_daily
    sortino = (r.mean() - rf_daily) / np.sqrt((downside ** 2).mean()) * np.sqrt(252)
    
    # Maximum Drawdown
    cum_wealth = (1 + simple_returns[col]).cumprod()
    running_max = cum_wealth.cummax()
    max_dd = ((cum_wealth - running_max) / running_max).min()
    
    summary_rows.append({
        "Ticker": col,
        "ADF_Price_p": round(adf_price_p, 4),
        "ADF_Ret_p": round(adf_ret_p, 4),
        "Skewness": round(skew, 3),
        "Excess_Kurtosis": round(ex_kurt, 2),
        "JB_p": round(jb_p, 4),
        "Ann_Return": round(ann_ret, 4),
        "Ann_Vol": round(ann_vol, 4),
        "Sharpe": round(sharpe, 3),
        "Sortino": round(sortino, 3),
        "Max_Drawdown": round(max_dd, 4)
    })

summary_df = pd.DataFrame(summary_rows).set_index("Ticker")
cols = [
    "ADF_Price_p", "ADF_Ret_p", "Skewness", "Excess_Kurtosis",
    "Ann_Return", "Ann_Vol", "Sharpe", "Sortino", "Max_Drawdown"
]
print(summary_df.sort_values("Sharpe", ascending=False)[cols].to_markdown())

# 4. Verify Volatility Clustering & Leverage Effect on RELIANCE.NS
rel = log_returns["RELIANCE.NS"]
acf_raw = acf(rel, nlags=25)
acf_abs = acf(np.abs(rel), nlags=25)
acf_sq = acf(rel ** 2, nlags=25)

# Leverage Effect: corr(|r_{t+tau}|^2, r_t) for tau = 1..15
leverage = [np.corrcoef(rel.iloc[:-tau], (rel.iloc[tau:] ** 2))[0, 1] for tau in range(1, 16)]

# 5. Diagnostic Plots (Save for GitHub README)
fig, axes = plt.subplots(1, 3, figsize=(16, 4.5))

# Plot A: ACF Comparison
lags = np.arange(1, 26)
axes[0].plot(lags, acf_raw[1:], marker="o", label="Raw Returns r_t")
axes[0].plot(lags, acf_abs[1:], marker="s", label="Abs Returns |r_t|")
axes[0].plot(lags, acf_sq[1:], marker="^", label="Squared Returns r_t^2")
axes[0].axhline(0, color="black", linewidth=0.8)
axes[0].set_title("ACF: Linear vs. Volatility Clustering")
axes[0].set_xlabel("Lag (Days)")
axes[0].legend()

# Plot B: Normal Q-Q Plot (Fat Tails)
stats.probplot(rel, dist="norm", plot=axes[1])
axes[1].set_title("Q-Q Plot vs. Normal (RELIANCE.NS)")

# Plot C: Leverage Effect
axes[2].bar(range(1, 16), leverage, color="crimson")
axes[2].axhline(0, color="black", linewidth=0.8)
axes[2].set_title("Leverage Effect: Corr(r_t, |r_{t+tau}|^2)")
axes[2].set_xlabel("Lag tau (Days)")

plt.tight_layout()
plt.savefig("stylized_facts_diagnostics.png", dpi=300)
plt.show()
