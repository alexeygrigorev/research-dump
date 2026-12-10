# Renting out two Lenovo PGXs and a Mac Studio from Berlin

**Research snapshot: 10 December 2026.** The owner already has two Lenovo ThinkStation PGX/GB10 machines and has ordered a Mac Studio M5 Ultra. The goal is to offset ownership cost while preserving occasional personal use. This folder contains verified inputs, a review of **20 services / 22 participation routes**, sources, corrected scenario calculations and an actionable pilot plan.

**Latest follow-up, 11 December: [agents operating the machines with one daily owner review](agent-operated/README.md).** It adds Sogni's explicit GB10/ARM64 and native Mac workers, checks actual network activity and license availability, investigates NEAR/Apify agent income, and models owner attention as well as electricity. This latest ranking builds on the [flexible-use follow-up](flexible-use/README.md); both supersede the initial dedicated-machine ranking for an owner who wants personal access. GPUwerk remains a comparator for a PGX intentionally dedicated to rental. No verified passive route combines arbitrary interruptions with full one-year recovery.

## Start here

| File | What it contains |
| --- | --- |
| [Latest: passive and agent-operated opportunities](agent-operated/README.md) | Broader compute/task/catalogue screen, Sogni license and demand checks, NEAR/Apify, daily controller and owner-time economics |
| [Flexible use and one-year targets](flexible-use/README.md) | Interruption rules, Mac CI scenarios, project work and a measured owner-priority pilot |
| [Mac mini: cheaper capital, passive-income limits](flexible-use/mac-mini.md) | Exact German configurations, job-class admission, current activity, power, conditional payback and operating effort |
| [Inputs and provenance](inputs-and-provenance.md) | All relevant user-supplied prices, Mac order, GASAG contract, current setup and explicit assumptions |
| [PGX providers](providers/pgx.md) | GPUwerk, Primcast, ServerRoom, Vast, RentGPUPower and screened alternatives |
| [Apple Silicon providers](providers/apple-silicon.md) | Ten home-host/service routes plus two colocation alternatives; payout and exact-M5 qualification limits |
| [Economics](economics.md) | Annual cash contribution, electricity, capital recovery and scenario interpretation |
| [Generated results](model/RESULTS.md) | Complete generated tables for separate PGXs, a cluster, legacy examples, Mac sensitivities and targets |
| [Hardware and operations](hardware-and-operations.md) | Manufacturer specs, unified memory, software compatibility, power and operating constraints |
| [Corrections and uncertainties](corrections-and-uncertainties.md) | Audit of the earlier chat answers and remaining unknowns |
| [Pilot plan](operations/pilot-plan.md) | What to measure over 30-60 days and how to decide |
| [Diagnostic-agent prompt](operations/agent-checks.md) | Read-only checks on each PGX and the delivered Mac |
| [Provider questions](operations/provider-questions.md) | Ready-to-use, unsent questions for unresolved onboarding and payment issues |
| [Sources](sources.md) | 83 public source entries, private input provenance, evidence method and retrieval limits |

Machine-readable data: [inputs](data/inputs.json), [PGX providers](data/pgx-providers.json), [Mac providers](data/mac-providers.json), [sources](data/sources.json), [scenario CSV](data/scenarios.csv), [electricity CSV](data/electricity.csv), [capital targets](data/targets.csv), [sensitivities](data/sensitivity.csv) and [pilot log template](operations/pilot-log-template.csv).

## Asset and electricity baseline

| Item | Recorded value |
| --- | --- |
| Lenovo | 2 x PGX / GB10, 128 GB advertised unified memory each |
| PGX purchase basis | Approximately **EUR 10,900** for the pair; user-supplied, invoice/VAT basis unverified |
| Ordered Mac | M5 Ultra, 36 CPU / 80 GPU / 32 Neural Engine cores; 256 GB unified memory, 2 TB SSD |
| Mac cost | **EUR 10,831.05 net / EUR 12,888.95 gross**, shipping included |
| Mac delivery estimate | Early to mid-January 2027, based on the seller's 13 November message |
| Electricity | **EUR 0.2994/kWh gross**, GASAG STROM Fix |
| Existing standing charge | EUR 11.50/month; excluded from incremental hosting cost |
| Existing advance | EUR 35 per scheduled payment; not an electricity allowance |
| Modelling policy | No income taxes or tax savings; no assumed VAT refund or resale value |

