# QuantForge — Delivery Roadmap

## Phase 0 — Repository and security baseline
- Audit all tracked files, dependencies and Git history for credentials.
- Remove secrets from source control and rotate any exposed credentials.
- Establish Python and Node project conventions, formatting, linting and CI.
- Add environment examples containing placeholders only.
- Write architecture and data-provider decisions.

Exit criteria: clean repository, reproducible local setup, tests and CI running.

## Phase 1 — Working application foundation
- FastAPI service with health checks and versioned API.
- Next.js application shell and authenticated workspace.
- PostgreSQL schema, migrations and tenant-aware data access.
- Instrument catalogue and provider-neutral market-data interfaces.
- Keep Binance/CCXT as the first crypto adapter.
- Add seeded demo data clearly labelled as synthetic.

Exit criteria: user can open the application, inspect instruments and retrieve timestamped market data.

## Phase 2 — Portfolio and analytics
- Portfolio creation, positions, cash and transaction ledger.
- Multi-currency valuation and FX conversion.
- Return, volatility, Sharpe/Sortino, drawdown, VaR and CVaR calculations.
- Correlation and concentration analysis.
- Portfolio comparison and export.

Exit criteria: portfolio calculations reconcile against independently tested examples.

## Phase 3 — Research and backtesting
- Rebuild feature pipeline and strategy interface.
- Add benchmark strategies and realistic execution assumptions.
- Include fees, spread, slippage, position sizing and cash constraints.
- Add walk-forward and out-of-sample evaluation.
- Record experiment and data versions.

Exit criteria: reproducible backtests with leakage checks and benchmark comparisons.

## Phase 4 — Machine-learning research
- Establish simple baselines before advanced models.
- Add model training, evaluation, registry and inference interfaces.
- Add regime classification and probabilistic forecasts where justified.
- Monitor drift and model degradation.
- Keep model output separate from trade execution.

Exit criteria: models demonstrate measurable out-of-sample value against baselines, or are not promoted.

## Phase 5 — Paper trading and automated orchestration
- Order manager and broker interface.
- Paper broker with configurable fees, slippage and partial fills.
- Risk gate, limits, reconciliation, audit log and kill switches.
- Scheduled strategy evaluation and proposed portfolio rebalancing.
- Failure injection and operational testing.

Exit criteria: end-to-end paper trading works and risk failures prevent orders.

## Phase 6 — Extensibility and professional workflows
- Plugin registry and documented extension contracts.
- News, macroeconomic and additional market-data providers.
- Team workspaces, roles, exports and reporting.
- Subscription entitlements and usage metering, if commercially required.

Exit criteria: integrations can be added without modifying core portfolio/risk logic.

## Phase 7 — Live execution readiness (separate approval gate)
- Select a regulated and supported broker for each market/jurisdiction.
- Complete legal and regulatory perimeter review.
- Complete security review, operational procedures and incident response.
- Obtain explicit user/account activation and broker authorisation.
- Start with tightly capped exposure and monitored rollout.

Live trading must remain disabled until all readiness criteria are met. No model may bypass risk controls.
