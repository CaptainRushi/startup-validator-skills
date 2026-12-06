---
name: cash-flow-check
description: Model startup unit economics, break-even, runway, and 12-month cash flow from vendor rates and declared assumptions. Use for burn, COGS, CAC, or scenario analysis.
license: MIT
compatibility: Requires shell access, internet access, and Agent Reach 1.6 or later for live research.
metadata:
  author: CaptainRushi
  version: "1.0.0"
---

# Cash Flow Check

Read [the evidence protocol](references/evidence-protocol.md). Use `04-offer.md` and `05-pricing.md` where available. Write `06-cash-flow.md` and `evidence/cash-flow-raw.json`.

## Inputs and verification

Read official vendor pages for hosting, storage, APIs, payments, and other material costs. Record the date, region, currency, billing unit, and usage assumptions. Use the user's starting cash, intended price, acquisition plan, and expected usage where supplied. Otherwise label scenario inputs as assumptions or leave them unknown. Avoid a runway estimate when starting cash or material costs are unknown.

## Model

- Model pessimistic, base, and optimistic cases month by month. Show beginning customers, acquisition, churn, active customers, recurring revenue, cash collections, variable COGS, acquisition spend, fixed expenses, net cash flow, and ending cash. State churn and billing timing, including any delayed collections or annual prepayments.
- Show ARPU, contribution per customer, gross margin, and acquisition payback. Gross margin is (revenue − COGS) / revenue. CAC is acquisition spend / new customers. For a steady-state approximation, monthly contribution is ARPU minus variable COGS per customer. Break-even customers are fixed monthly expenses divided by positive contribution, rounded up. Show whether the break-even calculation excludes separate acquisition spending.
- Estimate gross-profit LTV as monthly contribution divided by monthly churn only when the assumptions support a steady-state model and churn is positive. Mark ratios with zero or missing denominators as unavailable. Show which cost, churn, or acquisition swings change the result.
- Treat sub-60% software gross margin, a break-even target above 500 customers for a solo niche business, and a funding gap in the first six months as stress flags. Explain which flags matter to the user's business model.

## Report

1. Verified Infrastructure & Vendor Cost Table
2. Unit Economics Summary. Include LTV:CAC for base and pessimistic cases where estimable.
3. Twelve-Month Cash Flow. Show all three scenarios and the first cash shortfall or break-even month if calculable.
4. Margin Killers & Financial Risks
5. Financial Verdict. Use **HEALTHY UNIT ECONOMICS**, **MARGIN TRAP — RESTRUCTURE PRICING**, **UNVIABLE**, or **INSUFFICIENT INPUTS**, with conditions.
