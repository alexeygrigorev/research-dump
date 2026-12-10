# Automatically dispatched compute: new options for an agent-operated setup

**Research date: 11 December 2026, Europe/Berlin.** This supplements the existing PGX rental and flexible-use reviews. It tests a narrower proposition: can a network supply paying jobs automatically while an agent operates the worker and the owner reclaims the machine for personal work?

## Decision

**Sogni is the strongest new technical lead for these particular machines.** It has a dedicated Linux ARM64/GB10 worker, an Apple Silicon route, public activity telemetry and an optional subscription revenue pool paid in USDC. This is materially stronger evidence than a generic “NVIDIA supported” claim. A first PGX experiment would use **one existing machine**, subject to confirming Lenovo admission, an eligible license and usable payouts. A second PGX could remain available for the owner's work. **The live public mint page showed zero mints left during this review**, but secondary listings with active metadata were observed at 0.09 and 0.10 ETH. Their actual admission and transfer eligibility still need verification. The separate native Mac route remains worth checking first on hardware already ordered.

This is a **conditional pilot recommendation, not an earnings forecast or a recommendation to purchase an NFT now**. No platform examined here demonstrates that a home PGX, freely interrupted by its owner, earns enough to recover its purchase price in a year. No account was created, license purchased, worker installed or third party contacted during this research.

| Route | Fit for these devices | Owner-controlled use | Recommendation |
| --- | --- | --- | --- |
| Sogni Comfy Spark worker | Explicit GB10/ARM64 runtime; documentation names NVIDIA DGX Spark, so Lenovo acceptance remains untested | Short dispatched jobs; verify ordinary stop/drain behavior | Conditional license route: zero new mints; secondary active asks 0.09 / 0.10 ETH require eligibility checks |
| Sogni Studio Pro Worker Mode | Explicit Apple Silicon application | Disconnect control; measure active-job completion behavior | Test an already-owned/arriving Mac before buying a mini |
| Sogni DeepSeek Spark pair | Explicit two-DGX-Spark recipe; exact Lenovo pair unverified | Occupies both machines and has restart/warm-up costs | Secondary experiment after single-node economics |
| NuNet | ARM builds and payment protocol exist; exact GB10 provider path and public paid demand not demonstrated | Offboarding exists; active contract handling needs verification | Watch / resolve contradictions first |
| Akash | ARM evidence is mixed across current provider pages; no exact GB10 acceptance evidence | Tenant leases have continuity obligations | Existing secondary lead, not a short-job substitute |
| Nosana / Golem | Current documented provider paths require x86-64 | Irrelevant until architecture support changes | Exclude for stock PGXs and Apple Silicon |
| Fluence / Hyperbolic / Prime Intellect | Current supplier programs favor datacenters or commercial partners | Contract-dependent | Not a self-service home-worker solution |
| Aethir / ComputeHorde | Admission, collateral/staking or service obligations; no GB10 confirmation | Interruption can affect rewards or collateral | Poor fit for this owner's desired passivity |
| Lilypad / Bacalhau | Closure / orchestration tooling respectively | No established current paid home-worker route | Do not put income in the model |

## 1. Sogni: why the hardware evidence is unusually good

