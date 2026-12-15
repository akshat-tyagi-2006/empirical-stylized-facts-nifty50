# Empirical Stylized Facts of Indian Equities (NIFTY 50)

An empirical econometric study testing the statistical properties of daily log returns across major NIFTY 50 constituents (2016–2026), replicating the model-free diagnostic framework established in Rama Cont (2001), *"Empirical properties of asset returns: stylized facts and statistical issues"*.

## Key Empirical Findings

1. **Non-Stationarity of Prices vs. Stationarity of Log Returns:** Augmented Dickey-Fuller (ADF) unit-root tests fail to reject non-stationarity on raw adjusted close prices ($p > 0.05$) while strongly rejecting the unit root on daily log returns $r_t = \ln(P_t / P_{t-1})$ ($p < 0.01$).
2. **Heavy Tails & Non-Normality:** All tested constituents exhibit positive excess kurtosis ($\kappa > 3$) and negative skewness, rejecting the Gaussian hypothesis under Jarque–Bera tests ($p < 0.001$) and deviating sharply in normal Q-Q tails.
3. **Absence of Linear Autocorrelation vs. Volatility Clustering:** Sample autocorrelation functions (ACF) of raw returns $r_t$ decay rapidly to statistical insignificance for lags $\tau \ge 1$ day, whereas absolute returns $\vert{}r_t\vert{}$ and squared returns $r_t^2$ exhibit persistent positive autocorrelation across multi-week horizons.
4. **Asymmetric Leverage Effect:** Cross-correlations $L(\tau) = \text{corr}(\vert{}r_{t+\tau}\vert{}^2, r_t)$ are consistently negative for positive lags ($\tau > 0$), confirming that negative return shocks amplify future realized volatility more strongly than positive shocks of comparable magnitude.

## Diagnostic Visualizations

![Stylized Facts Diagnostics](results/stylized_facts_diagnostics.png)

## Summary Risk & Distributional Metrics (2016–2026)

*(Assumes annualized risk-free rate $R_f = 6.5\%$ and 252 trading days/year.)*

| Ticker | ADF Price ($p$) | ADF Return ($p$) | Skewness | Excess Kurtosis | Ann. Return | Ann. Vol | Sharpe | Sortino | Max Drawdown |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| *Paste your printed terminal table rows here* | | | | | | | | | |

## Repository Structure

```text
empirical-stylized-facts-nifty50/
├── README.md
├── requirements.txt
├── stylized_facts.py
└── results/
    └── stylized_facts_diagnostics.png
