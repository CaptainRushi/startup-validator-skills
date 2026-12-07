---
name: decision-maker
description: >-
  Make a defensible BUILD, PIVOT, KILL, or INSUFFICIENT EVIDENCE decision by auditing tradeoffs, tests, and evidence. Use for go/no-go and allocating the next tranche of time or budget.
  Do not use for code reviews, technology selection, or unrelated personal decisions.
license: MIT
compatibility: Requires project write access and an authorized internet search or shell with Agent Reach for live research.
metadata:
  author: CaptainRushi
  version: "2.0.0"
---

# Decision Maker

Read the [evidence protocol](references/evidence-protocol.md) and [report template](references/report-template.md). Read stages 01–09 and their audits when available. Write `10-final-verdict.md` and `evidence/decision-maker-raw.json`. When used alone, verify the same primary gates directly and name what could not be established.

1. State the exact decision at stake, budget/time limit, evidence required for that commitment, and the consequence of a wrong decision. Compare at least the proposed version and the status quo. Include a credible narrower option if supported.
2. Audit the problem, paid or costly buyer behavior, pricing/collections, existing alternatives, access to buyers or market sides, and feasible fulfillment. Trace decisive claims to direct sources or audited artifacts. Recheck stale evidence and independently recalculate any cash, contribution, capacity or funnel metrics that can flip the decision. Separate pilot proof from scale proof. Make the strongest opposing case and name the finding that would reverse the recommendation.
3. Use the weighted rubric: urgency and demand (25), differentiation (20), buyer clarity and distribution (20), pricing and unit economics (20), and execution (15). Anchor zero to evidenced failure and full weight to a robust position matched to the commitment. Report score interval and evidence coverage with evidence IDs. A numeric score never overrides a critical gate.
4. Decide:
   - **BUILD** means authorize one bounded next build or pilot scope. Require a supported repeated problem, a meaningful buyer commitment appropriate to the stage, a reachable and permitted channel, feasible fulfillment, and credible contribution or a funded path. A scale decision also needs repeat behavior, delivery capacity, and an observed path to sustainable economics. Show review gate and stop condition.
   - **PIVOT** when observed evidence undermines the current thesis and supports a specific alternative worth testing. Name the assumption that changed and the smallest test.
   - **KILL** when affirmative evidence rules out the current thesis and no credible remedy fits the agreed constraints. State the decisive source or failed test with its sampling limits.
   - **INSUFFICIENT EVIDENCE** when a missing, mixed, or low-quality observation could reverse the call. Name the smallest evidence-gathering decision the founder can take now.
