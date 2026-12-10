# Earning while keeping the machines available for personal work

**Follow-up research: 10 December 2026.** This review changes the ranking in the [original research](../README.md) to match the owner's clarified objective: stop earning, use the machine personally, then resume; avoid running a general public inference business; investigate project work and a one-year recovery target. No device or account was enrolled, no installer run, no stake paid and no provider contacted.

**Further update, 11 December:** the [agent-operated review](../agent-operated/README.md) adds a broader search under the owner's daily-review allowance. It identifies Sogni's GB10 and native Mac routes, verifies license and demand evidence, evaluates NEAR/Apify agent work, and adds owner-time economics and an operating specification. This document remains the source for Mac mini prices, CI scenarios and the earlier interruption checks; the new report supplies the latest overall priority list.

## Decision

We found better ways to retain control, but **no verified passive offer that both tolerates arbitrary interruptions and repays all three computers within one year**. Documentation of a stop command, supported chip, token reward or hourly tariff establishes only one part of that proposition.

- **Mac, workflow first:** Darkbloom inference has documented request draining and owner-priority local inference. Katara and IOTA Training at Home are smaller experiments with less financial evidence.
- **Mac, financial investigation:** paid macOS CI on Darkbloom has a published rate structure that can cross the Mac's one-year recovery threshold in some scenarios. Admission, current rates, job mix, demand and licensing coverage remain unresolved. It belongs on the investigation list, not in an expected-income budget.
- **Mac mini as a new purchase:** lower capital cost can improve conditional CI payback, but a model name and a published busy-hour rate do not establish eligibility or demand. Do not buy solely for this income before proving the admitted job class and actual paid work. The [Mac mini review](mac-mini.md) compares exact configurations, operational effort and conditional economics without changing the existing Mac Studio order.
- **PGX, preserve personal access:** bounded engineering projects provide the clearest control over when work runs. Lium Spot is a specific provider lead worth checking for GB10 admission; ordinary rental marketplaces do not generally permit arbitrary interruption of existing customers.
- **Crypto:** Pearl has documented GB10 miner support, but current snapshot economics are much too small for rapid repayment. Generic Bittensor mining deserves a lower priority than suggested in the earlier conversation.

Read [existing-fleet economics](results.md), [Mac mini review](mac-mini.md), [Mac mini economics](mac-mini-results.md), [project offers and actual market evidence](project-options.md), [pilot and agent handoff](pilot.md), and [source/evidence register](sources.md). The baseline purchase, tax-policy and GASAG figures remain in [inputs and provenance](../inputs-and-provenance.md).

## 1. What “pause” actually means

| Route | Relevant hardware | How the owner gets resources back | Income consequence / qualification |
| --- | --- | --- | --- |
| Darkbloom inference | Mac | Normal stop drains accepted requests; owner-priority mode pauses network requests for its own local API | No guaranteed maximum drain time found; arbitrary Blender/training work requires an explicit stop; earnings unknown |
| Darkbloom CI only | Mac | Stop admitting new jobs, finish current jobs; advertised execution maximum 60 minutes plus release overhead | Eligible completed third-party jobs credited; own-account jobs settle at zero; interrupted jobs unpaid; disable long agent sessions before accepting them |
| Katara Cortex | Mac; PGX currently blocked by published runtime profiles | Ctrl-C finishes accepted work before shutdown | Failed in-flight reply may earn zero; no verified utilization or EUR receipt |
| IOTA Training at Home | Mac; Linux app still planned | Immediate stop, restart later; no formal interruption penalty | Short or fragmented sessions can contribute nothing; rewards can be inactive or frozen |
| Lium Spot | PGX admission unverified | Explicitly interruptible tier without Secure-tier interruption fine | Requires compatible node stack, public networking and accepted GB10 classification; no idle-subsidy assumption |
| Vast.ai | PGX subject to admission/networking | Define a contract end time before accepting rentals | Existing end times cannot be shortened by unlisting; bidding preemption does not authorize arbitrary host shutdown |
| Primcast / ServerRoom | Conditional PGX route | Pause while unrented; honor existing exclusive rental | Unavailable time unpaid/refundable; repeated failures can remove listing |
| RentGPUPower | Mac native mode; exact PGX route still unverified | Normal pause waits for existing time rental | Abrupt offline affects reliability; native model hosting is not necessarily per-request dispatch |
| GPUwerk | Exact PGX support | Owner may use a free isolated instance while idle; existing paid rentals constrain reclamation | Locked OS; interrupting a rental can reverse its entire earnings |
| Own fixed-scope project | Both | Finish/checkpoint one task and resume in the owner's next work window | Contractual obligation is agreed delivery and quality; owner labor and sales effort are real costs |

