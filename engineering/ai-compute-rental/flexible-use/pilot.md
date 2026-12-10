# Pilot for earning between personal workloads

Research plan, 10 December 2026. No part of this plan has been installed or activated. It refines the earlier [diagnostic prompt](../operations/agent-checks.md) and [pilot](../operations/pilot-plan.md) for owner-controlled availability.

## 1. Record the owner's actual constraint

For each machine record normal free windows, days per week, and acceptable notice before personal work: immediate, a few minutes, or up to a completed CI job. Do not equate 12 hours free with 12 hours paid. Record unexpected takeovers separately from scheduled use.

The proposed local control policy has one resource owner at a time:

1. Personal work has priority.
2. Pause admission to the selected earning service.
3. Wait for its accepted work to finish or for a project checkpoint to complete.
4. Confirm no earning worker still holds GPU memory or the required CPU/VM resources.
5. Run personal work.
6. Explicitly resume one eligible earning service when personal work ends.

This is a design, not an installed orchestrator. There is no generic command safe for every provider. GPUwerk's locked OS and rental contract are incompatible with this ordinary local-agent design. A hard kill or network disconnect is not the routine transition.

## 2. A narrow agent assignment

Give a local agent this brief together with the original diagnostic prompt:

> Inspect the machine without changing its configuration. Report actual model, architecture, RAM, free disk, OS, driver/runtime, current processes, VM usage and network constraints. Then evaluate only the chosen earning route against its current official documentation. State whether graceful shutdown stops new work, drains accepted work, releases memory and preserves already settled earnings. Distinguish observed behavior from documentation and unknowns. Read existing service configuration only when authorized; never print credentials or wallet material. Return a proposed start, drain, status and resume procedure plus the exact changes needed. Do not install a provider, accept a contract, change firewall rules, open a wallet, transfer tokens, or enroll the machine during this diagnostic task.

The diagnosis can inspect an already installed CLI and its help/status. It should not execute a remote installer just because a document calls the installer a plan or check command. Static review and a dry-run tool that is already trusted are different from running newly downloaded code.

## 3. Candidate-specific decision gates

| Candidate | Establish before a trial | What to measure |
| --- | --- | --- |
| Darkbloom inference | Delivered Mac's runtime/attestation support, account link, payout availability | Accepted requests, settled earnings, normal drain duration, memory release; distinguish local-API priority from unrelated personal apps |
| Darkbloom CI | Sandbox approval, current host rate, actual slot/job classes, licensing basis, payout route | Paid seconds per class, unpaid boot/teardown, failed jobs, concurrent placements, time to reclaim resources |
| Katara Mac | Current model profile, live versus test environment, real settlement and cash conversion route | Actual offered/assigned/paid requests, USDC received, fees, normal shutdown and restart |
| IOTA TAH | Supported delivered Mac, current paid training phase and reward rules | Accepted contributions, pending/frozen/paid amounts, conversion value, effect of short sessions |
| Lium Spot PGX | ARM/GB10/Sysbox validator admission, exact Spot stop semantics and payouts, network reachability | Actual classification/rate, rental payments, interruption behavior; do not budget idle emissions |
| Pearl PGX | Exact compatible binary, provenance, present pool rate/fees, feasible payout route | Hashrate and whole-system wall watts, settled rewards, transaction/conversion expenses, time to release GPU |
| Own project | Paid scope, client permission for processing environment, acceptance metric and delivery date | Owner hours, compute hours, manual correction, retry/checkpoint loss, cash received |

For macOS CI, exclude long interactive agent sandboxes before accepting them if short reclaim time is required. Disabling future sessions does not necessarily terminate an existing 24-hour session. Leave room inside the promised free window for the last permitted job and cleanup. The scheduler's end time stops admission; it does not force the machine idle at that time.

## 4. Questions prepared for providers

These are drafts only; they have not been sent.

### Darkbloom CI

- Can this M5 Ultra, 36 CPU cores, 256 GB and 2 TB SSD account currently be approved for paid CI in Germany, and when?
- For a possible Mac mini purchase, separately confirm M6 12CPU/32GB/512GB and M5 Pro18CPU/64GB/1TB. Which current planner output, exact admitted VM shapes and paid rate apply? The older Linux-first fallback is not proof; a 4-core job must not be assigned the November 8-core rate.
- With Linux slots disabled, can it receive two simultaneous 12-core / 32 GB macOS CI jobs? Which planner output and console setting proves this? Can job class be selected, or is assignment entirely demand-dependent?
- What are current host rates, payout fees and the German Stripe route? Can CI activity be separated from inference and subsidies?
- What written Apple permission or contractual licensing basis covers short, multiple-customer macOS VM jobs on a partner-owned Mac? Which obligations fall on the owner?
- Does the documented 60-minute execution limit plus boot/teardown bound total resource retention after pause? What happens to settled earnings when a running job fails?

For a mini, obtain that evidence before purchase. The setup `--plan` route may download and execute signed code even without permanent installation; it is not part of a static read-only research task. On an already trusted installation, collect the current plan and version, compare default slots with the proposed Mac-only configuration, and keep the provider's approval separate from arithmetic fit. A successful Studio trial does not automatically transfer admission or its job mix to a mini.

### Lium Spot

- Is Lenovo PGX GB10 / aarch64 / unified 128 GB accepted today by the node installer, Sysbox and validators? A generic NVIDIA memory rule is not sufficient confirmation.
- Which exact reference GPU/rate class will it receive, and what fees or registration costs apply?
- Does disabling an already-rented Spot node for personal work retain settled earnings without debt, and how should it be done?
- Which checks assume power-cap support or discrete GPU memory? Are these required for rental admission or only idle emissions?

### Other per-request or training networks

Ask for compatible live model profiles, the difference between pending and withdrawable rewards, the stopping rule, latest payout fees/minimums, and evidence of available work. Ask for population definitions and date ranges if shown utilization statistics. Do not extrapolate a top-earner screenshot.

## 5. Keep the experiment small and measurable

Suggested experiment: one service on one device for 7–14 days, with at least several planned stop/resume cycles and a first withdrawal. For CI, begin only after its eligibility and licensing questions are settled. A longer 30-day observation is useful only if paid work is actually arriving.

Record these fields in the [existing pilot log](../operations/pilot-log-template.csv), extending it where needed:

- Free-window hours, online hours, accepted work and paid task/job seconds.
- Job class and simultaneous slots; machine-active hours separately from billable slot-hours.
- Metered kWh; personal-use kWh separately.
- Accrued, settled, withdrawable and actually received value; currency, fees and conversion.
- Drain time, restart time, unbilled boot/cleanup, failed/reversed work and owner interruptions.
- Human time spent installing, operating, selling and supporting the work.

Compute realized contribution per free-window hour after electricity and fees. Annualize only the measured availability and show a low-demand case. Do not count unsold tokens as EUR proceeds, do not multiply a busy-hour rate by every online hour, and do not combine VM income with inference while that inference is paused.

Continue a route when it produces paid work, an actual receipt, acceptable disruption and an economically useful contribution. Stop extending a zero-work trial merely because the price table is attractive. Preserve negative results and update the published research with the date and reason.
