# QuantForge

**Quantitative investment research, portfolio intelligence and controlled trading infrastructure.**

QuantForge is an evolving multi-asset platform for retail and professional users. Its goal is to bring market data, quantitative research, machine-learning-assisted analysis, portfolio optimisation, risk management, backtesting and (in later stages) controlled execution into one modular application.

## Current status

This repository is an early research-engine foundation. Existing components include a Binance/CCXT data adapter, SQLite persistence, basic statistical features, moving-average signals and a simple backtester. These components are being audited and refactored; they should not be considered production-ready trading infrastructure.

The v1 delivery plan starts with a working web application, reliable data and portfolio analytics, then reproducible research and paper trading. Live execution is explicitly out of scope for the first release.

## Planned technology

- Frontend: Next.js + TypeScript
- API: Python + FastAPI
- Quantitative research: pandas, NumPy, scikit-learn and XGBoost
- Primary database: PostgreSQL
- Cache and background jobs: Redis and worker process
- Local development: Docker Compose

## Architecture and roadmap

- [Technical architecture](docs/architecture-v1.md)
- [Delivery roadmap](docs/roadmap-v1.md)
- [ADR-001: Platform boundaries and execution safety](docs/adr-001-platform-boundaries.md)

## Safety and research standards

- Machine-learning outputs are estimates, not guarantees.
- Models do not submit orders directly.
- Every proposed order must pass deterministic risk checks.
- Paper trading precedes any consideration of live execution.
- Backtests must account for costs and avoid look-ahead/data leakage.
- Market-data and news integrations must comply with provider licensing.
- Never commit API keys, passwords, tokens or broker credentials.

QuantForge is a software development and research project, not a promise of investment returns or a substitute for regulated financial advice or portfolio management.
