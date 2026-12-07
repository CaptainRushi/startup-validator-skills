---
name: cash-flow-check
description: >-
  Model cash runway, contribution margin, break-even, and 12-month startup scenarios using real cost sources. Use for funding needs, unit economics, or operational viability.
  Do not use for implementing payment flows, filing tax returns, or auditing financial statements.
license: MIT
compatibility: Requires project write access and an authorized internet search or shell with Agent Reach for live research.
metadata:
  author: CaptainRushi
  version: "2.0.0"
---

# Cash Flow Check

Read the [evidence protocol](references/evidence-protocol.md) and [report template](references/report-template.md). Read `04-offer.md` and `05-pricing.md` if present. Write `06-cash-flow.md` and `evidence/cash-flow-raw.json`.

Read the [cash-flow input reference](references/cashflow-input.md). Save the model inputs and run `python <skill-dir>/scripts/cashflow.py <input.json> --output <results.json>`. Use the calculator results for every monthly row and numerical conclusion. Re-run it when assumptions change. Link the inputs and results in the report. If Python cannot run, report the verified inputs and unresolved decisions. Leave the calculated table unavailable.

1. Use the user's actual cash, sales, signed costs, and operating capacity when provided. Verify new material vendor, labor, platform or fulfillment costs against current quotes, invoices, or official sources. Attach value, unit, currency, timing, source, and low/base/high bounds to each driver. Explain which unknowns prevent a decision. Do not invent starting cash, purchase volume, churn, or vendor invoices.
2. Choose the unit and capacity limit. Reconcile subscription opening accounts, adds, churn and closing accounts. For commerce incorporate sell-through, reorder timing, returns and inventory purchases. For services incorporate labor, travel, billable utilization and rework. For marketplaces separate GMV, take-rate revenue, payouts, incentives and collection timing. For hardware include supplier deposits, batch purchases, yields, inventory and capex. For enterprise separate bookings, invoicing, collections and payment terms.
3. Calculate per-unit net revenue, variable delivery costs, contribution and margin. Define which costs count as COGS and which influence contribution. Include acquisition separately or state where it is already included. Calculate break-even from fixed costs divided by positive contribution, rounded up, then compare to capacity. Use payback and cohort LTV only with appropriate time units and defensible retention assumptions. Show the formulas and withhold undefined ratios.
4. Reconcile a 12-month downside/base/upside model. For each month compute opening cash + cash in − cash out = ending cash. Cash out should account for variable and fixed cash costs, acquisition, capital spend, tax when applicable, and working-capital timing. Show the lowest ending balance, first negative month, and peak cash need where inputs permit. If no cash input exists, report the cumulative pre-financing cash requirement derivable from known assumptions and leave runway unknown. Keep revenue and receipts distinct. Stress the two drivers most likely to reverse the decision and change a decision when their breakpoints are crossed.
5. Return **VIABLE UNDER STATED CONDITIONS**, **REPRICE OR REDESIGN**, **UNVIABLE AT TESTED ASSUMPTIONS**, or **INSUFFICIENT INPUTS**. Label modeled figures clearly and include the measurable action to replace the most important assumption.
