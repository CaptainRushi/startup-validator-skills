# Pricing recommendation — Same-day bike repair with pickup

## Decision brief

Test $49 per confirmed standard flat with pickup and return. The $25 posted shop price is a useful comparison, and the actual pickup premium remains unverified. [Brooklyn Bikery](https://brooklynbikery.com/services.html) (idea-validator-02)

## Scope and method

USD, sources checked December 6–7, 2026. Compare one conventional flat within the proposed catchment. Keep published shop price, transport inclusions, tax and processing cost separate.

## Comparable options

| Supplier or substitute | Published terms and date | Scenario cost | Included/excluded | Source |
| --- | --- | ---: | --- | --- |
| Brooklyn Bikery | Shop flat repair, checked Dec 6 | $25 | Pickup-and-return is not included in the published line item. | [Brooklyn Bikery](https://brooklynbikery.com/services.html) (idea-validator-02) |
| Trek Cobble Hill | Local transport advertised, checked Dec 6 | Unknown | Need a combined quote for this bike and route. | [Trek Cobble Hill](https://www.trekbikes.com/us/en_US/retail/cobble_hill/) (idea-validator-01) |

## Willingness to pay

The rider who reported a same-day repair disclosed no paid amount. The other public rider expressed willingness to pay for avoiding long delays, without a transaction for home pickup. [NYCbike discussion](https://www.reddit.com/r/NYCbike/comments/1umszh1/recs_for_a_repair_shop_w_fast_turnaround_time/) (idea-validator-04) · [NYCbike repair discussion](https://www.reddit.com/r/NYCbike/comments/1v79ikk/nyc_bike_mechanics_curious_as_to_what_customers/) (ideal-customer-finder-01)

## Price floor and proposed packages

**Assumption** · Nonpayment variable cost of $35.28 and 20% contribution target. Standard domestic card pricing of 2.9% plus $0.30 gives an illustrative floor of **$46.15** using `(35.28 + 0.30) / (1 - 0.029 - 0.20)`. At $49, fees round to $1.72, and assumed contribution rounds to $12.00. Confirm real labor, transport, refunds, and applicable taxes before committing. [Stripe US pricing](https://stripe.com/pricing) (pricing-strategist-01)

## Evidence and gaps

Observed shop prices do not establish acceptance of the proposed premium. The combined competitive price and actual pilot costs are the decisions to resolve. [Audit](evidence/pricing-raw.json)

## Next test

**Proposed** · Show the same $49 offer to 20 qualified active flat cases over 14 days, capped at $200. Log paid bookings over offers viewed, decline reasons, and contribution. Keep the price for a larger test if at least four pay and contribution averages $12. Redesign the package if at most one pays or positive contribution is impossible. Use other outcomes to refine the offer without claiming a price effect.
