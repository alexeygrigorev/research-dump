#!/usr/bin/env python3
"""Deterministic, standard-library scenario model. No network or third-party packages.

Run without flags for a summary, --write to regenerate checked-in results,
or --self-test for independent arithmetic/invariant checks. All monetary
assumptions come from data/inputs.json or model/scenario_config.json.
"""

import argparse
import csv
import io
import json
from dataclasses import dataclass, replace
from decimal import Decimal, getcontext
from pathlib import Path

getcontext().prec = 36
D = Decimal
ZERO, ONE, THOUSAND = D(0), D(1), D(1000)
ROOT = Path(__file__).resolve().parents[1]


def dec(value):
    return value if isinstance(value, D) else D(str(value))


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"), parse_float=D)


def fmt(value, places=2):
    if value is None:
        return ""
    return format(dec(value), f".{places}f")


def fraction(value, name):
    value = dec(value)
    if not ZERO <= value <= ONE:
        raise ValueError(f"{name} must be in [0, 1]")
    return value


@dataclass(frozen=True)
class Asset:
    name: str
    quantity: int
    idle_w: D
    load_w: D
    off_w: D


@dataclass(frozen=True)
class Case:
    name: str
    capital_basis: str
    capital_eur: D
    fleet_host_eur_per_paid_hour: D
    assets: tuple
    rate_status: str


def evaluate(case, hours, months, eur_per_kwh, online, paid, active,
             reversal_fraction=ZERO, payout_fraction=ZERO,
             fixed_payout_eur=ZERO, other_cost_eur=ZERO):
    """paid and active are independent calendar fractions, each <= online.

    'Fleet hour' means all assets in this case have the stated fractions.
    The cluster's hourly income is already a total: never multiply it by two.
    """
    online = fraction(online, "online_fraction")
    paid = fraction(paid, "calendar_paid_fraction")
    active = fraction(active, "calendar_active_fraction")
    if paid > online or active > online:
        raise ValueError("Paid and active fractions must each be <= online")
    reversal_fraction = fraction(reversal_fraction, "reversal_fraction")
    payout_fraction = fraction(payout_fraction, "payout_fraction")
    hours, months, eur_per_kwh = map(dec, (hours, months, eur_per_kwh))
    if hours <= ZERO or months <= ZERO or eur_per_kwh < ZERO:
        raise ValueError("Hours/months must be positive; electricity price nonnegative")
    if case.capital_eur <= ZERO or case.fleet_host_eur_per_paid_hour < ZERO:
        raise ValueError("Capital must be positive and income rate nonnegative")
    if min(dec(fixed_payout_eur), dec(other_cost_eur)) < ZERO:
        raise ValueError("Annual optional costs must be nonnegative")
    watts = ZERO
    for asset in case.assets:
        if asset.quantity <= 0 or min(asset.idle_w, asset.load_w, asset.off_w) < ZERO:
            raise ValueError("Asset quantity must be positive; power nonnegative")
        watts += asset.quantity * (
            asset.idle_w * (online - active)
            + asset.load_w * active
            + asset.off_w * (ONE - online)
        )
    kwh = hours * watts / THOUSAND
    power_eur = kwh * eur_per_kwh
    host_income = hours * paid * case.fleet_host_eur_per_paid_hour
    reversals = host_income * reversal_fraction
    payout_fees = (host_income - reversals) * payout_fraction + dec(fixed_payout_eur)
    receipts = host_income - reversals - payout_fees
    margin = receipts - power_eur - dec(other_cost_eur)
    return {
        "case": case.name,
        "capital_basis": case.capital_basis,
        "rate_status": case.rate_status,
        "capital_eur": case.capital_eur,
        "online_fraction": online,
        "calendar_paid_fraction": paid,
        "calendar_active_fraction": active,
        "paid_fraction_of_online_hours": paid / online if online else None,
        "calendar_hours": hours,
        "paid_fleet_hours": hours * paid,
        "fleet_host_eur_per_paid_hour": case.fleet_host_eur_per_paid_hour,
        "electricity_eur_per_kwh": eur_per_kwh,
        "electricity_kwh_year": kwh,
        "electricity_eur_year": power_eur,
        "electricity_eur_month": power_eur / months,
        "host_income_before_optional_adjustments_eur_year": host_income,
        "reversals_eur_year": reversals,
        "payout_fees_eur_year": payout_fees,
        "receipts_after_adjustments_eur_year": receipts,
        "other_cost_eur_year": dec(other_cost_eur),
        "contribution_eur_year": margin,
        "contribution_eur_month": margin / months,
        "capital_recovered_percent_year": margin / case.capital_eur * D(100),
        "simple_payback_years": case.capital_eur / margin if margin > ZERO else None,
    }


