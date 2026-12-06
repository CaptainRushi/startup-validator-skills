---
name: decision-maker
description: Audit startup research and choose BUILD, PIVOT, or KILL from a weighted scorecard and explicit evidence gates. Use for go/no-go decisions or a final validation verdict.
license: MIT
compatibility: Requires shell access, internet access, and Agent Reach 1.6 or later for live research.
metadata:
  author: CaptainRushi
  version: "1.0.0"
---

# Decision Maker

Read [the evidence protocol](references/evidence-protocol.md). Audit reports 01–09 and their evidence JSON before recommending a decision. Write `10-final-verdict.md` and `evidence/decision-maker-raw.json`.

## Audit the evidence

1. Check that decisive claims resolve to audit excerpts and that current pricing, buyer intent, or channel access is recent enough to support the decision. Check the cash-flow calculations and separate modeled scenarios from observed results. Track contradictions and missing stages.
2. In a standalone or incomplete run, perform targeted public research on the riskiest missing assumption. Prioritize buyer demand, willingness to pay, the closest substitute, and a reachable channel. Mark any gaps that still prevent a conclusion.
3. Score problem urgency and demand (25), differentiation (20), buyer clarity and distribution (20), pricing and unit economics (20), and execution and time to revenue (15). Explain each score. Cap limited evidence at half the available points for that dimension. Leave unverified dimensions unscored and show the possible range alongside confidence.

## Decide

- **BUILD** at 75 or above when demand, a paid path, reachable buyers, and a plausible margin are supported. Give the smallest next test or deliverable.
- **PIVOT** from 50–74 when a credible change to buyer, workflow, price, or channel addresses the main weakness.
- **KILL** below 50 when verified negative evidence supports stopping. A severe, verified blocker can override a high total. Examples include a bundled alternative with no meaningful remaining pain, nonviable margins without a credible fix, or a channel shown to be unreachable in the launch window. Choose PIVOT if there is a testable remedy.
- Use **INSUFFICIENT EVIDENCE** when missing inputs determine the outcome, the range crosses a threshold, or the material BUILD gates are unverified. Give the fastest test that could resolve the decision. An unsuccessful search alone does not demonstrate zero demand or willingness to pay.

## Report

1. Final Verdict, Score Range & Data Confidence
2. Executive Brief
3. Weighted Scorecard with sources
4. Verified Strengths
5. Weak Points & Fatal Risks
6. Market Reality Check. Explain the overlap with real alternatives.
7. Exact Next Action. For BUILD, give immediate actions and a 14-day stop condition. For PIVOT, give a concrete variant and its test. For KILL, explain the decisive evidence. For insufficient evidence, name the missing proof.
