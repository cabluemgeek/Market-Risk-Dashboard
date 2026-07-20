# Institutional Market Risk Dashboard

A simple explanation of what this project does, what each part of the dashboard means, and how to run it — written for someone with no finance or coding background.

---

## What is this, in one sentence?

This tool takes a basket of investments (stocks, bonds, gold, crypto, etc.), pretends we own a small equal slice of each one, and then measures **how risky that combination is** and **how it would have behaved in the past** — including during crashes.

---

## The basics: a few words you'll see everywhere

**Portfolio**
A "portfolio" just means "the collection of assets we own." In this project, our portfolio is made of ~30 different assets — big tech stocks, European companies, bonds, gold, real estate, and crypto — all mixed together.

**Weight**
A "weight" is simply *what percentage of the portfolio is in each asset*. In this project every asset gets an equal slice. If there are 30 assets, each one gets 1/30th (about 3.3%) of the money. So "AAPL weight = 3.3%" just means "3.3% of our total money is invested in Apple."

**Return**
The "return" of an asset on a given day is simply how much its price went up or down that day, expressed as a percentage. If a stock was $100 yesterday and $102 today, its return today is +2%.

**Portfolio return**
Once every asset has a return for the day, we combine them (weighted by how much money is in each one) to get one single number: how much the *whole portfolio* gained or lost that day.

**Volatility**
This measures how much the portfolio's returns bounce around — how "jumpy" or unpredictable it is. A calm, stable investment has low volatility. Crypto has very high volatility. Think of it as a measure of turbulence, not a measure of loss by itself.

**Risk-free rate**
This is the return you could get from a virtually zero-risk investment (like a short-term government bond). We use it as a baseline to judge whether the extra risk we're taking is being rewarded with extra return.

---

## Page-by-page guide to the dashboard

### 1. Portfolio Overview

**What you see:** A line chart with every asset's price history since 2018, and a table listing the weight of each asset.

**How to read it:** Each line is one asset's price over time. Don't worry about the actual price values — different assets have very different price scales (a share of Amazon costs a lot more than a share of an ETF), so this chart is really about *shape*: do the lines go up together, do some crash while others don't, etc.

**The weight table** just confirms that every asset gets the same small slice of the total investment (equal-weighted portfolio).

---

### 2. Performance

**What you see:** A single line showing the "cumulative return" of the whole portfolio — in other words, if you invested $1 on day one, this chart shows what that $1 would be worth every day after, given all the ups and downs combined.

**How to read it:** If the line ends above where it started, the portfolio made money overall. Dips in the line are periods where the portfolio lost value; the depth of the dip shows how bad the loss was at that point.

**Efficient Frontier button:** This is a more advanced concept. When you click it, the tool tests thousands of *different ways* to mix the same 30 assets (different weights instead of equal weights) and plots each mix as a dot: how much risk (X-axis) for how much return (Y-axis). The dots that curve along the top-left edge represent the "best" trade-offs — the most return you can get for a given amount of risk. This is a classic concept in investing called the efficient frontier: it shows there's no free lunch — more return generally requires accepting more risk, except along that top edge, which represents the smartest possible combinations.

---

### 3. Risk Metrics

**What you see:** A table of numbers summarizing how risky and how rewarding the portfolio has been historically.

| Metric | What it means in plain English |
|---|---|
| **Annual Return** | On average, how much the portfolio gains (or loses) per year |
| **Volatility** | How much the portfolio's value swings around, per year — higher = more unpredictable |
| **Sharpe Ratio** | A "value for risk" score. It answers: *for the amount of risk taken, how much extra return did we actually get?* Higher is better. Above 1 is generally considered good, above 2 is very good |
| **Sortino Ratio** | Similar to Sharpe, but only counts the "bad" swings (drops), ignoring upside swings. A more forgiving measure since it doesn't penalize you for gaining money quickly |
| **Max Drawdown** | The single worst peak-to-bottom loss the portfolio has ever experienced. If this says -25%, it means at some point, the portfolio lost a quarter of its value before recovering |
| **VaR 95% / 99%** | "Value at Risk" — see below |
| **Expected Shortfall 95% / 99%** | See below |

---

### 4. Correlation

**What you see:** A grid ("heatmap") where every asset is compared to every other asset, colored from blue to red.

**How to read it:** Each square shows how closely two assets move together.
- **Dark red** = the two assets tend to move up and down together (highly correlated)
- **Dark blue** = the two assets tend to move in opposite directions
- **Pale/white** = little to no relationship

**Why it matters:** This is the heart of diversification. If everything in your portfolio is dark red with everything else, you don't actually have 30 different investments — you effectively have one, because they'll all crash at the same time. Ideally you want a mix of red and blue squares, meaning when some assets fall, others hold up or rise.