def build_cases(inputs, config):
    pgx, mac, gw = inputs["pgx"], inputs["mac"], inputs["gpuwerk"]
    if pgx["quantity"] != 2 or mac["quantity"] != 1:
        raise ValueError("This report models the purchased two-PGX pair and one Mac; change the case design for another fleet")
    off = dec(config["off_w_per_device"])
    pa = Asset("PGX", pgx["quantity"], dec(pgx["idle_w_assumption"]), dec(pgx["load_w_assumption"]), off)
    ma = Asset("Mac", mac["quantity"], dec(mac["idle_w_assumption"]), dec(mac["load_w_assumption"]), off)
    fx = dec(inputs["fx"]["usd_per_eur"])
    if fx <= ZERO:
        raise ValueError("USD per EUR must be positive")
    per_pgx = dec(gw["single_renter_usd_per_hour"]) * dec(gw["standard_host_share"]) / fx
    pair = dec(gw["two_node_cluster_renter_usd_per_hour_total"]) * dec(gw["standard_host_share"]) / fx
    capital = dec(pgx["purchase_cost_eur_user_basis"])
    published = "Published eligible-hour rate; FX frozen; hours and payouts not guaranteed"
    cases = [
        Case("pgx_gpuwerk_separate", "user_stated_basis", capital, pa.quantity * per_pgx, (pa,), published),
        Case("pgx_gpuwerk_pair_cluster", "user_stated_basis", capital, pair, (pa,), published),
        Case("pgx_legacy_048", "user_stated_basis", capital, pa.quantity * dec(config["legacy_pgx_host_eur_per_paid_hour"]), (pa,), "Legacy rounded rate, not current quote"),
    ]
    for rate in config["mac_hypothetical_host_eur_per_paid_hour"]:
        for basis in ("net", "gross"):
            cases.append(Case(
                f"mac_hypothetical_{fmt(rate)}_{basis}", basis,
                dec(mac[f"purchase_cost_eur_{basis}"]), ma.quantity * dec(rate), (ma,),
                "Hypothetical sensitivity only; no verified market rate or demand",
            ))
    for rate in config["mixed_fleet_hypothetical_mac_host_eur_per_paid_hour"]:
        for basis in ("net", "gross"):
            cases.append(Case(
                f"mixed_fleet_hypothetical_mac_{fmt(rate)}_{basis}", f"PGX_user_basis_Mac_{basis}",
                capital + dec(mac[f"purchase_cost_eur_{basis}"]), pa.quantity * per_pgx + ma.quantity * dec(rate),
                (pa, ma), "Hypothetical fleet; Mac rate unverified; equal fractions imposed on both asset classes",
            ))
    return cases