Provider-specific evidence is in [sources](sources.md). The operational distinction is between stopping admission, waiting for running work, and forcibly terminating it. An operating system's ability to kill a process does not establish a right to interrupt a customer or retain payment.

## 2. A more promising Mac use: paid build and test jobs

Darkbloom publishes host compensation for macOS CI jobs: **USD 1.08 per busy job-hour for 8 CPU / 16 GB**, and **USD 2.16 for 12 CPU / 32 GB**, after its 10% share. These are November 2026 documentation prices; live signed-in rates must be verified. Queueing, VM boot and teardown do not earn that rate. [Published rate table](https://docs.darkbloom.dev/provider/sandbox-hosting), [billing and settlement](https://docs.darkbloom.dev/provider/earnings).

This sells CPU and macOS execution capacity to an existing platform. It does not require the owner to market a general inference API. The purchased Mac's 36 CPU cores and 256 GB meet the documented broad tier, but that is not account approval or a measured job placement.

**Two small jobs and two large jobs are different cases.** Reserving a quarter of 36 cores leaves 27: two 12-core jobs fit arithmetically. Setup allows up to two macOS slots and zero Linux slots, but no control guaranteeing the higher-paying class was established. The default planner may also allocate Linux slots; do not assume two large macOS jobs plus Linux jobs all fit. macOS VM concurrency and the actual planner must be checked on the delivered Mac. [Setup](https://docs.darkbloom.dev/provider/sandbox-setup).

The model consequently includes both two-small-job and conditional two-large-job cases. It charges an illustrative **200 W for the whole Mac throughout each free window**, once per physical machine. It does not add simultaneous inference revenue: the documented VM scheduler pauses inference. See [results](results.md) for rate units, occupancy thresholds and reproducible calculations.

At **12 free hours each day**, the generated scenarios are:

| Capacity | Paid share of available slot-hours | Annual margin after power | Fraction of the Mac's net price |
| --- | ---: | ---: | ---: |
| Two small macOS jobs | 50% | EUR 4,095.53 | 37.8% |
| Two small macOS jobs | 65% | EUR 5,402.88 | 49.9% |
| Two large jobs, conditional | 50% | EUR 8,453.34 | 78.0% |
| Two large jobs, conditional | 65% | EUR 11,068.03 | 102.2% |

At that window length, the two-large-job case needs **63.6% paid occupancy to recover the Mac net basis, or 75.4% for its gross basis**. Two small jobs cannot recover either basis in one year even at 100% occupancy. These thresholds concern the Mac alone. For the whole inventory, the one-year capital contribution targets are EUR 21,731.05 using Mac net, or EUR 23,788.95 using Mac gross, plus operating expenses. The PGX VAT basis remains the user's unverified EUR 10,900 purchase basis.

The 65% large-job example exceeds the Mac net cost by only **EUR 236.98**, about 2.1% of its modelled revenue. Modest extra payout/FX costs or higher power could remove that one-year result. This narrow margin is another reason to measure actual settled income before extrapolating.

### Conditions that must be resolved first

1. **Admission and current price:** a provider account needs sandbox approval; the waitlist and console rate sheet determine actual availability. Public aggregate activity was retrieved, but current signed-in runner rates and the owner's paid occupancy remain unverified.
2. **Real job mix:** the high case needs two concurrent 12-core jobs to be allowed and regularly assigned. A current public customer repository also uses 4-core / 16 GB and 4-core / 24 GB macOS shapes, whose host rates were not verified. The November 8/12-core table is not a forecast of the actual job mix. See [platform evidence](mac-mini-platform-evidence.md).
3. **Short reclaim window:** interactive agent sandboxes can run up to 24 hours and are enabled by default in current add-ons. Disable them before accepting work if the objective is short CI jobs. A pause preserves running jobs, and a scheduled window's end is not a forced cutoff. [Scheduling](https://docs.darkbloom.dev/provider/scheduling).
4. **Licensing basis:** Apple's current retrieved macOS licence limits virtual service-bureau/time-sharing use. Its standard developer-leasing exception specifies at least 24 hours, exclusive use/control and notice, unless Apple grants a written exception. We did not establish which permission covers short, multiple-customer VM jobs on this private Mac. Obtain the platform's written explanation before treating this as deployable. This finding does not establish that all native inference is prohibited. [Apple licence, sections 2B(iii) and 3](https://www.apple.com/legal/sla/docs/macOSGoldenGate.pdf), [Darkbloom terms](https://www.darkbloom.ai/terms).

The financial model is useful for deciding what to investigate; it does not resolve those conditions.

### Observed activity, with a much narrower interpretation than paid utilization

The official public sandbox endpoint was retrieved directly at **2026-12-10 23:34 Europe/Berlin**. It reported **149,967 jobs across six projects in the preceding 30 days**, including **5,507.16 macOS task-hours**. Its preceding 24-hour total included only **17.04 macOS task-hours** and one project. At that instant it reported 118 online hosts. [Primary endpoint](https://api-sandbox.darkbloom.dev/v1/public/stats), [preserved aggregate snapshot](darkbloom-ci-snapshot.json).

This establishes actual reported execution activity, not money received by private hosts. Own-account jobs can settle at zero; these aggregates do not identify paid jobs, runner rates or historical eligible host-hours, and whether their job totals exclude all interactive sessions was not independently established. Do not divide 30-day work by today's host count, call project counts independent paying customers, or assume equal allocation to a new mini. The variation and concentration do not support budgeting a stable 50–65% paid fill. They also do not prove that no individual host earns well. The decisive evidence is an approved account's paid-job export and first receipt.

## 3. Mac inference and distributed training

### Darkbloom inference

The documented owner-priority mode is a good match when personal work uses Darkbloom's local inference API. For unrelated personal applications, use normal request draining and verify that memory is released. The CLI's forced-stop option is not a substitute for preserving accepted work. No reliable EUR/hour rate was established. [CLI reference](https://docs.darkbloom.dev/provider/cli-reference).

The [public inference statistics](https://api.darkbloom.dev/v1/stats) now supply per-model, per-chip machine-day earnings aggregates; selected M5 Ultra, M5 Pro and any returned M6 cohorts are preserved in an [inference snapshot](darkbloom-inference-snapshot.json). Cohort uptime and configuration differ, and a machine may appear under several models. Summing model medians into a typical Mac's income would be invalid. These are platform-reported earnings, not independently verified bank receipts, and do not establish a one-year return.

### Katara

The hardware table now explicitly lists **M5 Ultra with 256 GB**, improving the previous broad compatibility note. The Linux guide explicitly says its ARM64 node has **no published serving profile**, so PGX is currently blocked by that documented route. Family support and an installable binary are insufficient. [Hardware](https://docs.katara.com/providers/hardware/), [Linux guide](https://docs.katara.com/providers/linux-windows/).

Normal shutdown drains requests. Live payments use USDC; test USDC has no cash value. The documentation gives no verified demand for this Mac. A public availability response returned 33 models with zero active offers, including a observed response timestamp of **2026-12-10 23:12:58 Europe/Berlin**. This measures a public snapshot of supply, not historical activity or buyer demand, and the request did not select a network context. It lowers confidence in immediate earnings without proving the service is inactive. [Node operation](https://docs.katara.com/providers/node/), [public availability endpoint](https://api.katara.com/v1/discovery/availability).

### IOTA Training at Home

The macOS application allows immediate stop and later restart without a formal penalty. Its economics are conditional: rewards are paid only when active, a dynamic threshold applies, transfer costs are deducted, and model-loss conditions can freeze entitlement. Brief or repeatedly restarted sessions may produce no credited contribution. No comparable Mac's EUR/hour return was verified. Treat it as a bounded experiment in distributed training, with pending rewards separated from received and realizable money. [Official FAQ](https://docs.macrocosmos.ai/product-and-services/tah/faqs).

## 4. PGX: improve control without pretending every spot product is equivalent

**GPUwerk remains a dedicated-machine comparator.** Current terms allow a free owner instance while idle, but replace the OS and remove local shell access. Interrupting an active rental can erase that rental's accumulated earnings. The new user constraint therefore moves it down the ranking even though its exact hardware support remains good. [Agreement, sections 3–5](https://gpuwerk.com/legal/partner-agreement/).

**Vast supports planned windows.** Its advertised end time becomes the customer's contractual end time. This can fit a known overnight or weekend window, provided admission/network requirements are met. It does not solve an unplanned demand to reclaim the machine immediately. [Hosting overview](https://docs.vast.ai/host/hosting-overview).

The arithmetic explains the gap: with 12 free hours a day and 65% paid fill, one-year recovery requires approximately **EUR 1.97 after platform share per paid PGX-hour**, versus about EUR 0.51 in the baseline. At the baseline price the pair contributes EUR 2,608/year, or 23.9% of purchase cost, under that availability assumption. Applying the price is only a comparison; it does not establish that GPUwerk permits the schedule. [Reproducible calculation](results.md).

**Lium Spot is the precise new lead.** Its Spot tier permits interruptions; Secure and FLEX have different obligations. Generic NVIDIA memory matching and support for some ARM datacenter machines do not prove that GB10's unified memory, Sysbox environment and validators work. The node needs public networking, and idle pay has further hardware checks. First establish compatibility and a concrete payable rate; assign no forecast income yet. [Tiers](https://docs.lium.io/providers/portal/node-tier), [architecture](https://docs.lium.io/providers/architecture), [node requirements](https://docs.lium.io/providers/nodes/quickstart).

### Why the earlier Bittensor enthusiasm needs revision

Generic subnet mining can involve burned registration expense, limited slots and performance-based replacement. Pausing may lose competitive position. Chutes' documented route requires Intel TDX hardware; it is not an established route for these machines. Gensyn's official RL Swarm remains paused. These are not verified background-income opportunities simply because they involve AI. [Bittensor mining](https://www.bittensor.com/docs/guides/mining), [Chutes miner](https://github.com/chutesai/chutes-miner), [Gensyn testnet](https://docs.gensyn.ai/testnet).

## 5. Mining: flexibility improves more than the economics

KRig now explicitly documents **GB10 / sm_121** support, so evidence is stronger than the earlier experimental community miner. Its public repository contains documentation and downloadable binaries; do not describe KRig as verified open-source implementation code. [Supported hardware](https://github.com/kryptex/krig-miner/blob/master/GPUs.md), [repository](https://github.com/kryptex/krig-miner).

The pool's DGX Spark page supplied a changing snapshot: **USD 572.09 annual gross**, 120 TH/s and 140 W. At the baseline frozen FX and GASAG price, the pair's contribution is about **EUR 320/year before additional fees and conversion**, or about **EUR 288** if another 3% fee must be deducted. Both assume uninterrupted 24/7 work and unchanged coin economics. Fee inclusion in the quoted revenue is unclear, and 140 W is not a wall-meter measurement on the user's Lenovo. The page also contains inconsistent power metadata. Its displayed profit uses a different electricity cost. [Primary pool estimate](https://pool.kryptex.com/device/gpu/nvidia/nvidia-spark), [pool terms](https://pool.kryptex.com/en/prl).

Halving mining hours roughly halves these annual amounts in the model. This cannot approach a EUR 10,900 one-year recovery. The [generated results](results.md) retain the assumptions and fee sensitivity rather than treating token balances as euros already received.

## 6. Projects are the stronger route to substantial cash

Actual buyer postings mention DGX Spark deployment, local document processing and model evaluation. They establish demand for engineering deliverables, not high returns from unattended hardware. Some prices are low for the requested scope. The [project review](project-options.md) distinguishes worldwide opportunities, an ineligible US-only example and seller asking prices.

Three offers are worth testing: a fixed-scope local-model decision report; a bounded document-processing batch with quality checks; and a small LoRA experiment with handover. They allow checkpointed execution around personal work and do not require a continuously available public API.

The model's illustrative EUR 2,500 project leaves EUR 2,025 after a 15% marketplace reserve and EUR 100 direct expenses. Six can cover the PGX cash purchase basis; eleven cover PGX plus the Mac's net price. However, at 25 owner hours valued at EUR 60/hour, only EUR 525/project remains after labor. Some projects would also be feasible using rented cloud compute: their whole margin should not be attributed to owning GPUs. These are proposed economics to validate, not quoted client commitments.

## 7. Recommended sequence

Preserve the PGXs' current environment for personal and project work. Investigate Lium Spot admission before any installation. Prepare one narrowly scoped project offer and measure actual delivery effort. After the Mac arrives, test a request-draining inference route first; investigate CI only after admission, concurrency, payout and licensing questions are resolved. Do not add a Mac mini solely on the strength of the rate table: first prove the exact admitted class and paid activity on an available eligible machine. Katara and TAH merit small, separately measured trials. No combination should double-count the same machine's time or stack mutually exclusive VM and inference income.

The [pilot](pilot.md) defines a single-owner queue, stop measurements and decisions based on money received and personal-use disruption. Re-run [calculate.py](calculate.py) when actual free hours, power, job prices and paid occupancy are known.
