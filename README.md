<div align="center">
  <img src="assets/logo.svg" width="76" alt="Vesper logo">
  <h1>Vesper</h1>
  <p><b>Simulated brokerage · Hybrid AI research</b></p>
  <p>Python · FastAPI · Next.js · React · PyTorch · Financial NLP</p>
</div>

![Vesper home screen](assets/home.jpg)

## Overview

Vesper is a financial education and research platform combining simulated stock trading, portfolio analytics, time-series forecasting and financial-news sentiment. The updated platform provides a paper account and simulated banking and checkout experience.

## Product highlights

| Feature | Experience |
| --- | --- |
| Market discovery | Compare stocks and ETFs, historical trends and AI research signals. |
| Trading terminal | Interactive price charts and simulated order workflows. |
| AI Signal Lab | Compare time-series signals, financial-news sentiment and fused predictions. |
| Portfolio | Track positions, virtual account equity and transactions. |
| Banking | Explore simulated account onboarding and payment workflows. |

All transactions are virtual. The platform is designed for education and research.

## Engineering

- Next.js and React application with interactive financial charts.
- FastAPI backend and SQLite support for local development.
- Causal time-series feature engineering and hybrid signal fusion.
- Simulated brokerage, account and transaction workflows.

## Selected source code

This portfolio release contains selected modules from the updated stock-trading-platform snapshot in [features.py](source/ai/features.py), [fusion.py](source/ai/fusion.py), [BacktestCurveChart.tsx](source/ui/BacktestCurveChart.tsx), [Sparkline.tsx](source/ui/Sparkline.tsx) and [VesperMark.tsx](source/ui/VesperMark.tsx), including feature engineering, signal fusion and reusable chart components. The full application includes additional services and modules.

## Screenshots

### Market discovery
![Market discovery](assets/markets.jpg)

### Trading terminal
![Trading terminal](assets/trade.jpg)

### AI Signal Lab
![AI Signal Lab](assets/ai-lab.jpg)

### Portfolio
![Portfolio](assets/portfolio.jpg)

### Simulated banking
![Banking](assets/banking.jpg)

### Trade ledger
![Simulated trade ledger](assets/ledger.jpg)
[Full-length AI Lab screenshot](assets/ai-lab-full.jpg)
Screenshots were captured from the updated local app using a simulated account and seeded news alongside available market data.

