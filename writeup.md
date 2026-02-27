# Project Write-Up: Insights & Strategies

## [cite_start]Methodology [cite: 60]
[cite_start]The objective of this analysis is to uncover patterns between market sentiment and trader performance[cite: 10, 11]. [cite_start]The raw Hyperliquid execution data and daily Bitcoin Fear/Greed index data were cleaned and merged on a standardized daily timestamp[cite: 27]. 

Since the original dataset lacked a specific leverage column, "Trade Volume" (`Size USD`) was engineered as a proxy metric to segment traders into High Volume and Low Volume groups. [cite_start]Key daily metrics were aggregated per trader, including Daily PnL, Win Rate, Average Trade Size, Trade Frequency, and Long/Short Ratio[cite: 28, 29, 30, 31, 32, 33]. Furthermore, K-Means clustering was applied to group traders into distinct behavioral archetypes, and a Random Forest Classifier was built to predict next-day profitability based on today's trading habits.

## [cite_start]Key Insights [cite: 61]
[cite_start]Based on the aggregated data and visualizations [cite: 43][cite_start], three distinct patterns emerged regarding trader behavior and performance[cite: 37, 38, 39]:

1. **Sentiment Drives PnL Volatility:** The `pnl_by_sentiment.png` chart reveals that overall platform profitability and average daily PnL experience wider spreads during "Greed" days. Traders take on more risk, leading to higher peaks but also catastrophic individual drawdowns. "Fear" days show compressed PnL distributions, indicating defensive trading.
2. **Behavioral Adaptation in Sizing:** During "Fear" classifications, the average trade size noticeably drops, and the Long/Short ratio compresses, showing a hesitation to enter large directional bets. Conversely, frequent traders maintain their daily trade counts regardless of sentiment, attempting to scalp volatility.
3. **Volume Segments React Differently:** As seen in `segment_analysis.png`, "High Volume" traders suffer the most severe drawdowns during "Fear" days. Their strategies, which likely rely on trend continuation during Greed cycles, fail to adapt quickly when the market sentiment flips, whereas "Low Volume" traders maintain relatively flat, consistent performance across both regimes.

## [cite_start]Strategy Recommendations (Actionable Output) [cite: 45, 62]
[cite_start]Based on the behavioral archetypes and segment vulnerabilities [cite: 50][cite_start], here are two proposed rules of thumb[cite: 45]:

1. **Dynamic Risk Throttling for High-Volume Accounts:** During transition days where sentiment flips to "Fear", implement a strict, automated reduction in maximum allowable position sizes for the High-Volume segment. [cite_start]This limits the severe drawdowns they historically face during these regimes[cite: 46].
2. [cite_start]**Sentiment-Filtered Momentum Strategies:** For the "Consistent Winners" archetype, increase algorithmic trade frequency solely during early "Greed" cycles to capitalize on momentum[cite: 46]. Once sentiment reaches extreme greed or shifts to fear, the strategy should immediately revert to a market-neutral or low-frequency stance to preserve capital.