def build_outputs(inputs, config):
    cases = build_cases(inputs, config)
    hours, months = dec(inputs["hours_per_year"]), dec(inputs["months_per_year"])
    price = dec(inputs["electricity"]["eur_per_kwh_gross"])
    policy = inputs["model_policy"]
    for unsupported in ("income_tax_included", "tax_savings_included", "vat_refunds_included", "resale_value_included_in_base_case"):
        if policy[unsupported]:
            raise ValueError(f"{unsupported} is outside this model; implement it before enabling")
    if inputs["electricity"]["model_includes_standing_charge"]:
        raise ValueError("Incremental electricity model excludes the existing standing charge")
    online = dec(policy["online_fraction_default"])
    other = sum((dec(policy[k]) for k in (
        "repair_reserve_eur_per_year_default", "additional_internet_cost_eur_per_year_default",
        "owner_labor_cost_eur_per_year_default")), ZERO)
    optional = {
        "reversal_fraction": dec(config["host_revenue_reversal_fraction"]),
        "payout_fraction": dec(config["payout_fee_fraction_of_unreversed_revenue"]),
        "fixed_payout_eur": dec(config["annual_payout_fixed_fee_eur"]),
        "other_cost_eur": other,
    }

    def run(case, paid, active=None, available=online, tariff=price):
        return evaluate(case, hours, months, tariff, available, paid,
                        paid if active is None else active, **optional)

    # Include the configured summary/target utilization even if not in the main grid.
    paid_grid = sorted(set(map(dec, config["calendar_paid_fractions"])) | {dec(config["mac_target_paid_fraction"])})
    scenarios = [run(case, paid) for case in cases for paid in paid_grid]
    electricity = []
    for key in ("pgx", "mac"):
        a = inputs[key]
        for load in a["load_w_sensitivity"]:
            for active in config["calendar_paid_fractions"]:
                asset = Asset(key, a["quantity"], dec(a["idle_w_assumption"]), dec(load), dec(config["off_w_per_device"]))
                c = Case(key, "unused", ONE, ZERO, (asset,), "Power assumption, not measured")
                r = run(c, ZERO, dec(active))
                electricity.append({
                    "asset": key, "quantity": a["quantity"], "idle_w_each": asset.idle_w,
                    "active_w_each": asset.load_w, "off_w_each": asset.off_w,
                    "online_fraction": online, "calendar_active_fraction": dec(active),
                    "kwh_year": r["electricity_kwh_year"], "eur_year": r["electricity_eur_year"],
                    "eur_month": r["electricity_eur_month"], "eur_per_kwh": price,
                })

    targets = []
    multiplier = (ONE - optional["reversal_fraction"]) * (ONE - optional["payout_fraction"])
    target_cases = [case for case in cases if not case.name.startswith("mixed_")]
    for case in target_cases:
        standby = run(case, ZERO)["electricity_eur_year"]
        power_slope = hours * price * sum((a.quantity * (a.load_w - a.idle_w) for a in case.assets), ZERO) / THOUSAND
        income_slope = hours * case.fleet_host_eur_per_paid_hour * multiplier - power_slope
        for target in config["recovery_targets"]:
            f = dec(target["numerator"]) / dec(target["denominator"])
            required = (case.capital_eur * f + standby + optional["fixed_payout_eur"] + other) / income_slope if income_slope > ZERO else None
            targets.append({
                "target_kind": "required_calendar_paid_fraction", "case": case.name,
                "capital_basis": case.capital_basis, "capital_eur": case.capital_eur,
                "target_name": target["name"], "capital_recovery_fraction": f,
                "assumed_calendar_paid_fraction": None, "required_calendar_paid_fraction": required,
                "required_host_eur_per_paid_hour": None,
                "feasible_with_configured_online_fraction": required is not None and ZERO <= required <= online,
            })
    paid = dec(config["mac_target_paid_fraction"])
    for basis in ("net", "gross"):
        template = next(case for case in cases if case.name.startswith("mac_") and case.capital_basis == basis)
        power = run(template, paid)["electricity_eur_year"]
        for target in config["recovery_targets"]:
            f = dec(target["numerator"]) / dec(target["denominator"])
            rate = (template.capital_eur * f + power + optional["fixed_payout_eur"] + other) / (hours * paid * multiplier)
            targets.append({
                "target_kind": "required_Mac_host_hourly_rate", "case": "mac_rate_target",
                "capital_basis": basis, "capital_eur": template.capital_eur,
                "target_name": target["name"], "capital_recovery_fraction": f,
                "assumed_calendar_paid_fraction": paid, "required_calendar_paid_fraction": None,
                "required_host_eur_per_paid_hour": rate,
                "feasible_with_configured_online_fraction": None,
            })

    sensitivity = []
    paid = dec(config["sensitivity_paid_fraction"])
    selected = [case for case in cases if case.name in ("pgx_gpuwerk_separate", "pgx_gpuwerk_pair_cluster")
                or (case.name.startswith("mac_") and case.capital_basis == "net")]
    for case in selected:
        key = "pgx" if case.name.startswith("pgx") else "mac"
        for load in inputs[key]["load_w_sensitivity"]:
            changed = replace(case, assets=tuple(replace(a, load_w=dec(load)) for a in case.assets))
            sensitivity.append({"sensitivity": f"active_power_{load}W_each", **run(changed, paid)})
        sensitivity.append({"sensitivity": "additional_unpaid_active", **run(case, paid, paid + dec(config["additional_unpaid_active_fraction"]))})
        cut = replace(case, fleet_host_eur_per_paid_hour=case.fleet_host_eur_per_paid_hour * (ONE - dec(config["rate_haircut_fraction"])))
        sensitivity.append({"sensitivity": "host_rate_haircut", **run(cut, paid)})
        sensitivity.append({"sensitivity": "electricity_price_increase", **run(case, paid, tariff=price * (ONE + dec(config["electricity_price_increase_fraction"])))})
        available = dec(config["reduced_online_fraction"])
        calendar_paid = available * dec(config["listed_paid_fraction_when_reduced_online"])
        sensitivity.append({"sensitivity": "reduced_availability", **run(case, calendar_paid, available=available)})
    return {"scenarios": scenarios, "electricity": electricity, "targets": targets, "sensitivity": sensitivity}


