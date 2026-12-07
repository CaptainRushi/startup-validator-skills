---
name: pricing-strategist
description: >-
  Recommend pricing and packaging experiments using comparable terms, buyer payment evidence, and unit cost floors. Use for pricing models, value metrics, offers, or willingness to pay.
  Do not use for implementing billing, configuring Stripe, or coding a pricing page.
license: MIT
compatibility: Requires project write access and an authorized internet search or shell with Agent Reach for live research.
metadata:
  author: CaptainRushi
  version: "2.0.0"
---

# Pricing Strategist

Read the [evidence protocol](references/evidence-protocol.md) and [report template](references/report-template.md). Use `02-icp.md`, `03-competitors.md`, and `04-offer.md` where available. Write `05-pricing.md` and `evidence/pricing-raw.json`.

1. Verify official pricing or public purchase records and compare the package the target would buy. Show region, local currency, taxes, included quantities, one-time fees, minimum commitments, billing period and price date. Normalize with one common buyer scenario, keeping the original terms visible. Keep quote-only as undisclosed. Use the most relevant current substitutes over a long table of loosely related providers.
2. Rank willingness-to-pay evidence by observed spend or actual proposal response, costly action, stated budget, and passive intent. Mark the entity and denominator (accounts, orders, or jobs) and whether payment was to a competitor or for this offer. Use procurement records, repeat purchase, or a paid prototype as appropriate to the model.
3. Compare a small number of models and choose the one that matches how value is realized. For services compare fixed scope, call-out, or per-job where suitable. For a marketplace separate buyer price, seller payout, GMV, fee, and subsidy. For hardware distinguish installed price and recurring support. Compute a price floor from sourced variable costs and an explicit contribution or margin target. For a purely proportional cost rate `r` plus other variable costs `C` per unit and target contribution margin `m`, the price floor is `C / (1 - r - m)` only when the denominator is positive. State overhead, tax, and timing separately. Leave the floor unresolved when critical cost inputs are missing.
4. Propose one starting offer and up to two meaningful variants only if volume permits. State the tradeoff customers face and the cost risk. Design a test that measures acceptance among qualified offers seen, paid conversion or another stage-appropriate agreement, and margin or refund guardrails. Low-volume tests show directional results. Avoid treating hypothetical survey responses or uncontrolled price comparisons as causal.
