#!/usr/bin/env python3
"""Conditional Mac mini economics; standard-library Decimal, no qualification claim.

Run --self-test, --write (CSV and Markdown), or no option to print the report.
Only mac-mini-* outputs are written; the existing baseline model is unchanged.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
from decimal import Decimal as D, ROUND_HALF_UP, getcontext
from pathlib import Path

getcontext().prec = 36
ROOT = Path(__file__).resolve().parent
ZERO, ONE = D(0), D(1)
FIELDS = [
    "case", "hardware", "job_class", "admission_status", "hypothetical_slots",
    "availability_hours_per_day", "annual_window_hours", "paid_fraction",
    "annual_paid_job_hours", "power_model", "monthly_maintenance_allowance_eur",
    "host_usd_per_paid_job_hour", "host_eur_per_paid_job_hour",
    "annual_income_eur", "annual_energy_kwh", "annual_electricity_eur",
    "annual_maintenance_allowance_eur", "annual_margin_before_allowance_eur",
    "annual_margin_after_allowance_eur", "capital_gross_eur",
    "capital_arithmetic_net_eur", "annual_gross_recovery_pct",
    "annual_arithmetic_net_recovery_pct", "gross_payback_years",
    "arithmetic_net_payback_years", "operating_zero_margin_paid_fraction",
    "one_year_gross_required_paid_fraction", "one_year_net_required_paid_fraction",
    "three_year_gross_required_paid_fraction"
]


def load_inputs() -> dict:
    return json.loads((ROOT / "mac-mini-inputs.json").read_text(), parse_float=D, parse_int=D)


def check_inputs(cfg: dict) -> None:
    for key in ("hours_per_year", "usd_per_eur_frozen"):
        if D(cfg[key]) <= ZERO:
            raise ValueError(f"{key} must be positive")
    if D(cfg["electricity_eur_per_kwh_gross"]) < ZERO or D(cfg["vat_fraction_for_arithmetic_comparison"]) < ZERO:
        raise ValueError("Negative tariff or VAT fraction")
    for hw in cfg["hardware"].values():
        if sum(D(x) for x in hw["price_components_eur_gross"].values()) != D(hw["capital_eur_gross"]):
            raise ValueError("Price components do not match observed total")
        if not ZERO <= D(hw["idle_w_reference"]) <= D(hw["illustrative_active_w"]) <= D(hw["max_w_reference"]):
            raise ValueError("Invalid power assumptions")
    for item in cfg["job_classes"].values():
        if D(item["host_usd_per_paid_job_hour"]) <= ZERO:
            raise ValueError("Host rate must be positive")


def calculate(cfg: dict, case: dict, hours: D, paid: D, monthly: D, power: str) -> dict:
    hours, paid, monthly = D(hours), D(paid), D(monthly)
    if not ZERO < hours <= D(24) or not ZERO <= paid <= ONE or monthly < ZERO:
        raise ValueError("Invalid availability, paid fraction or allowance")
    hw = cfg["hardware"][case["hardware"]]
    job = cfg["job_classes"][case["job_class"]]
    window = D(cfg["hours_per_year"]) * hours / D(24)
    rate_usd = D(job["host_usd_per_paid_job_hour"])
    rate = rate_usd / D(cfg["usd_per_eur_frozen"])
    tariff = D(cfg["electricity_eur_per_kwh_gross"])
    if power == "weighted_active_idle":
        fixed_kwh = window * D(hw["idle_w_reference"]) / D(1000)
        variable_kwh = window * (D(hw["illustrative_active_w"]) - D(hw["idle_w_reference"])) / D(1000)
    elif power == "max_throughout_window":
        fixed_kwh = window * D(hw["max_w_reference"]) / D(1000)
        variable_kwh = ZERO
    else:
        raise ValueError("Unknown power model")
    income = window * rate * paid  # Exactly one hypothetical paid slot.
    kwh = fixed_kwh + variable_kwh * paid  # One physical Mac, counted once.
    electricity = kwh * tariff
    allowance = D(12) * monthly
    margin = income - electricity - allowance
    gross = D(hw["capital_eur_gross"])
    net = gross / (ONE + D(cfg["vat_fraction_for_arithmetic_comparison"]))
    slope = window * rate - variable_kwh * tariff
    fixed_cost = fixed_kwh * tariff + allowance

    def target(capital: D, years: D = ONE) -> D | None:
        return (capital / years + fixed_cost) / slope if slope > ZERO else None

    return dict(case=case["id"], hardware=case["hardware"], job_class=case["job_class"],
        admission_status="unverified", hypothetical_slots=ONE,
        availability_hours_per_day=hours, annual_window_hours=window, paid_fraction=paid,
        annual_paid_job_hours=window*paid, power_model=power,
        monthly_maintenance_allowance_eur=monthly, host_usd_per_paid_job_hour=rate_usd,
        host_eur_per_paid_job_hour=rate, annual_income_eur=income, annual_energy_kwh=kwh,
        annual_electricity_eur=electricity, annual_maintenance_allowance_eur=allowance,
        annual_margin_before_allowance_eur=income-electricity,
        annual_margin_after_allowance_eur=margin, capital_gross_eur=gross,
        capital_arithmetic_net_eur=net, annual_gross_recovery_pct=margin/gross*100,
        annual_arithmetic_net_recovery_pct=margin/net*100,
        gross_payback_years=gross/margin if margin > ZERO else None,
        arithmetic_net_payback_years=net/margin if margin > ZERO else None,
        operating_zero_margin_paid_fraction=target(ZERO),
        one_year_gross_required_paid_fraction=target(gross),
        one_year_net_required_paid_fraction=target(net),
        three_year_gross_required_paid_fraction=target(gross, D(3)))


def all_rows(cfg: dict) -> list[dict]:
    return [calculate(cfg, case, h, u, m, p)
            for case in cfg["cases"] for h in cfg["availability_hours_per_day"]
            for u in cfg["paid_fraction_of_availability"]
            for m in cfg["monthly_maintenance_allowance_eur"] for p in cfg["power_models"]]


def fmt(value: D | None, places: int = 2) -> str:
    if value is None:
        return "no finite payback"
    return f"{value.quantize(D(1).scaleb(-places), rounding=ROUND_HALF_UP):,.{places}f}"


def pct(value: D | None) -> str:
    if value is None:
        return "unattainable"
    return fmt(value*100, 1) + "%" + (" (unattainable)" if value > ONE else "")


def label(cfg: dict, case: dict) -> str:
    return ("M6" if case["hardware"] == "m6_32_512" else "Pro") + " / " + cfg["job_classes"][case["job_class"]]["label"]


def report(cfg: dict) -> str:
    s = cfg["sources"]
    headline = [c for c in cfg["cases"] if c["headline"]]
    lines = ["# Mac mini: conditional sensitivity economics", "",
        f"Generated by `mac-mini-calculate.py`; checked {cfg['snapshot_date']}. Inputs: [mac-mini-inputs.json](mac-mini-inputs.json). All combinations: [mac-mini-scenarios.csv](mac-mini-scenarios.csv).", "",
        "## Decision boundary", "",
        "These calculations compare possible job classes; they do not establish that either Mac qualifies, can obtain work, or will receive the quoted rate. The higher RAM configurations replace earlier speculative 24/48 GB slot assumptions. Current resource planning, CPU/RAM reserves, genuinely free SSD capacity for VM images/clones/cache, admission, demand and payout are unverified. A nominal 512 GB or 1 TB SSD does not establish sufficient free disk. Validate the [current planner/setup](" + s['setup_and_planner'] + ") and the platform's basis under the [macOS license](" + s['macos_license'] + ") before buying specifically for hosting.", "",
        "Each case contains exactly one hypothetical slot. M6/small and Pro/large are comparison labels, not eligibility conclusions. The Pro/small and Linux cases show the cost of receiving a lower rate. Cases are alternatives and must not be added together. No simultaneous inference income is counted.", "",
        "## Verified capital and assumed operating inputs", "",
        "Exact configured totals and option increments were observed in the [live Apple Germany configurator](" + s['price'] + ") on 10 December 2026; static search extraction did not provide these totals. Both include standard 2.5 Gbit Ethernet. No trade-in, education discount, paid apps or AppleCare is included.", "",
        "| Hardware | Observed gross EUR | Arithmetic net EUR | Gross price components EUR | Active W assumption | Idle W reference | Max W sensitivity |",
        "| --- | ---: | ---: | --- | ---: | ---: | ---: |"]
    for hw in cfg["hardware"].values():
        gross = D(hw["capital_eur_gross"])
        lines.append(f"| {hw['label']} | {fmt(gross)} | {fmt(gross/(1+D(cfg['vat_fraction_for_arithmetic_comparison'])))} | {' + '.join(hw['price_components_eur_gross'].values())} | {hw['illustrative_active_w']} | {hw['idle_w_reference']} | {hw['max_w_reference']} |")
    lines += ["",
        "Gross capital is the default target. Arithmetic net is gross divided by 1.19, with no VAT refund assumed; electricity remains at the user's gross tariff in both comparisons. [Apple power measurements](" + s['power'] + ") are wall measurements including system/power-supply losses, but are for M6 16 GB/256 GB (4/70 W) and M5 Pro 64 GB/8 TB (6/145 W), not the priced configurations. Active 40/80 W are unmeasured scenarios. The maximum-power case charges the published reference maximum for every offered hour, not a representative CI draw or a guaranteed upper bound.", "",
        f"Frozen inputs: EUR {cfg['electricity_eur_per_kwh_gross']}/kWh, USD {cfg['usd_per_eur_frozen']}/EUR, {cfg['hours_per_year']} hours/year; see the [baseline]({s['baseline_tariff_and_fx']}). A year begins after admission. The [November 2026 host examples]({s['november_host_rates']}) are USD 1.08/hour for macOS 8 CPU/16 GB, USD 2.16 for macOS 12 CPU/32 GB, USD 0.135 for Linux 4 CPU/16 GB and USD 0.27 for Linux 8 CPU/32 GB. They already include the platform share: do not subtract 10% again. [Current rates]({s['current_rates']}) and actual class availability require verification.", "",
        "Maintenance allowances of EUR 0, 10 or 60/month are scenarios, not observed bills or measured owner effort. They subtract EUR 0, 120 or 720 each year. No growth, resale, income taxes, VAT refunds, discounting, setup costs, extra internet/cooling or payout/FX fees are estimated. Existing household standing charges are excluded. Other costs reduce the result; avoid double counting costs later covered by an allowance.", "",
        "## Formula and interpretation", "",
        "Let H = 8760 × availability_hours_per_day / 24, u = paid job-hours/H, r = host USD/job-hour / 1.0855, t = 0.2994 and M = monthly allowance. For the weighted case, E(u) = H × [idle_W + u × (active_W − idle_W)] × t / 1000. Annual margin A(u) = H × u × r − E(u) − 12M. For the maximum sensitivity, E(u) = H × max_W × t / 1000, independent of u. Power is counted once for the physical Mac, including every unpaid offered hour. Power outside the offered window is excluded from this incremental model, not assumed physically zero.", "",
        "The weighted case assumes active draw only during paid time and idle draw otherwise. Unpaid boot, teardown, inference reservations or background work can consume more power. Paid occupancy includes queue/drain losses and is not CPU utilization or a demand forecast. Gross payback = gross capital/A(u) only when A(u)>0. Zero operating margin solves A(u)=0; one-year recovery solves A(u)=capital; three-year recovery solves A(u)=gross capital/3 with unchanged assumptions. A required occupancy over 100% is unattainable. Net targets change only the capital denominator.", "",
        "## Main scenarios: weighted power, no maintenance allowance", "",
        "| Hypothetical case | Offered h/day | Paid occupancy | Income/year EUR | Electricity/year EUR | Margin/year EUR | Gross payback years | Arithmetic-net payback years |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for c in headline:
        for h in cfg["availability_hours_per_day"]:
            for u in cfg["paid_fraction_of_availability"]:
                if u == ZERO:
                    continue
                r = calculate(cfg, c, h, u, ZERO, "weighted_active_idle")
                lines.append(f"| {label(cfg,c)} | {fmt(h,0)} | {pct(u)} | {fmt(r['annual_income_eur'])} | {fmt(r['annual_electricity_eur'])} | {fmt(r['annual_margin_after_allowance_eur'])} | {fmt(r['gross_payback_years'])} | {fmt(r['arithmetic_net_payback_years'])} |")
    lines += ["", "## Paid occupancy targets, including maintenance allowance", "",
        "Weighted active/idle power. The operating threshold only covers power and the stated allowance; it does not recover the purchase price.", "",
        "| Hypothetical case | Offered h/day | Allowance EUR/month | Operating zero margin | 1-year gross recovery | 1-year arithmetic-net recovery | 3-year gross recovery |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for c in headline:
        for h in cfg["availability_hours_per_day"]:
            for m in cfg["monthly_maintenance_allowance_eur"]:
                r = calculate(cfg,c,h,ZERO,m,"weighted_active_idle")
                lines.append(f"| {label(cfg,c)} | {fmt(h,0)} | {fmt(m,0)} | {pct(r['operating_zero_margin_paid_fraction'])} | {pct(r['one_year_gross_required_paid_fraction'])} | {pct(r['one_year_net_required_paid_fraction'])} | {pct(r['three_year_gross_required_paid_fraction'])} |")
    lines += ["", "## Lower-rate class sensitivities", "",
        "Weighted power and EUR 0/month allowance. These alternatives are not guaranteed admissions either. The CSV also contains EUR 10/60 monthly allowances and maximum-power cases for every class.", "",
        "| Hypothetical case | Offered h/day | Margin at 25% EUR/year | Margin at 50% EUR/year | Gross payback at 50%, years | 1-year gross occupancy | 3-year gross occupancy |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for c in cfg["cases"]:
        if c["headline"]:
            continue
        for h in cfg["availability_hours_per_day"]:
            a = calculate(cfg,c,h,D('.25'),ZERO,"weighted_active_idle")
            b = calculate(cfg,c,h,D('.5'),ZERO,"weighted_active_idle")
            lines.append(f"| {label(cfg,c)} | {fmt(h,0)} | {fmt(a['annual_margin_after_allowance_eur'])} | {fmt(b['annual_margin_after_allowance_eur'])} | {fmt(b['gross_payback_years'])} | {pct(b['one_year_gross_required_paid_fraction'])} | {pct(b['three_year_gross_required_paid_fraction'])} |")
    lines += ["", "## Maximum reference power for the full offered window", "",
        "Holds M6 at 70 W or Pro at 145 W even while unpaid. This is a separate sensitivity, not an observed CI workload. The power cost is independent of paid occupancy.", "",
        "| Hypothetical case | Offered h/day | Allowance EUR/month | Electricity/year EUR | Operating zero margin | 1-year gross recovery | 1-year arithmetic-net recovery | 3-year gross recovery |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for c in headline:
        for h in cfg["availability_hours_per_day"]:
            for m in cfg["monthly_maintenance_allowance_eur"]:
                r = calculate(cfg,c,h,ZERO,m,"max_throughout_window")
                lines.append(f"| {label(cfg,c)} | {fmt(h,0)} | {fmt(m,0)} | {fmt(r['annual_electricity_eur'])} | {pct(r['operating_zero_margin_paid_fraction'])} | {pct(r['one_year_gross_required_paid_fraction'])} | {pct(r['one_year_net_required_paid_fraction'])} | {pct(r['three_year_gross_required_paid_fraction'])} |")
    lines += ["", "## Zero paid work: no finite payback", "",
        "At 0% paid occupancy revenue is zero. These annual margins are losses, excluding purchase cost. A waitlist or no admitted jobs can produce this result even if the machine remains online.", "",
        "| Hardware | Offered h/day | Power case | EUR/year, no allowance | EUR/year, EUR 10/month allowance | EUR/year, EUR 60/month allowance |",
        "| --- | ---: | --- | ---: | ---: | ---: |"]
    for c in headline:
        for h in cfg["availability_hours_per_day"]:
            for p in cfg["power_models"]:
                values = [calculate(cfg,c,h,ZERO,m,p)['annual_margin_after_allowance_eur'] for m in cfg['monthly_maintenance_allowance_eur']]
                lines.append(f"| {'M6' if c['hardware']=='m6_32_512' else 'Pro'} | {fmt(h,0)} | {p} | " + " | ".join(fmt(v) for v in values) + " |")
    lines += ["", "## Reproduce", "", "```sh", "python3 mac-mini-calculate.py --self-test", "python3 mac-mini-calculate.py --write", "```", "",
        "Edit mac-mini-inputs.json and regenerate both outputs together. CSV amounts retain nine decimal places; report values are rounded for display. Blank CSV payback means no finite payback, not zero years. The original model and its inputs are untouched.", ""]
    return "\n".join(lines)


def self_test(cfg: dict) -> None:
    # Independent fixed fixtures catch unit, VAT, idle-energy and target mistakes.
    m6, pro = cfg["cases"][:2]
    a = calculate(cfg,m6,D(12),D('.5'),ZERO,'weighted_active_idle')
    assert a['annual_paid_job_hours'] == D(2190)
    assert a['annual_energy_kwh'] == D('96.36')
    assert a['annual_electricity_eur'] == D('28.850184')
    assert abs(a['annual_income_eur'] - D('2365.2')/D('1.0855')) < D('1e-25')
    assert abs(a['capital_arithmetic_net_eur']*D('1.19')-D(1709)) < D('1e-25')
    z = calculate(cfg,m6,D(12),ZERO,D(10),'weighted_active_idle')
    assert z['annual_electricity_eur'] == D('5.245488')
    assert z['annual_margin_after_allowance_eur'] == D('-125.245488')
    assert z['gross_payback_years'] is None
    p = calculate(cfg,pro,D(12),D('.5'),ZERO,'weighted_active_idle')
    assert p['annual_energy_kwh'] == D('188.34')
    assert p['annual_electricity_eur'] == D('56.388996')
    assert abs(p['annual_income_eur'] - a['annual_income_eur']*2) < D('1e-25')
    x = calculate(cfg,m6,D(12),ZERO,ZERO,'max_throughout_window')
    y = calculate(cfg,pro,D(12),D('.65'),ZERO,'max_throughout_window')
    assert x['annual_electricity_eur'] == D('91.79604')
    assert y['annual_electricity_eur'] == D('190.14894')
    for case in cfg['cases']:
        for power in cfg['power_models']:
            r = calculate(cfg,case,D(24),D('.5'),D(60),power)
            for key, capital in [('operating_zero_margin_paid_fraction',ZERO),
                                 ('one_year_gross_required_paid_fraction',r['capital_gross_eur']),
                                 ('one_year_net_required_paid_fraction',r['capital_arithmetic_net_eur']),
                                 ('three_year_gross_required_paid_fraction',r['capital_gross_eur']/3)]:
                u = r[key]
                if u is not None and u <= ONE:
                    t = calculate(cfg,case,D(24),u,D(60),power)
                    assert abs(t['annual_margin_after_allowance_eur']-capital) < D('1e-24')
            low = calculate(cfg,case,D(12),D('.25'),ZERO,power)
            high = calculate(cfg,case,D(24),D('.25'),ZERO,power)
            assert abs(high['annual_margin_after_allowance_eur']-low['annual_margin_after_allowance_eur']*2) < D('1e-24')
    for h,u,m in [(0,'.5',0),(25,'.5',0),(12,'1.1',0),(12,'-.1',0),(12,'.5',-1)]:
        try:
            calculate(cfg,m6,D(h),D(u),D(m),'weighted_active_idle')
        except ValueError:
            pass
        else:
            raise AssertionError('Invalid inputs accepted')
    assert len(all_rows(cfg)) == 360
    print('Passed fixed arithmetic fixtures, one-Mac energy, zero-work loss, VAT comparison, target substitution and boundary checks.')


def csv_value(value: object) -> str:
    if value is None:
        return ''
    if isinstance(value,D):
        return format(value.quantize(D('.000000001'),rounding=ROUND_HALF_UP),'f').rstrip('0').rstrip('.')
    return str(value)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test',action='store_true')
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    cfg = load_inputs()
    check_inputs(cfg)
    if args.self_test:
        self_test(cfg)
    if args.write:
        rows = all_rows(cfg)
        output = io.StringIO(newline='')
        writer = csv.DictWriter(output,fieldnames=FIELDS,lineterminator='\n')
        writer.writeheader()
        writer.writerows({k:csv_value(v) for k,v in row.items()} for row in rows)
        (ROOT/'mac-mini-scenarios.csv').write_text(output.getvalue())
        (ROOT/'mac-mini-results.md').write_text(report(cfg))
        print(f'Wrote {len(rows)} rows to mac-mini-scenarios.csv and mac-mini-results.md')
    elif not args.self_test:
        print(report(cfg),end='')


if __name__ == '__main__':
    main()
