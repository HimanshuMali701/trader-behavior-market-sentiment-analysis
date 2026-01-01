# Trader Behavior vs Market Sentiment (Fear–Greed)

## Overview
This project analyzes how **Bitcoin market sentiment** influences **trader behavior and performance** using historical trading data from Hyperliquid and the Bitcoin Fear–Greed Index.

## Objective
To explore the relationship between **trader performance** and **market sentiment**, uncover behavioral patterns, and derive insights that can support smarter trading and risk management strategies.

## Datasets
- Bitcoin Fear–Greed Index (daily sentiment classification and index value)
- Historical Trader Execution Data (PnL, trade size, direction, and timestamps)

## Approach
- Cleaned and standardized both datasets
- Merged trader activity with daily sentiment data
- Performed exploratory data analysis across sentiment regimes
- Analyzed profitability, risk, and trading behavior
- Interpreted results with strategy-focused insights

## Key Insights
- Fear periods show higher PnL variability, indicating both risk and opportunity
- Greed and Extreme Greed are associated with higher downside risk
- Increased trading activity does not always lead to higher profitability
- Market sentiment strongly affects trader risk-taking behavior

## Tools
Python, Pandas, NumPy, Matplotlib, Seaborn, Jupyter Notebook

## Conclusion
Market sentiment plays a critical role in shaping trader behavior. Incorporating sentiment-aware risk controls can help improve trading decisions in volatile crypto markets.
