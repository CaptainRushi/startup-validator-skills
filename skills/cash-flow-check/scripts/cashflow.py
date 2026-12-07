"""Calculate three 12-month cash-flow scenarios from explicit JSON inputs."""

import argparse
import json
import re
from decimal import Decimal, DecimalException, ROUND_CEILING, ROUND_HALF_UP
from pathlib import Path

ZERO = Decimal(0)
SCENARIOS = ("downside", "base", "upside")
COMMON = {
    "unit_price", "unit_cost", "refunds", "collections", "fulfillment_cash", "fixed_cash",
    "acquisition_cash", "capex_cash", "other_cash", "capacity",
}
MODEL_FIELDS = {"volume": {"units", "new_customers"}, "subscription": {"adds", "churn_rate"}}


def check_keys(obj, allowed, context):
    if not isinstance(obj, dict):
        raise ValueError(f"{context} must be an object.")
    if unknown := obj.keys() - allowed:
        raise ValueError(f"{context} has unknown fields: {', '.join(sorted(unknown))}")


def number(value, field, *, signed=False, integral=False):
    if value is None:
        return None
    if isinstance(value, bool) or not isinstance(value, (int, Decimal, str)):
        raise ValueError(f"{field} must be a number or null.")
    result = Decimal(value)
    if not result.is_finite() or (result < 0 and not signed):
        raise ValueError(f"{field} must be finite and {'numeric' if signed else 'nonnegative'}.")
    if integral and result != result.to_integral_value():
        raise ValueError(f"{field} must be a whole number.")
    return result


def total(*values):
    return sum(values, ZERO) if all(value is not None for value in values) else None


def difference(left, right):
    return left - right if left is not None and right is not None else None


def product(left, right):
    if left == 0:
        return ZERO
    return left * right if left is not None and right is not None else None


def divide(top, bottom):
    return top / bottom if top is not None and bottom is not None and bottom > 0 else None


def round_to(value, place):
    return None if value is None else value.quantize(place, rounding=ROUND_HALF_UP)


def cash_value(value, computed, field):
    return computed if value == "same-month" else number(value, field, signed=(field == "collections"))


def scenario_rows(scenario, model, money):
    check_keys(scenario, {"starting_cash", "opening_customers", "defaults", "months"}, "Scenario")
    if model == "volume" and "opening_customers" in scenario:
        raise ValueError("opening_customers is for the subscription model.")
    defaults = scenario.get("defaults", {})
    months = scenario.get("months")
    if not isinstance(months, list) or len(months) != 12:
        raise ValueError("A scenario needs exactly 12 month objects.")
    allowed = COMMON | MODEL_FIELDS[model]
    check_keys(defaults, allowed, "Scenario defaults")
    opening_cash = round_to(number(scenario.get("starting_cash"), "starting_cash", signed=True), money)
    customers = number(scenario.get("opening_customers"), "opening_customers", integral=True)
    cumulative = ZERO

    for index, overrides in enumerate(months, 1):
        check_keys(overrides, allowed, f"Month {index}")
        values = defaults | overrides
        month = {key: number(values.get(key), key) for key in allowed - {"collections", "fulfillment_cash"}}
        opening_customers = churned = churn_rate = None
        if model == "subscription":
            opening_customers = customers
            churn_rate = month["churn_rate"]
            if churn_rate is not None and churn_rate > 1:
                raise ValueError(f"Month {index}: churn_rate must be between 0 and 1.")
            new = number(month["adds"], "adds", integral=True)
            churned = round_to(product(customers, churn_rate), Decimal(1))
            customers = total(difference(customers, churned), new)
            units = customers
        else:
            units = number(month["units"], "units", integral=True)
            new = number(month["new_customers"], "new_customers", integral=True)
            if units is not None and new is not None and new > units:
                raise ValueError(f"Month {index}: new_customers cannot exceed units.")

        gross = product(units, month["unit_price"])
        revenue = round_to(difference(gross, month["refunds"]), money)
        variable_cost = round_to(product(units, month["unit_cost"]), money)
        contribution = difference(revenue, variable_cost)
        unit_contribution = divide(contribution, units)
        collections = round_to(cash_value(values.get("collections"), revenue, "collections"), money)
        fulfillment = round_to(cash_value(values.get("fulfillment_cash"), variable_cost, "fulfillment_cash"), money)
        fixed = round_to(month["fixed_cash"], money)
        acquisition = round_to(month["acquisition_cash"], money)
        capex = round_to(month["capex_cash"], money)
        other = round_to(month["other_cash"], money)
        cash_out = total(fulfillment, fixed, acquisition, capex, other)
        net = difference(collections, cash_out)
        closing_cash = total(opening_cash, net)
        cumulative = total(cumulative, net)

        capacity = number(month["capacity"], "capacity", integral=True)
        break_even = divide(fixed, unit_contribution)
        if break_even is not None:
            break_even = break_even.to_integral_value(rounding=ROUND_CEILING)
        cac = divide(acquisition, new)
        payback = divide(cac, unit_contribution) if model == "subscription" else None
        ltv_cac = divide(divide(unit_contribution, churn_rate), cac) if model == "subscription" else None
        yield {
            "month": index, "units": units, "opening_customers": opening_customers, "new_customers": new,
            "churned_customers": churned, "revenue": revenue, "variable_cost": variable_cost,
            "contribution": contribution, "unit_contribution": round_to(unit_contribution, money),
            "contribution_pct": round_to(product(divide(contribution, revenue), Decimal(100)), Decimal("0.01")),
            "capacity": capacity,
            "capacity_exceeded": units > capacity if units is not None and capacity is not None else None,
            "break_even_units": break_even,
            "break_even_exceeds_capacity": break_even > capacity if break_even is not None and capacity is not None else None,
            "cac": round_to(cac, money), "payback_months": round_to(payback, Decimal("0.01")),
            "ltv_to_cac": round_to(ltv_cac, Decimal("0.01")), "opening_cash": opening_cash,
            "collections": collections, "fulfillment_cash": fulfillment, "fixed_cash": fixed,
            "acquisition_cash": acquisition, "capex_cash": capex, "other_cash": other, "cash_out": cash_out,
            "net_cash_flow": net, "ending_cash": closing_cash, "cumulative_cash_flow": cumulative,
        }
        opening_cash = closing_cash