---

### 5. VaR Analysis

**What you see:** A slider to pick a "confidence level," two numbers (VaR and Expected Shortfall), and a histogram (bar chart) of daily returns.

**Value at Risk (VaR), explained simply:**
VaR answers the question: *"On a bad day (but not the worst possible day), about how much could I expect to lose?"*

If VaR at 95% confidence shows **-2.3%**, it means: on 95 out of 100 days, the portfolio should NOT lose more than 2.3% in a single day. It does **not** mean the portfolio can never lose more than that — the remaining 5% of days are exactly where things can get worse, which is what the next metric captures.

**Expected Shortfall (also called CVaR), explained simply:**
This picks up where VaR leaves off. It answers: *"On those worst 5% of days — the ones VaR warned us about — how bad does it typically get?"*

Expected Shortfall is always a bigger loss number than VaR, because it's specifically looking at the worst days, not just the threshold. Risk managers care about this number more than VaR because it doesn't ignore the "tail" — the rare-but-severe outcomes.

**The histogram** shows the distribution of all daily returns as a bar chart. Most days cluster near the middle (small gains or losses); the bars trailing off to the far left are the rare, larger loss days.

---

### 6. Stress Testing

**What you see:** A list of scenarios and how the portfolio would have been affected by each one.

**What this is:** Instead of asking "what has happened before," stress testing asks "what if a specific bad scenario happened — how much would we lose?" It includes:
- **Historical replays** (e.g. COVID Crash) — this literally looks at what the portfolio's actual returns were during that real historical period
- **Hypothetical shocks** (e.g. Interest Rate Shock, Inflation Shock, Equity Crash, Crypto Collapse) — these apply an assumed, predefined loss (or gain) to specific asset types and calculate what it would do to the whole portfolio, based on typical historical behavior of those asset classes in that kind of scenario

**Why it matters:** VaR and volatility describe "normal" risk. Stress tests are specifically designed to answer "what happens in the scenarios that break the normal pattern" — because financial crises don't follow the same statistical rules as ordinary days.

---

### 7. Monte Carlo

**What you see:** Sliders to choose a number of simulations and a time horizon (in days), a "Run Simulation" button, and a summary table.

**What this is doing, in plain English:** Instead of relying on just the one path history actually took, this generates thousands of *alternate, randomly generated futures* for the portfolio, based on the statistical pattern (average return and volatility) it has shown historically. Imagine rolling weighted dice thousands of times to simulate "what could plausibly happen next," rather than assuming the future will look exactly like the past.

**The summary table:**
- **Mean/median final value** — the "typical" outcome across all simulated futures
- **5th percentile** — a pessimistic outcome: only 5% of simulated futures did worse than this
- **95th percentile** — an optimistic outcome: only 5% of simulated futures did better than this
- **Worst/best case** — the single most extreme simulated outcome in either direction

**Why it matters:** This gives a *range* of plausible futures rather than a single prediction, which is more honest about how much uncertainty actually exists.

---

## How to run the project (step-by-step)

You only ever need to run **3 commands total**. Everything else is just files sitting on disk waiting to be used.

### First-time setup (only needed once)

1. Open the project folder in VS Code
2. Open a terminal: **Terminal → New Terminal**
3. Make sure you're in the project's root folder (the one containing `data`, `src`, `notebooks`, and either `app.py` or the `app` folder). If needed:
   ```
   cd "C:\Users\hp\Desktop\Projets - github\Market-Risk-Dashboard"
   ```
4. Install the required packages:
   ```
   pip install -r requirements.txt
   ```
5. Download the price data (only needed once, or whenever you want fresher data):
   ```
   python src/data_loader.py
   ```
   This creates/updates `data/prices.csv`.

### Every time you want to view the dashboard

Just run:
```
streamlit run app/app.py
```
(or `streamlit run app.py` if `app.py` lives directly in the root folder)

A browser tab will open automatically showing the dashboard. Use the sidebar on the left to switch between pages. Close the terminal (or press `Ctrl + C` in it) when you're done to stop the dashboard.

---

## A note on limitations (worth knowing, not a technical detail)

- All assets are weighted **equally** here for simplicity — real investment portfolios are usually weighted more carefully based on goals and risk tolerance
- The risk numbers (VaR, volatility, etc.) are based on **historical** data — they assume the future will statistically resemble the past, which isn't always true, especially during crises
- The hypothetical stress scenarios (Inflation Shock, Interest Rate Shock, etc.) use simplified assumed impacts, not a full economic model — they're meant to give a directional sense of vulnerability, not a precise forecast