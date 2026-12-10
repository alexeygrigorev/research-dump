#!/usr/bin/env python3
"""Flexible-use scenarios. Standard library only; all financial math is Decimal.

Run --self-test, --write (CSV plus Markdown), or no flag to print Markdown.
Prices, power and occupancy remain scenarios; permission and demand are gates.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
from decimal import Decimal as D, ROUND_CEILING, ROUND_HALF_UP, getcontext
from pathlib import Path

getcontext().prec = 36
ROOT = Path(__file__).resolve().parent
ONE, ZERO, HUNDRED = D(1), D(0), D(100)
FIELDS = [
    "section", "case", "free_hours_day", "paid_fraction", "units",
    "host_eur_per_unit_hour", "annual_income_eur", "annual_power_eur",
    "annual_margin_eur", "capital_basis_eur", "recovery_pct",
    "required_value", "required_unit", "fee_fraction",
]


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(), parse_float=D, parse_int=D)


def inputs() -> tuple[dict, dict]:
    cfg = read_json(ROOT / "model-inputs.json")
    return read_json(ROOT / cfg["baseline_file"]), cfg


def check_window(hours: D, paid: D = ONE) -> None:
    if not ZERO < hours <= D(24) or not ZERO <= paid <= ONE:
        raise ValueError("Hours must be in (0,24] and paid fraction in [0,1]")


def annual_window(base: dict, hours: D) -> D:
    check_window(hours)
    return D(base["hours_per_year"]) * hours / D(24)


def power_cost(base: dict, hours: D, watts: D) -> D:
    if watts < ZERO:
        raise ValueError("Power cannot be negative")
    return annual_window(base, hours) * watts / D(1000) * D(base["electricity"]["eur_per_kwh_gross"])


def pgx(base: dict, hours: D, paid: D) -> dict:
    check_window(hours, paid)
    n = D(base["pgx"]["quantity"])
    cap = D(base["pgx"]["purchase_cost_eur_user_basis"])
    rate = D(base["gpuwerk"]["single_renter_usd_per_hour"]) * D(base["gpuwerk"]["standard_host_share"]) / D(base["fx"]["usd_per_eur"])
    idle, busy = D(base["pgx"]["idle_w_assumption"]), D(base["pgx"]["load_w_assumption"])
    energy = n * power_cost(base, hours, idle + (busy - idle) * paid)
    income = n * annual_window(base, hours) * paid * rate
    target_rate = (cap + energy) / (n * annual_window(base, hours) * paid) if paid else None
    return dict(income=income, power=energy, margin=income-energy, cap=cap,
                recovery=(income-energy)/cap*HUNDRED, rate=rate, required=target_rate, units=n)


def ci(base: dict, cfg: dict, case: dict, hours: D, paid: D) -> dict:
    check_window(hours, paid)
    slots = D(case["slots"])
    if slots not in (ONE, D(2)):
        raise ValueError("This supplement models one or two macOS slots")
    rate = D(cfg["mac_ci"]["host_usd_per_slot_hour_" + case["class"]]) / D(base["fx"]["usd_per_eur"])
    # One physical Mac: constant whole-window power, never multiplied by slot count.
    energy = power_cost(base, hours, D(cfg["mac_ci"]["window_power_w"]))
    capacity_income = slots * annual_window(base, hours) * rate
    income = capacity_income * paid
    result = dict(income=income, power=energy, margin=income-energy, rate=rate, units=slots)
    for basis in ("net", "gross"):
        cap = D(base["mac"]["purchase_cost_eur_" + basis])
        result[basis] = dict(cap=cap, recovery=(income-energy)/cap*HUNDRED,
                             required=(cap+energy)/capacity_income)
    return result


def pearl(base: dict, cfg: dict, hours: D, fee: D) -> dict:
    check_window(hours)
    if not ZERO <= fee < ONE:
        raise ValueError("Fee must be in [0,1)")
    n = D(base["pgx"]["quantity"])
    cap = D(base["pgx"]["purchase_cost_eur_user_basis"])
    gross = n * D(cfg["pearl"]["gross_usd_per_node_year_at_24h"]) / D(base["fx"]["usd_per_eur"]) * hours / D(24)
    income = gross * (ONE-fee)
    energy = n * power_cost(base, hours, D(cfg["pearl"]["wall_power_w"]))
    return dict(income=income, power=energy, margin=income-energy, cap=cap,
                recovery=(income-energy)/cap*HUNDRED, units=n)


def project(base: dict, cfg: dict) -> dict:
    p = cfg["project"]
    cash = D(p["price_eur"]) * (ONE-D(p["platform_fee_fraction"])) - D(p["direct_cost_eur"])
    labor = D(p["owner_hours"]) * D(p["owner_hour_value_eur"])
    surplus = cash-labor
    pgx_cap = D(base["pgx"]["purchase_cost_eur_user_basis"])
    targets = {"pgx_pair": pgx_cap,
               "combined_mac_net": pgx_cap + D(base["mac"]["purchase_cost_eur_net"]),
               "combined_mac_gross": pgx_cap + D(base["mac"]["purchase_cost_eur_gross"])}
    counts = {}
    for name, cap in targets.items():
        counts[name] = {"cap": cap,
            "before_labor": (cap/cash).to_integral_value(rounding=ROUND_CEILING) if cash>0 else None,
            "after_labor": (cap/surplus).to_integral_value(rounding=ROUND_CEILING) if surplus>0 else None}
    return dict(cash=cash, labor=labor, surplus=surplus, counts=counts)


def fmt(value: D | None, places: int = 2) -> str:
    if value is None:
        return "not finite"
    return f"{value.quantize(D(1).scaleb(-places), rounding=ROUND_HALF_UP):,.{places}f}"


def fraction(value: D, places: int = 1) -> str:
    return fmt(value*HUNDRED, places) + "%"


def csv_number(value: object) -> str:
    if value is None:
        return ""
    if isinstance(value, D):
        return format(value.quantize(D("0.000000001"), rounding=ROUND_HALF_UP), "f").rstrip("0").rstrip(".")
    return str(value)


def make_rows(base: dict, cfg: dict) -> list[dict]:
    rows = []
    for h in cfg["free_hours_per_day"]:
        for u in cfg["paid_fraction_of_free_capacity"]:
            r = pgx(base,h,u)
            rows.append(dict(section="pgx",case="pair_comparator",free_hours_day=h,paid_fraction=u,
                units=r["units"],host_eur_per_unit_hour=r["rate"],annual_income_eur=r["income"],
                annual_power_eur=r["power"],annual_margin_eur=r["margin"],capital_basis_eur=r["cap"],
                recovery_pct=r["recovery"],required_value=r["required"],required_unit="EUR_per_paid_node_hour"))
    for case in cfg["mac_ci"]["cases"]:
        for h in cfg["free_hours_per_day"]:
            for u in cfg["paid_fraction_of_free_capacity"]:
                r = ci(base,cfg,case,h,u)
                # Both denominators explicitly recorded; duplicate figures do not represent two Macs.
                for basis in ("net","gross"):
                    rows.append(dict(section="mac_ci",case=case["name"]+"_"+basis,free_hours_day=h,
                        paid_fraction=u,units=r["units"],host_eur_per_unit_hour=r["rate"],
                        annual_income_eur=r["income"],annual_power_eur=r["power"],annual_margin_eur=r["margin"],
                        capital_basis_eur=r[basis]["cap"],recovery_pct=r[basis]["recovery"],
                        required_value=r[basis]["required"],required_unit="paid_slot_fraction_for_one_year"))
    for h in cfg["free_hours_per_day"]:
        for fee in cfg["pearl"]["fee_fractions"]:
            r = pearl(base,cfg,h,fee)
            rows.append(dict(section="pearl",case="pair_frozen_snapshot",free_hours_day=h,paid_fraction=ONE,
                units=r["units"],annual_income_eur=r["income"],annual_power_eur=r["power"],
                annual_margin_eur=r["margin"],capital_basis_eur=r["cap"],recovery_pct=r["recovery"],fee_fraction=fee))
    p = project(base,cfg)
    for name,t in p["counts"].items():
        for mode in ("before_labor","after_labor"):
            rows.append(dict(section="project",case=name+"_"+mode,units=ONE,
                capital_basis_eur=t["cap"],required_value=t[mode],required_unit="completed_projects",
                fee_fraction=D(cfg["project"]["platform_fee_fraction"])))
    return rows


def make_report(base: dict, cfg: dict) -> str:
    lines = ["# Flexible-use financial scenarios", "", "Generated by `calculate.py`; snapshot " + cfg["snapshot_date"] + ".", "",
        "## Scope and limits", "",
        "These are conditional calculations, not income forecasts. Read [model-inputs.json](model-inputs.json) for provenance and [scenarios.csv](scenarios.csv) for every row. Power is unmeasured. Published Mac CI rates are dated November 2026; current signed-in prices, admission, demand, payout and the macOS licensing basis remain unresolved. Public [sandbox activity](darkbloom-ci-snapshot.json) establishes execution, not paid per-host occupancy. Current 4-core workloads have unverified host rates; they are not assigned the November 8-core rate here. No automatic one-year payback is established.", "",
        f"Baseline electricity EUR {base['electricity']['eur_per_kwh_gross']}/kWh gross; frozen FX USD {base['fx']['usd_per_eur']}/EUR; a {fmt(D(base['hours_per_year']),0)}-hour year. PGX cost EUR {fmt(D(base['pgx']['purchase_cost_eur_user_basis']))} for the pair; Mac EUR {fmt(D(base['mac']['purchase_cost_eur_net']))} net or EUR {fmt(D(base['mac']['purchase_cost_eur_gross']))} gross. The PGX VAT basis is unverified. No taxes, VAT refund, resale, standing charge, repairs or additional internet are modelled.", "",
        "Free windows include all paid work, unpaid waiting and drain before personal use. Electricity outside them belongs to personal use and is excluded, without assuming the machine is off. Paid fraction means paid unit-hours divided by available unit-hours. Extra payout/FX fees reduce these results; zero is used here. A full year begins after onboarding/delivery.", "",
        "## PGX: compare the baseline price under limited availability", "",
        f"The GPUwerk rate is an economic comparator only: its [active-rental obligations](https://gpuwerk.com/legal/partner-agreement/) do not establish that these daily windows are operationally allowed. The {base['pgx']['quantity']} nodes are counted together; power inside a window is {base['pgx']['idle_w_assumption']} W idle / {base['pgx']['load_w_assumption']} W active per node. The target rate is host income after platform share for each paid node-hour, needed to recover the pair in one year. Price, tariff and capital inputs come from the [baseline](../data/inputs.json).", "",
        "| Free h/day | Paid fraction | Pair income/year EUR | Pair power/year EUR | Pair margin/year EUR | Recovery | Required host EUR/node-hour for 1 year |",
        "| ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for h in cfg["free_hours_per_day"]:
        for u in cfg["paid_fraction_of_free_capacity"]:
            r=pgx(base,h,u)
            lines.append(f"| {fmt(h,0)} | {fraction(u,0)} | {fmt(r['income'])} | {fmt(r['power'])} | {fmt(r['margin'])} | {fmt(r['recovery'],1)}% | {fmt(r['required'],3)} |")
    lines += ["", "## Mac CI: 12 free hours/day", "",
        f"[Published host rates]({cfg['mac_ci']['price_source']}) already include the 10% platform share. One small slot earns USD {cfg['mac_ci']['host_usd_per_slot_hour_small']}/busy slot-hour; one large slot USD {cfg['mac_ci']['host_usd_per_slot_hour_large']}. Two large jobs are conditional on actual resource admission and scheduler placement. Slot count is capacity, not evidence that jobs arrive. No Linux or simultaneous inference income is added.", "",
        f"Power is a deliberately conservative illustrative {cfg['mac_ci']['window_power_w']} W for the entire free window, even while unfilled; not multiplied by slots and not a measured upper bound. [Disable long agent sessions]({cfg['mac_ci']['setup_source']}) to limit accepted CI execution to 60 minutes; boot, shutdown and teardown can add release time. CI queue, boot and teardown count against achievable paid fraction. Verify [current rates]({cfg['mac_ci']['current_rates_source']}) and the relevant [Apple license]({cfg['mac_ci']['apple_license_source']}) before treating this as an available revenue route.", "",
        "| Capacity case | Paid slot fraction | Income/year EUR | Power/year EUR | Margin/year EUR | Mac net recovery | Mac gross recovery |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for case in cfg["mac_ci"]["cases"]:
        for u in cfg["paid_fraction_of_free_capacity"]:
            r=ci(base,cfg,case,D(12),u)
            lines.append(f"| {case['name']} | {fraction(u,0)} | {fmt(r['income'])} | {fmt(r['power'])} | {fmt(r['margin'])} | {fmt(r['net']['recovery'],1)}% | {fmt(r['gross']['recovery'],1)}% |")
    lines += ["", "## Mac CI: paid slot occupancy needed for one-year recovery", "",
        "A value above 100% is impossible within that window at the assumed rate. A lower value is a target to validate, not evidence of demand. Occupancy averages all offered slots; two slots each at 65% means 1.3 paid slot-hours per available clock-hour.", "",
        "| Capacity case | Free h/day | Power/year EUR | Required paid occupancy, net basis | Required paid occupancy, gross basis |",
        "| --- | ---: | ---: | ---: | ---: |"]
    for case in cfg["mac_ci"]["cases"]:
        for h in cfg["free_hours_per_day"]:
            r=ci(base,cfg,case,h,ONE)
            lines.append(f"| {case['name']} | {fmt(h,0)} | {fmt(r['power'])} | {fraction(r['net']['required'])} | {fraction(r['gross']['required'])} |")
    lines += ["", "## Pearl: frozen snapshot, two PGXs", "",
        f"Frozen [Kryptex snapshot]({cfg['pearl']['source']}) gross USD {cfg['pearl']['gross_usd_per_node_year_at_24h']}/node/year at 24 h/day, converted with the baseline FX; {cfg['pearl']['wall_power_w']} W wall draw per node. 0% and 3% fee cases are separate because source fee inclusion is unclear. The constant annualized snapshot assumes unchanged price, difficulty and performance; it is not a forecast or confirmed payout. The source also has contradictory power metadata, so wall power remains an assumption.", "",
        "| Free h/day | Fee | Pair income after fee/year EUR | Pair power/year EUR | Pair margin/year EUR | Recovery |",
        "| ---: | ---: | ---: | ---: | ---: | ---: |"]
    for h in cfg["free_hours_per_day"]:
        for fee in cfg["pearl"]["fee_fractions"]:
            r=pearl(base,cfg,h,fee)
            lines.append(f"| {fmt(h,0)} | {fraction(fee,0)} | {fmt(r['income'])} | {fmt(r['power'])} | {fmt(r['margin'])} | {fmt(r['recovery'],1)}% |")
    p=project(base,cfg); pc=cfg["project"]
    lines += ["", "## Project work: cash recovery versus owner labor", "",
        f"Hypothetical price EUR {pc['price_eur']}, fee {fraction(D(pc['platform_fee_fraction']),0)}, direct costs EUR {pc['direct_cost_eur']}: cash contribution EUR {fmt(p['cash'])}/completed project. Valuing {pc['owner_hours']} owner hours at EUR {pc['owner_hour_value_eur']}/hour gives EUR {fmt(p['labor'])} labor cost and EUR {fmt(p['surplus'])} economic surplus. These are proposed assumptions, not a verified available job. Direct costs include project-specific power; the separate free-window power is not added again.", "",
        "| Capital target | EUR | Projects before owner labor | Projects after owner labor | Owner hours before / after labor target |",
        "| --- | ---: | ---: | ---: | ---: |"]
    for name,t in p["counts"].items():
        hours=D(pc["owner_hours"])
        before,after=t["before_labor"],t["after_labor"]
        lines.append(f"| {name} | {fmt(t['cap'])} | {fmt(before,0)} | {fmt(after,0)} | {fmt(before*hours if before is not None else None,0)} / {fmt(after*hours if after is not None else None,0)} |")
    lines += ["", "The counts round up to complete projects. Meeting a capital target through professional services is a combined labor/business return, not passive GPU yield. The combined net target adds the user's PGX basis to Mac net; it is not a proven all-net invoice total.", "",
        "## Reproduce", "", "```sh", "python3 calculate.py --self-test", "python3 calculate.py --write", "```", "",
        "Edit model-inputs.json for this supplement; shared price/asset/tariff inputs live in ../data/inputs.json. Generated CSV and Markdown are deterministic and should be updated together.", ""]
    return "\n".join(lines)


def self_test() -> None:
    # Fixed independent fixtures keep these checks meaningful after model edits.
    base = {"hours_per_year": D(8760), "electricity": {"eur_per_kwh_gross": ".2994"},
        "fx": {"usd_per_eur": "1.0855"},
        "pgx": {"quantity": 2, "purchase_cost_eur_user_basis": "10900", "idle_w_assumption": 40, "load_w_assumption": 150},
        "gpuwerk": {"single_renter_usd_per_hour": ".79", "standard_host_share": ".70"},
        "mac": {"purchase_cost_eur_net": "10831.05", "purchase_cost_eur_gross": "12888.95"}}
    cfg = {"free_hours_per_day": [D(h) for h in (8,12,16,24)],
        "paid_fraction_of_free_capacity": [D(u) for u in ('.25','.50','.65','.75','1')],
        "mac_ci": {"host_usd_per_slot_hour_small": "1.08", "host_usd_per_slot_hour_large": "2.16", "window_power_w": "200",
            "cases": [{"name": "one_small", "slots": 1, "class": "small"},
                      {"name": "two_small", "slots": 2, "class": "small"},
                      {"name": "two_large_conditional", "slots": 2, "class": "large"}]},
        "pearl": {"gross_usd_per_node_year_at_24h": "572.09", "wall_power_w": "140", "fee_fractions": [ZERO,D('.03')]},
        "project": {"price_eur": "2500", "platform_fee_fraction": ".15", "direct_cost_eur": "100", "owner_hours": "25", "owner_hour_value_eur": "60"}}
    assert annual_window(base,D(12)) == D(4380)
    r=pgx(base,D(8),D('.25'))
    assert r['power'] == D('118.02348'),r
    assert abs(r['required']*D(2)*D(730)-(D(10900)+r['power'])) < D('1e-25')
    c1,c2,c3=cfg['mac_ci']['cases']
    a=ci(base,cfg,c1,D(12),D('.5'))
    b=ci(base,cfg,c2,D(12),D('.5'))
    c=ci(base,cfg,c3,D(12),D('.5'))
    assert a['power']==b['power']==c['power']==D('262.2744')
    assert abs(b['income']-a['income']*2)<D('1e-25') and abs(c['income']-b['income']*2)<D('1e-25')
    assert ci(base,cfg,c2,D(12),ZERO)['power']==b['power']
    assert ci(base,cfg,c1,D(8),ONE)['net']['required']>ONE
    t=ci(base,cfg,c3,D(12),ONE)
    assert abs(t['net']['required']*t['income']-t['power']-D('10831.05')) < D('1e-25')
    x=pearl(base,cfg,D(24),ZERO)
    y=pearl(base,cfg,D(24),D('.03'))
    assert abs(x['income']*D('1.0855')-D('1144.18'))<D('1e-25')
    assert x['power']==D('734.36832')
    assert abs(y['income']-x['income']*D('.97'))<D('1e-25')
    assert abs(pearl(base,cfg,D(12),ZERO)['margin']-x['margin']/2)<D('1e-25')
    p=project(base,cfg)
    assert p['cash']==D(2025) and p['surplus']==D(525)
    assert [(int(t['before_labor']),int(t['after_labor'])) for t in p['counts'].values()]==[(6,21),(11,42),(12,46)]
    for h,u in [(D(25),ONE),(ZERO,ONE),(D(12),D('1.01')),(D(12),D('-.1'))]:
        try: check_window(h,u)
        except ValueError: pass
        else: raise AssertionError('Invalid window/fraction accepted')
    assert len(make_rows(base,cfg))==154
    print('Passed independent arithmetic, one-Mac power, slot units, targets, fees, project rounding and invalid-input checks.')


def main() -> None:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--self-test',action='store_true')
    ap.add_argument('--write',action='store_true')
    args=ap.parse_args()
    base,cfg=inputs()
    if args.self_test:
        self_test()
    report=make_report(base,cfg)
    if args.write:
        stream=io.StringIO(newline='')
        writer=csv.DictWriter(stream,fieldnames=FIELDS,lineterminator='\n')
        writer.writeheader()
        writer.writerows({k:csv_number(v) for k,v in row.items()} for row in make_rows(base,cfg))
        (ROOT/'scenarios.csv').write_text(stream.getvalue())
        (ROOT/'results.md').write_text(report)
        print(f'Wrote {len(make_rows(base,cfg))} scenario rows and results.md')
    elif not args.self_test:
        print(report,end='')


if __name__=='__main__':
    main()