The contract and order email were reread; see [document-level provenance](inputs-and-provenance.md). The existing [PGX setup record](../pgx-boxes/README.md) already documents Ubuntu, Docker/toolkit and remote access. No fresh machine diagnostics were run here. The Mac is not assumed to be available before delivery.

## What changed after deeper verification

- **GPUwerk:** exact Lenovo support is documented; a two-node partner cluster is now offered. Its 300/100 Mbps figures are recommendations, and its tunnel needs no public IPv4. The current contract can reverse the full earnings of an interrupted rental. Read the [provider details and current agreement links](providers/pgx.md#1-gpuwerk).
- **Demand:** there is now a company-reported GPUwerk snapshot; it measures **paid hours divided by listed hours**, not calendar time. Its European 40% figure is an observation to test, not a year-ahead prediction. [Source](https://gpuwerk.com/rent-out-your-spark/stats/)
- **Primcast / ServerRoom:** affiliated distribution and host-set compensation are documented. "No deduction from host rent" does not establish zero retail markup. Lenovo pairing is not supported by their published pairing conditions. [Details](providers/pgx.md#2-primcast-and-serverroom)
- **Vast:** ARM/GB10 support exists, but public IPv4, ports, dedicated operation and verification requirements matter; a comparable live GB10 host rate was not established. [Details](providers/pgx.md#3-vastai)
- **Mac:** no verified EUR 0.75/hour earning rate was found. Umbra's current cash-out restriction excludes German connected accounts; United Compute's withdrawals are not live. Darkbloom's current onboarding and exact-M5 subsidy checks need attention. [Details](providers/apple-silicon.md)

These corrections are recorded as dated evidence, including conflicting documents and unavailable data, rather than silently treating all earlier claims as facts.

## Financial result worth testing

This illustration uses GPUwerk's published USD 0.79/hour and 70% standard host share, the [ECB reference of USD 1.0855/EUR](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-usd.en.html), and the **unmeasured** PGX power assumptions of 40 W idle / 150 W busy each. Both machines remain online throughout a full 8,760-hour operating year. In this simple table, active-power time equals paid time; additional unpaid load and reversals reduce the result.

| Paid calendar utilization | Annual host income after platform share | Annual electricity | Cash contribution after electricity | Fraction of EUR 10,900 recovered |
| --- | ---: | ---: | ---: | ---: |
| 10% | EUR 893 | EUR 268 | **EUR 625** | 5.7% |
| 25% | EUR 2,231 | EUR 354 | **EUR 1,877** | 17.2% |
| 40% | EUR 3,570 | EUR 441 | **EUR 3,130** | 28.7% |
| 50% | EUR 4,463 | EUR 498 | **EUR 3,964** | 36.4% |
| 75% | EUR 6,694 | EUR 643 | **EUR 6,052** | 55.5% |
| 100% | EUR 8,925 | EUR 787 | **EUR 8,139** | 74.7% |

The 100% row is a theoretical case. A two-node cluster has a higher published pair rate, but its occupancy cannot be borrowed from single-node demand. Power specifications and provider claims do not replace measurements of the user's machines. No maintenance, cooling, extra internet, owner labor or depreciation expense is charged in this base table; the detailed model describes those boundaries.

For the Mac, the useful question is the **required realized rate**: at 50% paid calendar utilization and the hypothetical 30/200 W power profile, recovering 25% of its net price in a year needs approximately **EUR 0.69 per paid hour after marketplace share**, before optional payout/reversal costs. No reviewed platform establishes that result for the ordered machine. Its tables are sensitivities, not a second forecast to add to Lenovo income.

## Reproduce the numbers

From this directory, using standard Python only:

```sh
python3 model/calculate.py --self-test
python3 model/calculate.py --write
```

Edit [economic inputs](data/inputs.json) and [scenario design](model/scenario_config.json), then regenerate. The model separates paid time, online time and power-active time, uses Decimal arithmetic, and includes net/gross Mac capital denominators. A one-hour pair rental is charged once for the pair. Negative margin has no finite payback. Generated tables and CSVs must be regenerated together.

## What remains to establish

Actual wall power, home upload/reachability, provider admission, German payout setup, the Mac's delivered identifier/software, paid demand, refunds and the first cash receipt. A local diagnostic PASS or a dashboard balance does not answer all of these. Follow the [pilot plan](operations/pilot-plan.md) before extrapolating annual returns.

This public folder preserves the economic facts requested by the owner; original private billing scans and email bodies are omitted. No hardware configuration, provider account or payment arrangement was changed as part of this research.