The [Spark release notes](https://docs.sogni.ai/run-a-worker/fast-worker/release-notes/comfy-worker-spark/) identify **Linux ARM64, GB10 compute capability 12.1, R580+ drivers and `sogni/comfy-worker-spark`**. This is a separate image family from x86 Comfy workers and ARM machines with discrete GPUs. Qualified work includes image/editing, short video, music, speech and image-to-3D workflows. The model cache follows the qualification list; the 1.0.210→1.0.211 update alone adds approximately 130 GB. Sustained performance may throttle, and the thermal guard pauses new assignments rather than guaranteeing a particular throughput.

The [public release API](https://api.sogni.ai/v1/worker/releases), captured on 10 December at 23:06:57 UTC, independently returned `comfy-spark` version `1.0.211-spark`, its Docker repository and a digest matching the release notes. The curated [evidence snapshot](sogni-public-snapshot.json) preserves this result.

**Remaining compatibility gate:** a GB10 runtime is a strong technical match for Lenovo PGX, but the documentation names NVIDIA DGX Spark and the installer performs qualification. We have not observed a Lenovo PGX pass that check. The correct question is whether Lenovo's device identification, installed OS and driver combination pass the current admission test. Do not substitute an x86 image or emulate x86 to bypass this uncertainty.

### Admission and costs before the first euro

The [worker-license documentation](https://docs.sogni.ai/rewards/nfts/) describes a **paid Fast Worker Prospect NFT**, purchased with ETH on Base. A performance/reputation-gated Upgrade unlocks higher earning capability. The current mint and upgrade prices were not verified and must be recorded before deciding whether the experiment is worthwhile. An old article's mint quote is not a present-day budget.

A read-only live check of the official [NFT page](https://nft.sogni.ai/) on 11 December 2026 displayed **0 mints left**, with links to a waitlist and OpenSea. No account or wallet was connected. This is a material admission gate: do not describe new-mint enrollment as immediately available. The current new-mint price and Upgrade fee remain unknown; no refundable-deposit claim was established.

The official-linked [OpenSea collection](https://opensea.io/collection/sogni-prospect-worker) did have secondary listings. Its cheapest observed offer, 0.0097 ETH, had **blacklisted** status and must be excluded from a usable-entry-cost estimate. Two listings whose public traits said **active** were 0.09 and 0.10 ETH, respectively. Their displayed total was approximately $281.54 for both, before unverified gas/fees; one cannot budget two licenses at the single cheapest active price. Public active metadata does not establish current worker admission, successful transfer or Upgrade entitlement. These are dated asking prices, not executed purchases or a recommendation to buy. A technically useful pilot still needs a verified eligible license at a bounded all-in cost.

See the [live license check](sogni-license-check.md) and its [structured observations](sogni-license-check.json) for the observation time, official contract match, listing details and Mac no-NFT comparison.

The [local-worker guide](https://docs.sogni.ai/run-a-worker/fast-worker/running-sogni-fast-worker-locally/) requires a separate license for each concurrently running GPU worker. It provides start, stop and diagnostic scripts. Managed dashboard upgrades explicitly finish the current job before recreating the worker; **the same guarantee was not established for an ordinary stop command**. An agent needs a verified drain mechanism. Checking idleness and then stopping is only best effort: a new assignment could arrive between those actions, so it is not proof of clean preemption.

The [worker FAQ](https://docs.sogni.ai/run-a-worker/fast-worker/fast-worker-faq/) allows stopping before demanding personal use and explains why being connected does not guarantee assignments. Heavy concurrent personal work can reduce performance and job success. The practical operating model is scheduled availability plus completion of accepted jobs, with the owner setting the maximum tolerated wait to reclaim the machine.

### What pays, and when

There are two distinct streams. Ordinary eligible jobs settle in SOGNI tokens. Optional subscription jobs accrue a share of the monthly worker pool instead of also receiving per-job SOGNI. The [subscription terms](https://docs.sogni.ai/pricing/unlimited-plan-details/) allocate 51% of reconciled eligible subscription revenue to workers, proportionally to their recorded work. Refunds, chargebacks and other adjustments mean an in-month estimate is not final cash.

The [USDC payout guide, updated 4 December 2026](https://docs.sogni.ai/run-a-worker/fast-worker/subscription-payouts/), specifies **USDC on Base, a 1 USDC minimum and approximately 30 days after UTC month end**. A fresh check of the [broader subscription terms, updated 9 December](https://docs.sogni.ai/pricing/unlimited-plan-details/), confirms the same approximate 30-day timing. Wallet activation takes 24 hours; automatic payout runs follow separately. Some accounts may still show “USDC payouts coming soon.” USDC receipt and EUR bank receipt are separate events; conversion costs remain outside these quoted terms.

A short pilot can establish admission, jobs, power and accrued revenue. **It cannot establish monthly-pool cash realization within 14 days.** A complete financial trial must run through an actual finalized payout cycle. Do not count tokens at an optimistic price, unfinalized subscription estimates or advertised future airdrops as euros recovered.

### Actual activity, with the right interpretation

We queried documented public APIs without credentials. For the last complete UTC day available at capture, **9 December 2026**, the Fast network reported:

| Counter | Network-reported value | What it establishes |
| --- | ---: | --- |
| `jobCompleteWorker` | 444,108 | Worker completion events occurred |
| `subscriptionJobCompleteWorker` | 403,155 | A substantial subscription-work stream existed |
| `jobErrorWorker` | 829 | Errors exist and should enter pilot accounting |
| `connectedSecWorker` | 40,184,587 | Aggregate connected time, not one host's uptime |
| `workSecWorker` | 28,630,105 | Aggregate recorded work time |

Source: [daily analytics endpoint](https://api.sogni.ai/v1/analytics/day?date=2026-12-09&network=fast), interpreted using the [worker analytics documentation](https://docs.sogni.ai/api-reference/worker-analytics/). These are platform-reported counters, not independently audited demand, unique customer orders, GB10 earnings or bank receipts. Render-credit and dollar-looking counters were deliberately excluded from income calculations.

At 23:06:52 UTC on 10 December, the [model-demand endpoint](https://api.sogni.ai/v1/model-demand?network=fast) reported 400 active jobs and 103 queued across model rows. Only **29 were waiting for worker capacity**; 71 were limited by customer concurrency and three had other causes. Krea 2 Identity Edit accounted for 16 capacity-waiting jobs. The Spark-specific DeepSeek model had nine ready workers, 16 active jobs and none waiting. These are momentary observations, not a sustained shortage or forecast.

The distinction comes directly from the [model discovery reference](https://docs.sogni.ai/api-reference/model-discovery/): `jobsWaitingForWorker` is useful for capacity analysis; `jobsQueued` also contains work that an extra worker cannot accelerate. An agent that chases the largest raw queue would make poor allocation decisions.

The platform's [September worker-economics article](https://blog.sogni.ai/blogs/what-a-gpu-earns-on-sogni/) also includes later observed monthly results, beyond its headline forecasts. In one managed fleet, estimated September accrual was $195 per RTX 4090 at 73.7% uptime and $307 per RTX 5090 at 84.4% uptime. The subscription component was still an estimate at the October capture. Neither class is GB10 or Apple Silicon, the sample was not random, and these figures are **not transferable hourly rates or proof of withdrawal**. They are useful mainly as a warning against assuming effortless four-figure monthly income from a compact workstation.

## 2. Two Sogni variations worth retaining

### Mac Studio / a possible Mac mini

[Studio Pro Worker Mode](https://docs.sogni.ai/run-a-worker/studio-pro-worker-mode/) is a native Mac route that accepts jobs for installed models. It recommends keeping at least 70 GB free, provides job and earnings history, and lets the owner disconnect. Subscription participation is optional; the same pool is available to eligible Mac workers. The [Mac application overview](https://docs.sogni.ai/sogni-create/studio-pro/) specifically describes contributing Apple Silicon compute. The official [Fast-versus-Mac comparison](https://blog.sogni.ai/blogs/run-a-sogni-fast-worker/) explicitly says **the Mac worker needs a Sogni account and no NFT**. The [application directory](https://www.sogni.ai/super-apps) offers the Studio Pro download in its free Mac application listing. Consequently the exhausted Fast-worker mint does not block this separate Mac entry path.

This makes an existing Mac a sensible measurement device. It does **not** make a newly purchased mini an established passive-income investment. Exact model admission, assignment frequency, power, income and headless recovery should first be observed on hardware already available. Mac results must not inherit the Nvidia forecast. Account enrollment and usable payouts still need to be observed; no-NFT entry is not a revenue guarantee.

### Both PGXs as one inference worker

Sogni publishes a [two-DGX-Spark DeepSeek recipe](https://docs.sogni.ai/run-a-worker/fast-worker/dgx-spark-deepseek-pair/): two ARM64 systems connected directly by QSFP become **one worker with one NFT**. It uses about 110 GB memory per machine and needs roughly 200 GB storage each. The recipe pins its model/runtime, has startup acceptance tests and automatic recovery, and keeps the sidecar offline while loading. Initial startup can take 15–30 minutes; later starts take minutes. Both systems are effectively committed while serving.

This is interesting because the owner already has two machines and the public API shows model activity. It ranks below a single-PGX Comfy trial because exact Lenovo acceptance, effective earnings and safe draining remain unverified, while both personal-use machines become occupied. The advertised fully-busy throughput is not utilization or revenue evidence. A published stop command alone does not establish that active requests are preserved.

## 3. What an operating agent can actually improve

This is a proposed control policy, not a deployed service. It reduces operational labor; it cannot manufacture customers or guarantee allocation.

1. **Before an availability window:** confirm the owner's reservation, healthy host, required driver/runtime, persistent cache, sufficient disk and the approved worker version. A read-only release comparison should not trigger an unattended installer or an unreviewed upgrade.
2. **During availability:** collect actual wall-meter kWh, connected/work/priming/model-switch/error time, completed jobs and earnings. The public analytics reference provides separate counters; they must not be added indiscriminately or mislabeled as billable time.
3. **When personal work starts:** stop admission through a supported mechanism, finish the active job within the agreed limit, and release compute. If no verified drain exists, expose that limitation instead of claiming instant clean preemption.
4. **For recovery:** allow bounded retries of an already-approved worker configuration, back off after repeated faults and alert on persistent failure. Do not restart continually into a thermal, storage or authentication problem.
5. **Daily human review:** report accrued, finalized, paid-to-wallet and converted-to-EUR amounts separately; include kWh cost and owner time. Report the worst reclaim delay, failure rate and any payout or license change requiring a decision.

The public Sogni activity interfaces are particularly useful here. A modest polling interval and backoff on rate limits are adequate. A workload should move to a different machine or model only when eligibility, free capacity and measured contribution justify the switch; a one-minute queue spike is insufficient.

## 4. Broader network screen: why the other names do not yet beat it

All links below were reviewed for this 11 December research snapshot. “Not verified” means the source does not establish this specific home-host opportunity, rather than proving the platform can never support it.

| Network | Current primary evidence | Consequence for this owner |
| --- | --- | --- |
| Nosana | The [host service guide](https://learn.nosana.com/hosts/host-service.html) requires x86-64 Linux. Its managed service and diagnostics would otherwise be convenient. | Stock PGX ARM64 and Apple Silicon are outside the documented host path. A Nosana operator also using Sogni does not establish Nosana GB10 support. |
| Golem | The [provider FAQ](https://docs.golem.network/docs/providers/provider-faq) explicitly restricts providers to Linux x86-64 and excludes ARM/Apple Silicon. | Exclude for these devices. GLM economics are irrelevant until the provider architecture works. |
| Fluence | [Connect Servers](https://fluence.dev/docs/connect_servers/overview) describes Tier 3/4 datacenter requirements, Talos/Kubernetes, AMD/Intel server CPUs and a 10 GbE customer interface. | A home ARM workstation is not the documented supplier profile. |
| Hyperbolic | The [supplier program](https://www.hyperbolic.ai/suppliers) uses commercial qualification and integration. Interruptible capacity is something to discuss in supplier terms. | A possible negotiated partnership, not verified automatic admission of two home GB10s. |
| Prime Intellect | The recent [Prime Edge announcement](https://www.primeintellect.ai/blog/prime-edge) describes partner datacenter/neocloud infrastructure. Older open training contributions are separate programs. | No current self-service paid PGX worker route established. Research participation is not automatically paid capacity. |
| Aethir | [Cloud Host onboarding](https://docs.aethir.com/aethir-cloud/aethir-cloud-host/cloud-host-portal-guide/get-started) includes approval, ATH activation/staking and service obligations. | Unverified hardware/location acceptance and economic obligations conflict with carefree interruptions. Do not buy staking tokens merely to investigate. |
| ComputeHorde | Its [official repository](https://github.com/backend-developers-ltd/ComputeHorde) describes Bittensor **subnet 12**, specific executor classes and collateral/slashing for organic work. | No documented GB10 executor class; competitive miner operation and collateral are not low-maintenance idle revenue. Do not confuse it with subnet 27. |
| Akash | The [provider overview](https://akash.network/use-cases/providers/) mentions ARM64, while its FAQ gives an x86-64 setup path. It operates paid tenant leases and matching/bidding. | Existing watch-list candidate; exact ARM64/GB10 deployment and lease continuity still need proof. Automatic bidding does not imply free interruption of accepted leases. |
| Lilypad | Its founder's [closure announcement](https://blog.lilypad.tech/lilypad-announces-closure) says company operations ceased on 30 September 2025, while code and some infrastructure may remain. | Old reward guides and roadmaps do not establish a current commercial earning program. |
| Bacalhau | The [generic decentralized-compute-network project](https://github.com/bacalhau-project/generic-dcn) is infrastructure for building a compute/payment network. | Useful orchestration technology does not itself supply paying customers to this owner. |

### NuNet deserves a precise “unresolved,” rather than an outdated rejection

The [current NuNet site](https://www.nunet.io/) says its network launched on 2 March 2026 and describes automated matching and NTX settlement. The [appliance overview](https://docs.nunet.io/appliance/about/) includes contracts and provider payments. A blanket claim that NuNet is still payment-free would therefore be unsupported.

However, the [DMS reference](https://docs.nunet.io/reference/dms/device-management-service/) still says peer-to-peer payments are absent from its current release. It supports ARM binaries but says native macOS cannot act as a provider. The [appliance installation guide](https://docs.nunet.io/appliance/install/) offers an ARM Mac virtualization path and makes broader GPU-access claims. These pages do not establish a tested PGX GB10 worker or a paid Apple GPU path. The conflicting platform/payment statements must be reconciled against an exact released version.

[Onboarding documentation](https://docs.nunet.io/reference/dms/device-management-service/docs/onboarding/) provides GPU resource selection and offboarding. That proves administrative controls exist, not how an in-progress paid contract handles withdrawal. The [technology description](https://www.nunet.io/technology) also places live mid-execution migration on the roadmap, despite broader migration language elsewhere. No public workload-to-payout sample for a home GB10 was established. Keep NuNet as a technical follow-up only; assign no expected income yet.

## 5. Evidence needed to promote a candidate

The stages are: **compatible runtime → accepted device/account → assigned paid jobs → accurate accrued amount → finalized entitlement → wallet payment → realized EUR**. Each is a separate gate.

For the first Sogni PGX trial, obtain a current paid-license quote and exact-device acceptance before spending; verify the account's payout availability; then record at least two availability schedules and actual reclaim delays. Compare measured cash contribution with the existing tariff and capital model. A full-purchase-payback claim needs a complete payout cycle and sustained evidence across changing network demand. A second device or a new Mac mini should be justified by those measurements rather than by another GPU model's marketing example.

Machine-readable findings are in [networks.json](networks.json). The public aggregate snapshot contains no personal wallet, account or worker identifiers.
