# ADR-001: Platform boundaries and execution safety

- Status: Accepted
- Date: 2026-12-05

## Context

QuantForge is intended to serve retail and professional users across multiple asset classes and may eventually support autonomous strategy execution. A model-generated signal is uncertain and can be wrong, stale or based on defective data. Direct model-to-broker access would create unacceptable operational risk.

## Decisions

1. QuantForge is designed as quantitative research and portfolio software first.
2. Market data, models, strategies, portfolio construction, risk and execution are separate modules.
3. Models produce forecasts or signals; they never submit orders.
4. Every proposed order passes through a deterministic, independently testable risk gate.
5. Paper trading is the only execution mode in the initial release.
6. Live execution is disabled by default and requires separate legal, security, broker and operational approval.
7. Risk checks fail closed if required data or services are unavailable.
8. Every model, strategy, risk decision and order is auditable.
9. Provider integrations must respect data licensing and broker terms.
10. Tenant isolation is a core data and API requirement, not a later enhancement.

## Consequences

This design is more work than a single trading script, but it allows research and analytics to evolve without granting models control of money. It also supports multiple data and broker providers while keeping risk policy centralised.
