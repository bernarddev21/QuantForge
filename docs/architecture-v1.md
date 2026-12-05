# QuantForge v1 — Technical Architecture

## Product definition

QuantForge is a multi-asset quantitative research, portfolio-management and trading platform for retail and professional users. It combines market data, quantitative research, machine-learning-assisted signals, portfolio construction, risk controls, backtesting and order execution.

The platform is decision-support software first. Automated execution is a capability, not an unrestricted model permission.

## Product scope

### Asset classes
- Cryptoassets
- Equities
- Exchange-traded funds
- Government and corporate bonds
- Commodities

Each asset class is accessed through a provider adapter. Provider choice must account for data quality, latency, exchange coverage, commercial licensing and redistribution rights. Binance/CCXT remains the initial crypto adapter; additional licensed market-data and broker providers are selected before their integrations are implemented.

### User groups
- Retail: personal watchlists, portfolios, research, risk explanations and controlled paper trading.
- Professional: multiple portfolios, advanced research, strategy workspaces, audit history, exports and role-based team access.

Tenant isolation and permissions are required from the beginning. Professional features must not expose another tenant's data.

## System components

### 1. Web application
- Next.js, TypeScript and Tailwind CSS.
- Responsive terminal-style interface.
- Portfolio, markets, research, strategies, backtests, risk and execution workspaces.
- API-only access to backend services; no exchange credentials in the browser.

### 2. API and application layer
- Python FastAPI with Pydantic request/response schemas.
- Authentication, tenant context, role-based access and request validation.
- Versioned REST endpoints under `/api/v1`.
- OpenAPI documentation generated from API schemas.

### 3. Data ingestion
- Provider-neutral interfaces for market data, reference data, FX rates, corporate actions and news.
- Canonical instrument identifiers and normalised OHLCV/quote records.
- Store provider, venue, currency, timestamp, timezone, source and data-quality metadata.
- Handle rate limits, retries, pagination, missing observations, duplicate bars and stale data.
- Never treat delayed, indicative or synthetic prices as executable quotes.

### 4. Storage
- PostgreSQL as the primary relational database.
- Time-series partitioning and TimescaleDB may be evaluated when scale justifies it; the initial system must not depend on a proprietary extension.
- Redis for caching, queues and short-lived coordination.
- Object storage for model artefacts, datasets and exported reports.
- SQLite remains useful for local experiments and migration tests, not as the production multi-user database.

Core entities include:
- tenants, users, memberships and roles
- instruments, venues and data providers
- market_bars, quotes, FX_rates and corporate_actions
- portfolios, portfolio_positions and transactions
- features, datasets, models and model_versions
- strategies, strategy_runs and backtest_results
- risk_limits, risk_checks and risk_events
- orders, executions and broker_accounts
- audit_events and plugin_registry

### 5. Quantitative research
- Reusable feature pipelines with point-in-time data handling.
- Baseline statistical models before complex ML.
- Candidate models: regularised regression, Random Forest and XGBoost; sequence models only when justified by evidence.
- Time-series-aware train/validation/test splits and walk-forward evaluation.
- Track model version, feature version, training window, data provenance and metrics.
- Compare every model against simple baselines and relevant benchmarks.
- Prevent look-ahead bias, survivorship bias and leakage.

### 6. Portfolio and risk
- Portfolio construction with configurable constraints.
- Mean-variance optimisation as a research baseline, with robust alternatives evaluated for estimation error.
- Risk analytics: volatility, beta where applicable, Sharpe/Sortino, maximum drawdown, historical and parametric VaR, CVaR, concentration and correlation.
- Currency conversion and instrument-specific trading calendars.
- Risk limits are configured per portfolio/account and checked on every proposed order.

### 7. Strategy and execution
The execution flow is:

`Market data → Features → Model/strategy signal → Target portfolio → Proposed orders → Risk gate → Order manager → Broker adapter`

A model cannot call a broker directly.

Execution modes:
1. Research: no orders.
2. Paper: simulated fills and fees.
3. Live: disabled by default; requires explicit account-level activation, broker authorisation, regulatory review and operational controls.

Mandatory execution safeguards:
- maximum order notional and position size
- maximum portfolio and asset-class exposure
- maximum daily loss and drawdown stop
- allowed instruments and trading hours
- stale-price and abnormal-spread checks
- duplicate-order/idempotency protection
- pre-trade buying-power and cash checks
- order-rate limits, reconciliation and immutable audit events
- account-level kill switch and global emergency stop

A failed, unavailable or stale risk service must fail closed: no order is sent.

### 8. Plugin and integration architecture
Extensions implement documented interfaces and are registered with explicit permissions.

Initial extension types:
- market-data provider
- broker/execution provider
- financial-news provider
- macroeconomic-data provider
- alternative-data provider
- analytics or strategy package

News extension contract:
- fetch articles/events from permitted sources
- retain source, publication time, retrieval time, URL and licensing metadata
- normalise entities and asset references
- optionally calculate sentiment/event classifications
- emit versioned events to research; never submit orders directly

Plugins run with least privilege. Secrets are injected from environment/secret storage, never committed to Git.

## Security, compliance and governance

- Tenant-scoped data access and role-based permissions.
- Encryption in transit and at rest; secure secret storage and rotation.
- Audit logs for authentication, settings, model releases, risk-limit changes and orders.
- Dependency scanning, static checks, tests and backups.
- Data-provider licensing and retention terms reviewed before production use.
- UK regulatory perimeter assessment before offering personal recommendations, discretionary management or execution services to customers. Product marketing must not imply guaranteed returns or proven predictive performance without evidence.

## Initial implementation stack

| Layer | Initial choice |
|---|---|
| Frontend | Next.js + TypeScript |
| API | Python + FastAPI + Pydantic |
| Quant/ML | pandas, NumPy, scikit-learn, XGBoost |
| Database | PostgreSQL |
| Cache/queue | Redis |
| Background jobs | Celery or an equivalent worker, selected during implementation |
| Model tracking | MLflow or a lightweight registry initially |
| Charts | Lightweight Charts or another appropriately licensed charting library |
| Local development | Docker Compose |
| Testing | pytest, API integration tests and frontend tests |

## Repository direction

Preserve and refactor useful existing research code:
- `core/engine.py`
- `data/binance.py` and `data/service.py`
- `research/statistics.py`
- `research/signals.py`
- `research/performance.py`
- `strategy/backtester.py`

Do not assume the current moving-average backtest is production-grade. Rework it to use next-bar execution, fees, slippage, explicit position sizing and portfolio-level accounting before relying on its results.

## Definition of a safe v1

A usable v1 must allow a user to:
1. View supported market data with source and timestamp.
2. Create a portfolio and record positions.
3. Calculate portfolio performance and risk.
4. Run a reproducible backtest with costs.
5. Inspect model/strategy outputs and their limitations.
6. Paper-trade through the same risk and order-management path intended for future brokers.
7. Inspect an audit trail of every simulated order and risk decision.

Live execution is not part of the first public release.
