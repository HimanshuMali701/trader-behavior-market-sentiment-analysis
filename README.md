# 📈 Trader Behavior vs Market Sentiment (Fear–Greed Analysis)

🚀 **Live Dashboard:**  
👉 https://trader-behavior-market-sentiment-analysis.streamlit.app/

This project analyzes how **Bitcoin market sentiment influences trader behavior and performance** using historical trading data from Hyperliquid and the Bitcoin Fear–Greed Index.

Overview

This project investigates how Bitcoin market sentiment influences trader behavior and trading performance. By combining the Bitcoin Fear–Greed Index with historical execution data from Hyperliquid, the analysis explores how traders react during different sentiment regimes such as Fear, Extreme Fear, Greed, and Extreme Greed.

The goal is to identify behavioral patterns, profitability trends, and risk dynamics associated with market sentiment and derive insights that could inform smarter trading and risk management strategies.

🎯 Objective

The primary objectives of this project are to:

Analyze how market sentiment correlates with trader performance (PnL)

Understand behavioral changes in trading activity across sentiment regimes

Identify patterns in profitability, volatility, and risk-taking

Provide actionable insights for sentiment-aware trading strategies

📊 Datasets
1️⃣ Bitcoin Fear–Greed Index

Daily sentiment indicator reflecting market psychology.

Features

Date

Fear–Greed Index Value

Sentiment Classification
(Fear, Extreme Fear, Greed, Extreme Greed)

2️⃣ Historical Trader Execution Data (Hyperliquid)

Contains detailed trade-level execution information.

Key fields include:

Account ID

Trading Pair / Coin

Execution Price

Trade Size (Tokens & USD)

Trade Direction (Buy / Sell)

Timestamp

Closed Profit & Loss (PnL)

Fees

Transaction Hash

⚙️ Methodology

The analysis pipeline followed these steps:

1️⃣ Data Cleaning & Preparation

Handled missing values and duplicates

Converted timestamps to consistent datetime format

Standardized column names

Created daily-level features for analysis

2️⃣ Data Integration

Aggregated trader activity at daily account level

Merged trading data with daily Fear–Greed sentiment

3️⃣ Feature Engineering

Key metrics created:

Daily PnL per trader

Win rate

Average trade size

Trade frequency

Long / Short ratio

Volatility indicators

4️⃣ Exploratory Data Analysis

Compared trader performance across sentiment regimes:

Fear vs Greed

Profitability distributions

Trading activity patterns

Risk exposure

5️⃣ Behavioral Segmentation

Traders were categorized into segments such as:

Frequent vs Infrequent Traders

High vs Low Risk Traders

Consistent vs Inconsistent Performers

6️⃣ Clustering Analysis

Applied K-Means clustering to identify behavioral archetypes among traders based on:

Trading frequency

Profitability

Average trade size

🔍 Key Insights
1️⃣ Higher Volatility During Fear Periods

Fear-driven markets show greater PnL dispersion, indicating both higher risk and opportunity.

2️⃣ Greed Periods Increase Downside Risk

Although trading activity increases during Greed regimes, profitability does not always improve, suggesting overconfidence and excessive risk-taking.

3️⃣ Trading More ≠ Trading Better

Higher trade frequency does not necessarily correlate with higher profits, highlighting the importance of strategy quality over activity.

4️⃣ Sentiment Influences Risk Behavior

Market sentiment significantly impacts position sizing, trade frequency, and directional bias.

📊 Visualization & Dashboard

An interactive Streamlit dashboard was developed to explore the results.

Features

Market overview metrics

Sentiment timeline visualization

PnL distribution by sentiment

Trader performance leaderboard

Profit heatmaps

Volatility analysis

Trader clustering visualization

🛠 Tech Stack

Programming Language

Python

Libraries

Pandas

NumPy

Matplotlib

Seaborn

Plotly

Scikit-learn

Streamlit

Tools

Jupyter Notebook

GitHub

Streamlit Dashboard

📁 Project Structure
```
trader-sentiment-analytics-dashboard/

│
├── app.py
├── requirements.txt
├── README.md
├── trader_sentiment_analysis.ipynb
├── fear_greed_index.csv
├── historical_data.csv
├──merged_trader_sentiment_analusis.csv
```
## Confusion Matrix Interpretation

The confusion matrix evaluates how well the model predicts trader behavior.

| | Predicted 0 | Predicted 1 |
|---|---|---|
| Actual 0 | 72 | 105 |
| Actual 1 | 62 | 230 |

### Key Observations

• **True Positives (230)**  
The model correctly identified 230 instances of positive trader behavior.

• **True Negatives (72)**  
The model correctly predicted 72 cases where the trader behavior was negative.

• **False Positives (105)**  
The model predicted positive trader behavior when it was actually negative.

• **False Negatives (62)**  
The model predicted negative behavior when it was actually positive.

### Insight

The model performs **significantly better at predicting Class 1 than Class 0**.  
This may indicate **class imbalance in the dataset**, as Class 1 appears more frequently.

The relatively high number of **false positives (105)** suggests the model sometimes over-predicts positive trader behavior.

Overall, the model demonstrates moderate predictive capability with room for improvement through:

- Feature engineering
- Hyperparameter tuning
- Dataset balancing techniques

🚀 Running the Project
Install dependencies
pip install -r requirements.txt
Run Streamlit dashboard
streamlit run app.py
📈 Potential Applications

This analysis can support:

Sentiment-aware trading strategies

Risk management frameworks

Behavioral finance research

Crypto market analytics platforms

📌 Conclusion

Market sentiment plays a critical role in shaping trader behavior and market outcomes.

Understanding how traders respond during Fear and Greed cycles can help develop more robust, sentiment-aware trading strategies and improve decision-making in highly volatile crypto markets.
