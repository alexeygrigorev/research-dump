# Mac mini instead of an expensive Mac for paid background tasks

**Research date: 10 December 2026.** This is an addition to the existing PGX/Mac Studio research, not a change to the owner's Studio order. The question is whether a cheaper Mac makes automated paid work a reasonable investment while preserving personal access.

## Decision

**An already available, admitted Mac is worth a bounded pilot. A new Mac mini bought solely for this income is not yet supported by the evidence.** A cheaper purchase can repay much sooner at the same paid job rate, but eligibility, current billing class and paid occupancy are the dominant unknowns. The attractive hourly figures are paid task-hours, not hours connected to the network.

This is automated operation with occasional human maintenance and uncertain demand. It is not a verified fixed passive yield. A person does not need to find each CI customer or run a competing public inference business; the platform handles dispatch. The owner still operates the machine and bears the cost of no work, failed work, platform changes and downtime.

## 1. Exact purchase scenarios

The current official German lineup is **M6 and M5 Pro**. The official specifications list a 12-core CPU for M6, and a 15-core M5 Pro with an 18-core upgrade. These are CPU counts; paid CI classes are not determined by GPU cores or TOPS. [Apple specifications](https://www.apple.com/de/mac-mini/specs/).

The following selected totals were observed in the **live Apple Germany configurator on 10 December**, with standard 2.5 Gb Ethernet, no paid applications and no checkout. The URL does not preserve the option selection; reproduce the named CPU, RAM and SSD choices. [Configurator](https://www.apple.com/de/shop/buy-mac/mac-mini).

| Candidate | Observed price including VAT | Arithmetic price / 1.19 | Observed price construction |
| --- | ---: | ---: | --- |
| M6, 12 CPU / 12 GPU, 32 GB, 512 GB SSD | EUR 1,709.00 | EUR 1,436.13 | EUR 1,049 base + 440 memory + 220 SSD |
| M5 Pro, 18 CPU / 20 GPU, 64 GB, 1 TB SSD | EUR 3,649.00 | EUR 3,066.39 | EUR 1,999 base + 220 CPU + 1,100 memory + 330 SSD |

The second column is the cash purchase scenario. The third is only an alternative capital denominator; this research assumes no VAT refund or tax deduction. The owner's original request to omit tax effects is preserved. Earlier observed 24-GB and 48-GB configurations were not promoted as adequate CI purchases: host reserves and the actual planner must fit too.

These are comparison configurations, not proven minimum requirements or recommendations to buy. A less expensive machine, used machine or smaller SSD can be sensible only if its exact supported OS, admitted jobs, actual free disk, condition and all-in price are confirmed. We have no verified second-hand quote in this supplement.

## 2. The admission trap

A consumer specification does not equal an approved runner. The provider's public fallback reserves roughly one quarter of CPU and memory for the owner, prioritizes Linux slots and differs from the current compiled planner.

- **M6 12-core / 32 GB:** the fallback leaves 9 cores and 24 GiB in CI-only mode, yet defaults to one Linux slot and no macOS slot. A smaller Mac-only job is arithmetically possible, but the current planner and coordinator must actually accept it. A 12-core / 32-GB VM does not fit after those reserves.
- **M5 Pro 18-core / 64 GB:** the fallback leaves 14 cores and 48 GiB. One 12-core / 32-GB job fits arithmetically when Linux work is excluded. It still needs explicit admission, real job assignment and a confirmed billing rate.

The fallback's tests even show that setting only `--linux-slots 0` on a 12-core / 32-GB host does not automatically create a Mac slot. The production add-on has its own planner. Exact source commits, disk budgets and current macOS requirements are in [platform evidence](mac-mini-platform-evidence.md). No add-on was executed during this research.

Current public customer workflows use **4x16, 4x24, 8x16 and 12x32** macOS VM shapes. This is evidence that smaller tasks exist, but **a 4-core task cannot be assigned the November 8-core rate by assumption**. Published small/large host rates are dated examples; the current signed-in rate endpoint was not available without authentication. [Actual workload definitions](https://github.com/Layr-Labs/mlx-swift-lm/blob/54204154f6fe3ee6ad61d8c48d6aa623d6ef7933/FORKDIFF.md), [current pricing rules](https://docs.darkbloom.dev/billing/pricing).

## 3. Economics: calculate the condition, then test it

The reproducible [mini model](mac-mini-results.md) uses the user's **EUR 0.2994/kWh** tariff and the existing frozen exchange rate of **USD 1.0855/EUR**. It compares 12 and 24 available hours per day at 0%, 10%, 25%, 50% and 65% paid occupancy. The principal conditional cases are one 8-core macOS job at **USD 1.08 per paid hour** for the M6 scenario and one 12-core job at **USD 2.16** for the Pro scenario. Both rates already include the published 10% platform share; it is not deducted twice. [November hosting table](https://docs.darkbloom.dev/provider/sandbox-hosting).

The model also prices the Pro at only the smaller Mac class, and both machines at the lower Linux classes, to show why the class matters. No configuration is asserted to qualify. It does not stack two jobs, Linux and Mac jobs, or simultaneous inference income. Actual assignment to cheap 4-core jobs can produce different economics because their current rates are unknown.

For a single paid slot, the model's principal equation is:

```
H = 365 × available hours per day
annual contribution = H × paid occupancy × host EUR per job-hour
                    − H × (idle kW + paid occupancy × incremental active kW) × tariff
                    − optional annual maintenance allowance
```

Power assumptions are **4 W idle / 40 W active for M6**, and **6 W / 80 W for Pro**. The active figures are illustrative, not measured CI draw. Unpaid VM boot, teardown, downloads and failed work can also consume active power; a separate sensitivity charges Apple's published 70 W or 145 W for every available hour to expose that limitation. Personal-use energy outside the available window is excluded, without assuming the machine is switched off. Existing household standing charges are not new hosting costs.

Apple's power publication measures at the wall including power-supply losses, but its test configurations are M6 16 GB / 256 GB and M5 Pro 64 GB / 8 TB. Their reported 4/70 W and 6/145 W idle/maximum values are not measurements of these two purchases under CI. A 155-W power specification is not a normal workload average. [Official wall-power data](https://support.apple.com/de-de/103253).

The [generated results](mac-mini-results.md) show annual margin, payback, one-year recovery thresholds on both capital bases, three-year thresholds, and EUR 10/month or EUR 60/month operating-effort allowances. These allowances are decision sensitivities, not a claim about actual maintenance frequency. EUR 60/month could represent valuing one owner hour per month at EUR 60; a platform may require more, less or no intervention in a particular month.

For **12 available hours/day**, weighted power and no maintenance allowance, the main illustrative outcomes are:

| Conditional paid occupancy | M6, one macOS 8x16 job: annual margin / gross payback | Pro, one macOS 12x32 job: annual margin / gross payback |
| ---: | ---: | ---: |
| 10% | EUR 425.81 / 4.01 years | EUR 853.99 / 4.27 years |
| 25% | EUR 1,072.40 / 1.59 years | EUR 2,146.78 / 1.70 years |
| 50% | EUR 2,150.05 / 0.79 years | EUR 4,301.42 / 0.85 years |

One-year recovery at that window length requires **39.8% / 42.4% paid occupancy on gross capital**, or **33.4% / 35.7% on arithmetic net**, for M6/Pro respectively. This is roughly 4.8 / 5.1 paid job-hours every day on gross capital. With EUR 60/month allowed for operating effort, gross thresholds rise to **56.5% / 50.8%**. Charging the reference maximum power throughout the window instead gives **41.3% / 44.0%** without that allowance. The difference shows why rates, paid assignments and owner effort dominate this particular power sensitivity. These figures describe an operating year after admission; delivery or waitlist time and payment delays extend calendar cash payback.

If the Pro receives only the small Mac class, 50% occupancy at 12 hours/day leaves **EUR 2,122.51/year**, with 1.72 years of gross payback. In the included single-slot Linux cases, one-year gross recovery is impossible even at full paid utilization and 24 hours/day. These statements concern the explicitly modelled classes and capacities, not every possible future multi-slot arrangement.

At low paid demand, electricity is relatively small but the return on the purchase can still be poor. In a higher-rate macOS case, **whether paid work arrives is more consequential than saving a few watts**. At the lower Linux rates, capital recovery and time spent supporting the machine become much less attractive.

## 4. What the activity data actually establishes

The [preserved public sandbox snapshot](darkbloom-ci-snapshot.json) reports about **5,507 macOS task-hours over 30 days**, but only **17.04 over the preceding 24 hours**. It lists six projects over 30 days and one over 24 hours. These are platform-reported task totals; they are not paid transactions, a representative host's utilization, or proof of six independent paying customers. Whether the job totals exclude all interactive sessions was not independently established.

Own-account jobs on the owner's own Mac settle at zero. The public aggregate does not supply the paid share, class mix, historical eligible machine-hours or account receipts. It is therefore invalid to divide work by the present host count and infer what a new mini will earn. These observations establish that execution occurs while leaving stable paid demand unresolved. [Settlement rules](https://docs.darkbloom.dev/provider/earnings), [public endpoint](https://api-sandbox.darkbloom.dev/v1/public/stats).

Native inference also has [public model/chip cohorts](darkbloom-inference-snapshot.json), but per-model medians cannot be added into an expected machine total. No dependable inference income forecast for either mini was established.

## 5. How passive, and how interruptible?

| Work | Normally automated by the platform | Owner responsibility |
| --- | --- | --- |
| Getting work | Queue matching and task dispatch | Approval, correct accepted classes and sufficient availability |
| Running builds | VM images, execution, caching and job accounting | Awake Mac, working network, free disk and stable OS |
| Maintenance | Signed add-on updates with drain and rollback | Reboots, desktop login/FileVault unlock, failed enrollment, disk/network incidents |
| Using the computer personally | Persistent pause and weekly schedule | Pause ahead of personal use and wait for accepted work to finish |
| Receiving money | Account ledger and configured payout processing | Verify eligible withdrawal, fees, settled payments and actual bank receipt |

Sources: [setup and maintenance](https://docs.darkbloom.dev/provider/sandbox-setup), [scheduling](https://docs.darkbloom.dev/provider/scheduling), [earnings](https://docs.darkbloom.dev/provider/earnings). There is no measured monthly maintenance-time average in this research.

With **CI only**, documented execution has a 60-minute maximum, with boot/shutdown/teardown adding resource-release time. A schedule's end stops new admission; it does not kill a running job. Current add-ons enable long interactive agent sandboxes by default, which can retain resources for up to 24 hours; exclude them before accepting work if personal-use reclaim is important. Force-stopping a job may forfeit its payout. For immediate unscheduled personal work, request-draining inference or owner-controlled project batches are a closer fit than long-lived rental sessions. [Hosting](https://docs.darkbloom.dev/provider/sandbox-hosting).

## 6. Other CI services are not interchangeable payout routes

In this focused review, Darkbloom was the only service with a verified public route for an ordinary owner contributing a Mac for third-party CI and receiving a published share. That is not proof of acceptance or payment. The following well-known runner services do not establish another household supplier-income route:

| Service | What was verified | Meaning for this decision |
| --- | --- | --- |
| [Cirrus Runners](https://cirrus-runners.app/) | Managed runners sold on operator infrastructure | Customer subscription prices are not home-host payouts |
| [Namespace](https://namespace.so/) | Managed builds on its integrated infrastructure | No public single-home-host revenue-share program found |
| [MacStadium](https://macstadium.com/pricing) | Rented Macs, Orka and infrastructure services | Buying hosting/software is an expense, not capacity income |
| [Bitrise on-premise](https://docs.bitrise.io/en/bitrise-platform/infrastructure/running-bitrise-builds-on-premise) | Run an organization's own builds | Potential avoided CI expense, not a buyer pool for idle hours |
| [Depot](https://depot.dev/blog/ultra-runners-for-macos) | Managed physical Mac runners on AWS | No public household supplier admission verified |
| [GitHub self-hosted runners](https://docs.github.com/en/actions/concepts/runners/self-hosted-runners?platform=linux) | Run workflows for connected repositories | Savings only if replacing an actual existing bill |
| [BuildJet](https://buildjet.com/for-github-actions/blog) | Service shutdown announced for 31 March 2026 | Not a current macOS candidate |

A bespoke supplier agreement might exist, but none was established here for one home computer. No hypothetical customer retail price is treated as the owner's income.

One distinct new lead is **Lithi Connect**. It describes bounded AI tasks and a pool containing 50% of eligible settled task revenue. It explicitly says customers' builds/tests do not run on the contributing Mac, so it is not another CI marketplace. No fixed hourly payout, equivalent-hardware occupancy or receipt was verified. [Work](https://lithi.ai/connect/docs/work), [earnings](https://lithi.ai/connect/docs/earnings). It merits screening alongside other small AI experiments, not an equipment purchase based on projected income.

## 7. What would make a purchase reasonable?

First establish the platform's written basis for third-party short macOS VM hosting. The default Apple licence's virtual hosting restrictions and developer leasing conditions do not themselves establish permission for this arrangement; see [the existing licensing review](README.md#conditions-that-must-be-resolved-first) and [Apple sections 2B(iii), 3](https://www.apple.com/legal/sla/docs/macOSGoldenGate.pdf).

Then use an already purchased eligible Mac to prove paid jobs, a real withdrawal, tolerable drain time and acceptable operating effort. Separately obtain an actual planner result and accepted billing classes for the intended mini. A good Studio pilot does not automatically qualify a different mini or transfer its job mix. Compare measured net contribution with the complete purchase price and the mini's independent personal value.

If the mini is needed for personal work anyway, earnings can be treated as an uncertain contribution to an existing purchase decision. If it is bought solely to earn, require evidence that the measured low-demand case is acceptable after power and owner time. Do not expand to multiple machines before demonstrating that the same small customer pool can support them. The next step is proof of payment and compatibility, not a larger hardware order.

Reproducible files: [inputs](mac-mini-inputs.json), [calculator](mac-mini-calculate.py), [all scenarios](mac-mini-scenarios.csv), [generated tables](mac-mini-results.md). The [agent handoff](pilot.md) covers inspection, owner-priority pause and evidence to collect.
