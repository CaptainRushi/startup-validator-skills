---
name: idea-validator
description: Validate a startup or SaaS idea with live competitor, buyer-pain, and demand evidence. Use for idea validation, market saturation checks, or an evidence-backed viability score.
license: MIT
compatibility: Requires shell access, internet access, and Agent Reach 1.6 or later for live research.
metadata:
  author: CaptainRushi
  version: "1.0.0"
---

# Idea Validator

Read [the evidence protocol](references/evidence-protocol.md) before using Agent Reach. Research the user's idea and write `01-idea-validation.md` and `evidence/idea-validator-raw.json` in its validation directory.

## Research

1. Search Web and GitHub for the problem, current workflow, commercial solutions, bundled features, and open-source substitutes. Read the primary sources. Record audience, workflow overlap, and dated traction signals where verifiable.
2. Search Reddit, X, YouTube, or other relevant public communities for explicit pain, workarounds, buying behavior, and objections. Read the full relevant thread or transcript around each candidate quote. Capture both confirming and contradicting evidence.
3. Require five verified alternatives or three distinct documented searches that returned no relevant alternatives. A failed or vague search does not qualify. Require five brief, exact excerpts from independent buyer voices showing pain, apathy, or rejection. If either gate fails, cap confidence at 50% and mark the verdict **INSUFFICIENT EVIDENCE**. Empty searches describe search coverage and cannot prove a market is empty.

## Score and report

Award 0–20 points per dimension: verified pain intensity, room for differentiation, willingness to pay, defensibility, and distribution access. Use 0 for evidence showing a weak dimension, 10 for mixed evidence, and 20 for strong evidence. Explain intermediate scores. Mark unsupported dimensions unscored and show the possible total range. Apply a verdict only if the range fits entirely inside one threshold band and both gates pass.

- 75–100: **STRONG SIGNAL — PROCEED TO ICP & OFFER**.
- 50–74: **WEAK WEDGE — PIVOT REQUIRED**.
- 0–49: **KILL — HIGH FAILURE RISK**.

Use these report sections:

1. Executive Verdict & Score
2. Does This Already Exist? Include the alternative, type, URL, evidence of traction, and observed overlap.
3. Strong Points (Evidence-Backed)
4. Weak Points & Failure Modes
5. Verbatim Voice of the Market. Group short cited quotes into demand and skepticism.
6. Channels Audited & Data Gaps
