# Cash-flow calculator input

Use Python 3.10+ and no additional packages. Save inputs and output under the idea's validation directory. Run the bundled script with an input JSON file and optional output path.

```sh
python <skill-dir>/scripts/cashflow.py cash-flow-input.json --output cash-flow-results.json
```

At the top level set `currency` to a three-letter currency code and `unit_model` to `volume` or `subscription`. Set `minor_units` when the currency needs a precision other than two decimal places. Under `scenarios`, provide `downside`, `base`, and `upside`.

Each scenario has `starting_cash` (null if unknown), optional `defaults`, and exactly 12 `months` objects in order. A month overrides defaults. An empty month object repeats defaults. Explicit zero means a confirmed or modeled zero. Null or omitted inputs remain unknown and propagate into dependent calculations. Enter decimals as JSON numbers or quoted decimal strings.

| Monthly input | Meaning |
| --- | --- |
| `units`, `new_customers` | Volume model. Whole units delivered and optional first-time customers among them. |
| `adds`, `churn_rate` | Subscription model. New paying accounts and monthly churn fraction from 0 to 1. The scenario also sets `opening_customers`. The calculator applies churn to opening accounts, rounds expected lost accounts half-up, and bills closing accounts. State when that timing convention approximates a real model. |
| `unit_price`, `unit_cost`, `refunds` | Revenue and recognized delivery cost per unit, and total reductions to revenue. Use a marketplace's recognized fee per unit rather than gross transaction value. |
| `collections`, `fulfillment_cash` | Actual or planned monthly net receipts and cash paid for fulfillment. Enter `"same-month"` only when the computed revenue or cost is collected or paid that month. Use explicit values for delayed collections, inventory purchases, or prepaid costs. |
| `fixed_cash`, `acquisition_cash`, `capex_cash`, `other_cash` | Monthly outflows by category. Enter explicit 0 for an assumed or verified zero. Include applicable cash taxes in other cash and avoid double-counting payable or inventory costs. |
| `capacity` | Optional whole units available in the month. The output flags projected volumes and break-even above capacity. |

The output uses decimal strings, nulls for unknowns, and booleans for flags. It calculates revenue, contributions, break-even before acquisition spending, CAC and subscription payback where defined, and ending cash from opening cash and net cash flow. The LTV:CAC figure is a steady-state approximation. The summary shows mid-model shortfall, minimum opening cash before financing, and projected funding gap when cash inputs support it. Report intra-month cash needs separately if timing within a month matters.