def summarize(rows):
    balances = [row["ending_cash"] for row in rows]
    cumulative = [row["cumulative_cash_flow"] for row in rows]
    first_shortfall = next((row["month"] for row in rows
                            if row["ending_cash"] is not None and row["ending_cash"] < 0), None)
    complete_balances = None not in balances
    minimum = min(balances) if complete_balances else None
    return {
        "lowest_ending_cash": minimum,
        "lowest_month": balances.index(minimum) + 1 if complete_balances else None,
        "first_observed_shortfall_month": first_shortfall,
        "peak_funding_gap": max(ZERO, -minimum) if complete_balances else None,
        "minimum_opening_cash": max(ZERO, -min(cumulative)) if None not in cumulative else None,
        "full_cash_projection_available": complete_balances,
    }


def calculate(inputs):
    check_keys(inputs, {"currency", "minor_units", "unit_model", "scenarios"}, "Cash-flow model")
    currency, model = inputs.get("currency"), inputs.get("unit_model")
    if not isinstance(currency, str) or not re.fullmatch(r"[A-Z]{3}", currency):
        raise ValueError("currency must be a three-letter uppercase code.")
    if model not in MODEL_FIELDS:
        raise ValueError("unit_model must be volume or subscription.")
    places = inputs.get("minor_units", 2)
    if type(places) is not int or not 0 <= places <= 4:
        raise ValueError("minor_units must be an integer from 0 to 4.")
    money = Decimal(1).scaleb(-places)
    scenarios = inputs.get("scenarios")
    check_keys(scenarios, set(SCENARIOS), "Scenarios")
    if scenarios.keys() != set(SCENARIOS):
        raise ValueError("Provide downside, base, and upside scenarios.")
    output = {}
    for name in SCENARIOS:
        try:
            rows = list(scenario_rows(scenarios[name], model, money))
        except (ValueError, DecimalException) as error:
            raise ValueError(f"{name}: {error}") from error
        output[name] = {"summary": summarize(rows), "months": rows}
    return {"currency": currency, "minor_units": places, "unit_model": model, "scenarios": output}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        inputs = json.loads(args.inputs.read_text(encoding="utf-8-sig"), parse_float=Decimal)
        data = json.dumps(calculate(inputs), default=str, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(data + "\n", encoding="utf-8")
        else:
            print(data)
    except (ValueError, OSError, TypeError, DecimalException) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