def csv_text(rows):
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({key: (fmt(value, 9) if isinstance(value, D) else "" if value is None else value)
                         for key, value in row.items()})
    return out.getvalue()


def table(headers, rows):
    return "\n".join(["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |"]
                     + ["| " + " | ".join(str(v) for v in row) + " |" for row in rows])


def summary(inputs, config, outputs):
    hours, months = inputs['hours_per_year'], inputs['months_per_year']
    year = inputs['research_date'].split('-')[0]
    available = fmt(dec(inputs['model_policy']['online_fraction_default']) * 100, 2)
    summary_paid = dec(config['mac_target_paid_fraction'])
    summary_percent = fmt(summary_paid * 100, 2)
    sensitivity_percent = fmt(dec(config['sensitivity_paid_fraction']) * 100, 2)
    unpaid_pp = fmt(dec(config['additional_unpaid_active_fraction']) * 100, 2)
    reduced_online = dec(config['reduced_online_fraction'])
    reduced_listed = dec(config['listed_paid_fraction_when_reduced_online'])
    reduced_calendar = reduced_online * reduced_listed
    optional_costs = sum((dec(inputs['model_policy'][k]) for k in (
        'repair_reserve_eur_per_year_default', 'additional_internet_cost_eur_per_year_default',
        'owner_labor_cost_eur_per_year_default')), ZERO)
    lines = ["# Generated financial scenarios", "", f"Research date: {inputs['research_date']}. Reproduce with `python model/calculate.py --write`.", "",
             f"A model year is {hours:,} calendar hours from the chosen start, not the remaining part of {year}. Monthly values are annual / {months}.", "",
             f"Electricity: EUR {inputs['electricity']['eur_per_kwh_gross']}/kWh. Frozen FX: USD {inputs['fx']['usd_per_eur']} per EUR ({inputs['fx']['reference_date']}).",
             "", f"Baseline: online {available}% of calendar hours; active-power fraction equals paid fraction. These fractions are independent inputs in evaluate(); unpaid activity is varied separately in sensitivity.csv. Income tax, tax savings, VAT refunds and resale are outside the model. Optional repairs, labor and extra internet total EUR {fmt(optional_costs)}/year.",
             "", f"Revenue reversals: {fmt(dec(config['host_revenue_reversal_fraction']) * 100)}%. Payout fee: {fmt(dec(config['payout_fee_fraction_of_unreversed_revenue']) * 100)}% of unreversed revenue plus EUR {fmt(config['annual_payout_fixed_fee_eur'])}/year. Zero defaults are assumptions, not guaranteed costs.", ""]
    for name, title in (("pgx_gpuwerk_separate", "Two PGXs separately"), ("pgx_gpuwerk_pair_cluster", "Two PGXs as one pair"), ("pgx_legacy_048", "Legacy EUR 0.48/node-hour reproduction")):
        chosen = [r for r in outputs["scenarios"] if r["case"] == name]
        lines += [f"## {title}", "", f"Fleet income per eligible paid hour before optional adjustments: EUR {fmt(chosen[0]['fleet_host_eur_per_paid_hour'], 6)}.", "",
                  table(["Calendar paid", "Host income/year EUR", "Electricity/year EUR", "Contribution/year EUR", "Contribution/month EUR", "Capital recovered", "Simple payback years"],
                        [[fmt(r['calendar_paid_fraction'] * 100, 0) + "%", fmt(r['host_income_before_optional_adjustments_eur_year']), fmt(r['electricity_eur_year']), fmt(r['contribution_eur_year']), fmt(r['contribution_eur_month']), fmt(r['capital_recovered_percent_year']) + "%", fmt(r['simple_payback_years']) or "never at this margin"] for r in chosen]), ""]
    lines += [f"## Mac sensitivities at {summary_percent}% calendar paid", "", "Every rate below is hypothetical. There is no default forecast for the Mac.", "",
              table(["Case", "Contribution/year EUR", "Contribution/month EUR", "Capital recovered", "Payback years"],
                    [[r['case'], fmt(r['contribution_eur_year']), fmt(r['contribution_eur_month']), fmt(r['capital_recovered_percent_year']) + "%", fmt(r['simple_payback_years']) or "never"] for r in outputs['scenarios'] if r['case'].startswith('mac_') and r['calendar_paid_fraction'] == summary_paid]), ""]
    lines += [f"## Hypothetical mixed fleet at {summary_percent}% calendar paid", "", "Two separately rented PGXs plus one Mac. The Mac rate and identical utilization across all assets are imposed assumptions.", "",
              table(["Case", "Contribution/year EUR", "Contribution/month EUR", "Capital recovered"],
                    [[r['case'], fmt(r['contribution_eur_year']), fmt(r['contribution_eur_month']), fmt(r['capital_recovered_percent_year']) + "%"] for r in outputs['scenarios'] if r['case'].startswith('mixed_') and r['calendar_paid_fraction'] == summary_paid]), ""]
    lines += ["## Calendar utilization needed for annual capital recovery", "",
              table(["Case", "Target", "Required paid", f"Feasible <={available}% online"],
                    [[r['case'], r['target_name'], fmt(r['required_calendar_paid_fraction'] * 100) + "%" if r['required_calendar_paid_fraction'] is not None else "unreachable", r['feasible_with_configured_online_fraction']] for r in outputs['targets'] if r['case'] in ('pgx_gpuwerk_separate', 'pgx_gpuwerk_pair_cluster')]), ""]
    lines += [f"## Mac rate needed at {summary_percent}% calendar paid", "", "Required rate is after marketplace share and before the optional payout/reversal adjustments stated above.", "",
              table(["Capital basis", "Target", "Required EUR/paid-hour"],
                    [[r['capital_basis'], r['target_name'], fmt(r['required_host_eur_per_paid_hour'], 6)] for r in outputs['targets'] if r['target_kind'] == 'required_Mac_host_hourly_rate']), ""]
    lines += ["## PGX sensitivity examples", "", f"Except reduced availability, cases use {sensitivity_percent}% calendar paid. Unpaid-active adds {unpaid_pp} percentage points of load without income. Rate haircut is {fmt(dec(config['rate_haircut_fraction']) * 100)}%; electricity price increase is {fmt(dec(config['electricity_price_increase_fraction']) * 100)}%.",
              "", f"Reduced availability means online {fmt(reduced_online * 100)}% × paid {fmt(reduced_listed * 100)}% of listed hours = paid {fmt(reduced_calendar * 100)}% of calendar hours. Unavailable hours assume off-state draw of {config['off_w_per_device']} W/device. This is powered-off time, not owner personal-use time; electricity consumed by personal work must be added separately.", "",
              table(["Change", "Paid", "Active", "Online", "Electricity/year EUR", "Contribution/year EUR"],
                    [[r['sensitivity'], fmt(r['calendar_paid_fraction'] * 100, 0) + "%", fmt(r['calendar_active_fraction'] * 100, 0) + "%", fmt(r['online_fraction'] * 100, 0) + "%", fmt(r['electricity_eur_year']), fmt(r['contribution_eur_year'])] for r in outputs['sensitivity'] if r['case'] == 'pgx_gpuwerk_separate']), "",
              "## Interpretation limits", "", "Simple payback assumes an unchanged annual contribution forever; it is not a forecast. Negative recovery means electricity and optional expenses exceed receipts, not that any purchase cost was recovered. Price changes, machine acceptance, unbilled activity, forfeiture, downtime and bank settlement can all change outcomes. Adapter ratings in the power sensitivities are upper stress assumptions, not measured consumption. CSVs preserve nine decimal places for reproducibility; platform invoice rounding and real FX can differ.", ""]
    return "\n".join(lines)


