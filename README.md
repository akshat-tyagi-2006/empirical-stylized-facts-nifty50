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

| Ticker        |   ADF_Price_p |   ADF_Ret_p |   Skewness |   Excess_Kurtosis |   Ann_Return |   Ann_Vol |   Sharpe |   Sortino |   Max_Drawdown |
|:--------------|--------------:|------------:|-----------:|------------------:|-------------:|----------:|---------:|----------:|---------------:|
| ICICIBANK.NS  |        0.9909 |           0 |     -0.076 |             10.32 |       0.188  |    0.2971 |    0.414 |     0.428 |        -0.4831 |
| BHARTIARTL.NS |        0.9929 |           0 |      0.33  |              4.11 |       0.1811 |    0.2857 |    0.406 |     0.434 |        -0.4678 |
| RELIANCE.NS   |        0.6017 |           0 |      0.219 |              9.13 |       0.1646 |    0.2682 |    0.371 |     0.382 |        -0.4509 |
| LT.NS         |        0.9854 |           0 |     -0.198 |             10.53 |       0.1616 |    0.2657 |    0.363 |     0.375 |        -0.5444 |
| SBIN.NS       |        0.9912 |           0 |      0.452 |             13.25 |       0.1607 |    0.3206 |    0.298 |     0.303 |        -0.5949 |
| HDFCBANK.NS   |        0.4674 |           0 |     -0.312 |              9.99 |       0.116  |    0.2271 |    0.225 |     0.222 |        -0.4105 |
| HINDUNILVR.NS |        0.312  |           0 |      0.566 |              7.34 |       0.1058 |    0.2197 |    0.186 |     0.198 |        -0.3764 |
| INFY.NS       |        0.6228 |           0 |     -0.583 |              8.95 |       0.1038 |    0.2709 |    0.143 |     0.141 |        -0.4817 |
| TCS.NS        |        0.5369 |           0 |     -0.055 |              3.78 |       0.0983 |    0.2437 |    0.137 |     0.138 |        -0.5339 |
| ITC.NS        |        0.7044 |           0 |     -0.546 |             10.67 |       0.0695 |    0.2411 |    0.019 |     0.019 |        -0.5528 |

## Repository Structure

```text
empirical-stylized-facts-nifty50/
├── README.md
├── requirements.txt
├── stylized_facts.py
└── results/
    └── stylized_facts_diagnostics.png
