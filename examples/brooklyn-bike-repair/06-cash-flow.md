# Cash-flow and unit-economics assessment — Same-day bike repair with pickup

## Decision brief

**INSUFFICIENT INPUTS** for operating or funding approval. Modeled downside needs $1,452 opening cash over 12 months versus $56 in the base case. A timed route and actual contribution matter more than a projection from untested volumes.

## Scope and method

One completed job is the volume unit. USD, 12 months, before financing and applicable taxes. Starting cash and actual runway are unknown. The bundled calculator produced all numbers. [Scenario inputs](cash-flow-input.json) · [Calculated results](cash-flow-results.json)

## Inputs and capacity

| Driver | Unit and cash timing | Downside / base / upside | Evidence status | Source |
| --- | --- | --- | --- | --- |
| Jobs | Completed jobs per month | 6 / 12 / 18 | Assumption | Pilot only |
| Price and variable costs | USD/job | $49 in all cases / cost $45, $37, $33 | Assumption, including a published card fee benchmark | [Stripe US pricing](https://stripe.com/pricing) (pricing-strategist-01) |
| Fixed and acquisition cash | USD/month | $120 + $20 in all cases | Assumption | Scenario inputs |
| Startup equipment | USD paid month 1 | $60 in all cases | Assumption | Scenario inputs |
| Capacity | Jobs/month | 18 in all cases | Assumption | Pilot timing needed |

The model assumes same-month settlement and fulfillment, zero refunds, and no additional cash outflows. Replace those entries with actual timings and costs. The results do not count founder salary or financing.

## Unit economics and break-even

At $49, contribution is $4 / $12 / $16 per job. Break-even before acquisition is 30 / 10 / 8 jobs per month, calculated from $120 fixed expenses divided by positive contribution and rounded up. The downside breaks the assumed 18-job capacity. Including $20 acquisition spend, the base case needs 12 jobs monthly. At 12 jobs, a $1 rise in unit cost reduces base monthly net $4 to a loss of $8. CAC and LTV:CAC are unresolved because there is no new-customer or repeat data.

## Twelve-month cash flow

Each cell gives monthly net / cumulative pre-financing cash flow in USD. Opening and ending cash balances are unavailable because starting cash is unknown. The full calculator output shows collections, outflows, and balances for each scenario.

| Month | Downside | Base | Upside |
| ---: | ---: | ---: | ---: |
| 1 | -176.00 / -176.00 | -56.00 / -56.00 | 88.00 / 88.00 |
| 2 | -116.00 / -292.00 | 4.00 / -52.00 | 148.00 / 236.00 |
| 3 | -116.00 / -408.00 | 4.00 / -48.00 | 148.00 / 384.00 |
| 4 | -116.00 / -524.00 | 4.00 / -44.00 | 148.00 / 532.00 |
| 5 | -116.00 / -640.00 | 4.00 / -40.00 | 148.00 / 680.00 |
| 6 | -116.00 / -756.00 | 4.00 / -36.00 | 148.00 / 828.00 |
| 7 | -116.00 / -872.00 | 4.00 / -32.00 | 148.00 / 976.00 |
| 8 | -116.00 / -988.00 | 4.00 / -28.00 | 148.00 / 1124.00 |
| 9 | -116.00 / -1104.00 | 4.00 / -24.00 | 148.00 / 1272.00 |
| 10 | -116.00 / -1220.00 | 4.00 / -20.00 | 148.00 / 1420.00 |
| 11 | -116.00 / -1336.00 | 4.00 / -16.00 | 148.00 / 1568.00 |
| 12 | -116.00 / -1452.00 | 4.00 / -12.00 | 148.00 / 1716.00 |

Minimum opening cash on end-of-month figures is $1,452 / $56 / $0, without allowance for cash gaps inside a month. The pilot's proposed $200 limit is a separate cap, not the modeled cash balance.

## Evidence and gaps

Current processor pricing is the only externally grounded cost component. No route density, mechanic rate, settlement lag, refund experience, or starting cash was measured. [Stripe US pricing](https://stripe.com/pricing) (pricing-strategist-01)

[Audit](evidence/cash-flow-raw.json)

## Next test

**Proposed** · Record actual routes, parts, payments, and returns for four completed jobs inside 14 days and the $200 pilot cap. Compare actual per-job contribution with modeled $12. Proceed to a larger batch at ≥$12 average with safe fulfillment, redesign at zero or negative contribution, and treat fewer than four jobs or values in between as inconclusive. Stop accepting jobs if the next job would exceed the cash cap.