def self_test():
    """Independent numeric boundaries and economic invariants, not snapshot tests."""
    asset = Asset("PGX", 2, D(40), D(150), ZERO)
    c = Case("test", "user", D(10900), D('.96'), (asset,), "test")
    args = (D(8760), D(12), D('.2994'))
    idle = evaluate(c, *args, ONE, ZERO, ZERO)
    assert idle['electricity_eur_year'] == D('209.81952')
    full = evaluate(c, *args, ONE, ONE, ONE)
    assert full['electricity_eur_year'] == D('786.8232')
    half = evaluate(c, *args, ONE, D('.5'), D('.5'))
    assert half['contribution_eur_year'] == D('3706.47864')
    assert idle['simple_payback_years'] is None
    off = evaluate(c, *args, ZERO, ZERO, ZERO)
    assert off['electricity_kwh_year'] == ZERO
    # Billed idle/hold time is allowed: paid occupancy need not be active load.
    hold = evaluate(c, *args, ONE, D('.5'), D('.2'))
    assert hold['host_income_before_optional_adjustments_eur_year'] == half['host_income_before_optional_adjustments_eur_year']
    assert hold['electricity_eur_year'] < half['electricity_eur_year']
    # A two-node cluster rate is a fleet rate, not twice the pair price.
    cluster = replace(c, fleet_host_eur_per_paid_hour=D('1.253'))
    assert evaluate(cluster, D(1), D(1), ZERO, ONE, ONE, ONE)['receipts_after_adjustments_eur_year'] == D('1.253')
    for online, paid, active in ((D('.4'), D('.5'), D('.2')), (ONE, ZERO, D('1.01')), (D('-0.1'), ZERO, ZERO)):
        try:
            evaluate(c, *args, online, paid, active)
        except ValueError:
            pass
        else:
            raise AssertionError('Invalid fractions accepted')
    # 10% reversal then 5% payout charge, and EUR1 fixed fee.
    adjusted = evaluate(replace(c, fleet_host_eur_per_paid_hour=D(100)), D(1), D(1), ZERO,
                        ONE, ONE, ONE, reversal_fraction=D('.1'), payout_fraction=D('.05'), fixed_payout_eur=ONE)
    assert adjusted['receipts_after_adjustments_eur_year'] == D('84.5')
    # Changing scenario controls must change both figures and generated labels.
    inputs = read_json(ROOT / 'data' / 'inputs.json')
    config = read_json(ROOT / 'model' / 'scenario_config.json')
    inputs['model_policy']['online_fraction_default'] = D('.8')
    config['calendar_paid_fractions'] = [ZERO, D('.25'), D('.5'), D('.8')]
    config['mac_target_paid_fraction'] = D('.35')
    config['sensitivity_paid_fraction'] = D('.25')
    config['additional_unpaid_active_fraction'] = D('.05')
    config['reduced_online_fraction'] = D('.4')
    config['listed_paid_fraction_when_reduced_online'] = D('.5')
    outputs = build_outputs(inputs, config)
    report = summary(inputs, config, outputs)
    assert 'Baseline: online 80.00%' in report
    assert 'Mac sensitivities at 35.00%' in report
    assert 'adds 5.00 percentage points' in report
    assert 'online 40.00% × paid 50.00%' in report
    assert any(r['case'].startswith('mac_') and r['calendar_paid_fraction'] == D('.35') for r in outputs['scenarios'])
    print('Passed arithmetic, fraction, hold-time, cluster-unit, fee and configurable-report checks.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path, default=ROOT / 'data' / 'inputs.json')
    parser.add_argument('--config', type=Path, default=ROOT / 'model' / 'scenario_config.json')
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return
    inputs, config = read_json(args.inputs), read_json(args.config)
    outputs = build_outputs(inputs, config)
    report = summary(inputs, config, outputs)
    if args.write:
        for name, rows in outputs.items():
            path = ROOT / 'data' / f'{name}.csv'
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(csv_text(rows), encoding='utf-8')
            print(f'Wrote {path.relative_to(ROOT)} ({len(rows)} rows)')
        (ROOT / 'model' / 'RESULTS.md').write_text(report, encoding='utf-8')
        print('Wrote model/RESULTS.md')
    else:
        print(report)


if __name__ == '__main__':
    main()
