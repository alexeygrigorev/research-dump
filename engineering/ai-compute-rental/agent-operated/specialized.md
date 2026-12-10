# Specialized background workloads: rendering, video and storage

**Checked 11 December 2026.** This expands the previous rental and flexible-use reviews for two Lenovo PGX GB10 / Linux ARM64 machines and the ordered Apple Silicon Mac. The owner now accepts daily review while an agent operates the service. This review did not install workers, enroll nodes, buy tokens, contact operators or accept customer work.

## Decision

No additional route in this specialized screen clears all three conditions today: demonstrated admission for these exact machines, independently supportable income, and owner-controlled interruptions. Several services have real workloads and programmatic operations, but those facts do not resolve compatibility or the right to stop accepted work.

The useful distinctions are:

- **Rendering:** buying renders from an Apple device is different from being paid as an Apple GPU worker. Render's separate general-compute subnet has its own hardware rules and non-interruption obligations.
- **Video and AI:** Livepeer has real service fees, but its new Agent workload program has temporarily paused onboarding because early demand was smaller than operator supply. Theta exposes useful operator RPCs, but its current GPU client documentation does not qualify GB10 ARM64 or Apple GPUs.
- **Storage:** Storj and Sia can run with little operator attention after setup, including on ARM-capable software. Their revenue is tied to used disk and bandwidth, not the expensive GPUs. Several terabytes cannot plausibly repay the computers from storage fees.
- **Points and pending balances:** SheepIt rendering credits and Silicon Network's currently disabled payouts do not provide present cash recovery.

Sogni's creative worker path is examined separately in the network review, so it is not duplicated here.

## Candidate screen

| Route | Compensation established by primary material | Hardware fit for this fleet | Owner-use / daily-check fit | Assessment |
| --- | --- | --- | --- | --- |
| Render traditional rendering | RENDER rewards for eligible operator work/availability | No exact PGX ARM64 or paid Apple-worker admission verified; node guide asks CUDA NVIDIA | Frame scheduling could be automated, but exact stop and onboarding conditions need confirmation | Ask about exact hardware only; do not install on assumed compatibility |
| Render / Dispersed general compute | Cohort-dependent RENDER emissions and job rewards | RNP-021 explicitly excludes Apple; no GB10 admission established | Accepted work must finish uninterrupted unless customer/network stops it | Poor match for arbitrary personal-use takeover |
| Livepeer video transcoding | Service fees plus distinct LPT protocol rewards | NVIDIA NVENC route; no complete PGX ARM64 runtime qualification; no Apple GPU path found | Public networking, active-set stake and ongoing operation | Operational business, not an effortless passive add-on |
| Livepeer Agent workloads | Work exists, but early traffic includes API passthrough | Local GPU capabilities are still being prepared for this product | New operator onboarding temporarily paused on 8 December | Watch, no near-term income budget |
| Theta EdgeCloud GPU client | USD-denominated job/rental rewards paid in TFUEL; no TFUEL stake required for this client | Official current guide specifies Intel/AMD CPU plus NVIDIA GPU, Ubuntu/Windows; exact PGX/Apple route unverified | CLI/RPC is agent-friendly; stop command does not establish payout-preserving preemption | Compatibility inquiry before any trial |
| Theta Edge Node app | TFUEL for relay/compute work | macOS app exists; that does not prove Apple GPU acceleration or current M5 eligibility | Background dispatch; monthly pending/reward records | Small unpriced experiment only, not a GPU-return forecast |
| Storj | Used storage and egress, currently paid in USDC | ARM64 release/build route exists; GPU unused | Could coexist with personal GPU work, but must preserve disk/network availability | Minor complement only if space and uptime already exist |
| Sia hostd | Storage contracts paid in Siacoin | Linux ARM64 route exists; GPU unused | Persistent contracts, open ports and collateral; cannot discard data when reclaiming disk | Poor fit for this capital-recovery goal |
| SheepIt | Non-transferable priority points for future renders | Exact current fleet compatibility not needed for this decision | Helpful for one's own rendering work | Cost avoidance, not a cash-income route |
| Silicon Network | Published 70% operator share, but payouts currently disabled | Apple engine exists; Linux worker route also advertised, exact fleet admission unverified | Potentially automatable later | Pending balances are not present income |

The rest of this note records the evidence that changes these judgments. A functional worker, a rate card, an aggregate network fee and an actual owner receipt remain different observations.

## 1. Render: separate the customer, rendering-worker and compute-worker paths

The current [node-operator guide](https://know.rendernetwork.com/general-render-network/what-role-am-i/how-to-get-started-1) has an onboarding queue and recommends CUDA-enabled NVIDIA hardware. It does not establish paid Apple-worker or Linux ARM64 GB10 admission. The [Apple Octane X guide](https://know.rendernetwork.com/getting-started/using-octane-x-for-apple) describes Apple creators submitting scenes to network CUDA GPUs. It is not evidence that the owner's Mac can receive paid network rendering jobs.

Likewise, an Apple M4 benchmark-output example on the [compute waitlist FAQ](https://know.rendernetwork.com/general-render-network/what-role-am-i/how-to-get-started-1/render-compute-network-gpu-compute-node-waitlist-faq) demonstrates that a benchmark can run on a Mac; it does not certify that Mac as an accepted paid compute node. The same FAQ warns that cohort entry and assigned work are not guaranteed and discourages buying hardware solely for participation.

Render's separate general/AI-compute subnet is governed by [RNP-019](https://github.com/rendernetwork/RNPs/blob/main/RNP-019.md) and its implemented [RNP-021 expansion](https://github.com/rendernetwork/RNPs/blob/main/RNP-021.md). Selection depends on approved hardware, cohort membership, Linux, bandwidth and performance. RNP-021 explicitly excludes Apple hardware at present. No GB10-specific approval was found. New-chip approval is possible, but is a future gate, not permission implied by NVIDIA branding.

For this compute route, [Dispersed's operator terms](https://dispersed.com/node-operator-terms-of-service) require accepted jobs to run through completion unless the network or customer pauses/terminates them. An operator-abandoned incomplete job receives no reward and damages reputation. A daily monitoring agent can reduce failures; it cannot convert this contract into arbitrary interruptible capacity.

Two current-source traps deserve preserving:

- OTOY's [2026.5 release](https://render.otoy.com/forum/viewtopic.php?t=85834) announces native **RTX Spark** device binaries, explicitly **Windows only**. A Spark product name or matching compute-capability number does not demonstrate a Linux ARM64 Lenovo PGX worker. Renderer support also does not automatically confer network admission.
- [RNP-025](https://github.com/rendernetwork/RNPs/blob/main/RNP-025.md), dated 19 November 2026, remains marked **Draft** in the retrieved repository. Its proposed 20% operator-reward increase must not be used as an implemented rate. Customer hourly prices and emission examples are not a realized host ROI.

**Next useful evidence:** written confirmation of the exact PGX OS/architecture or M5 paid-worker path, the admitted cohort, actual jobs and normal stop semantics. No such confirmation is in hand.

## 2. Livepeer: real fees, but the new agent-workload entry point is paused

The [provider page](https://livepeer.org/compute), read on 11 December, displayed **USD 732.1 service payouts over 24 hours** and **USD 22.1K protocol rewards over 24 hours**. These are network-wide displayed aggregates. They are neither a per-GPU payout nor the same type of revenue. Do not divide them equally among nodes or treat protocol emissions as purchased compute demand.

For classic transcoding, the [first-orchestrator tutorial](https://docs.livepeer.org/network/tutorials/run-your-first-orchestrator) requires NVIDIA NVENC, public reachability, ETH for Arbitrum gas and sufficient LPT stake/delegation to reach the active set. Its retrieved example uses the top-100 stake condition. Reward calls and price/availability monitoring are automatable, but stake cost, gateway selection, traffic, gas and hardware operation remain real obligations. Current [hardware guidance](https://docs.livepeer.org/network/reference/hardware) does not establish a complete GB10 Linux ARM64 path or an Apple GPU worker. Generic NVIDIA detection is insufficient; the exact encoder, binary/container architecture and assignment route require testing.

The material new finding is the official team's [8 December Livepeer Agent update](https://forum.livepeer.org/t/livepeer-agent-updates/3424): new orchestrator onboarding is temporarily paused because supply outpaced early job volume. Current Agent traffic substantially uses upstream API passthrough; competing with locally executed GPU models is being developed. The article distinguishes activated beta users from paying demand and describes self-serve billing as a forthcoming step. This applies to the new Agent workload program, not a claim that the entire established Livepeer transcoding network is shut.

**Assessment:** capable of agent supervision, but not a present low-friction new income route for this fleet. Keep the Agent program on a watch list until onboarding reopens and local workloads match GB10 or Apple hardware. Do not buy LPT or set up an active orchestrator based on the displayed total protocol rewards.

## 3. Theta: good operator observability does not solve hardware or stopping rights

Theta's [1 December GPU-host guide](https://blog.thetatoken.org/how-to-add-your-gpu-to-theta-edgecloud/) describes an EdgeCloud client with configurable rental prices, automatic jobs and no required TFUEL stake. USD-denominated earnings are converted to TFUEL and distributed monthly. Its CPU requirement is Intel/AMD, with Ubuntu or Windows and NVIDIA graphics; it does not establish Linux ARM64 GB10 or Apple GPU eligibility. This client is separate from the desktop Edge Node and from Elite Edge Node staking.

For automation, the [operator CLI](https://docs.thetatoken.org/docs/theta-edgecloud-client-cli-guide) exposes start, stop and status. The [local RPC API](https://docs.thetatoken.org/docs/theta-edgecloud-client-rpc-apis) exposes status, deployments, inference jobs and USD reward totals. An authorized local agent could build a daily statement from those records and compare it with wallet receipts. The example JSON in documentation is not observed customer demand or a rate for this PGX.

However, a stop command alone does not establish that accepted work drains, remains payable or incurs no reliability penalty. That stopping contract is still unverified. Customer-facing EdgeCloud MCP can provision rented resources; its presence is not evidence that a provider can autonomously sell interruptible capacity.

The [ordinary Edge Node app](https://docs.thetatoken.org/docs/setup-theta-edge-node) supports macOS and relay/compute jobs, with displayed pending earnings and monthly distribution. That establishes an application route, not a verified native M5 GPU worker, quantified traffic or net income. CPU/bandwidth tasks might be a small background experiment on an already-on computer, but should not be priced like CUDA GPU rentals.

## 4. Storage: a measurable low ceiling on the storage-fee component

### Storj

Current [payout documentation](https://storj.dev/node/payouts) lists rates effective **1 September 2026**: **USD 1.35 per used TB-month**, **USD 1 per TB egress**, and **USD 1 per TB audit/repair traffic**. It now specifies **USDC on Ethereum L1**, not STORJ-token payouts; zkSync was sunset on that date. Small earnings can carry forward until the fee-dependent minimum payout threshold is met. Older online estimates using USD1.50 storage/USD2 egress or STORJ settlement are stale for this snapshot.

[Prerequisites](https://storj.dev/node/get-started/prerequisites) require persistent availability, with 99.3% minimum monthly uptime. Customer utilization is unpredictable and the guide discourages buying equipment solely for Storj. The published [release build configuration](https://github.com/storj/storj/blob/main/release.docker-bake.hcl) includes ARM64; this establishes a software architecture route, not a successful enrollment on the user's PGX. GPU acceleration has no revenue advantage here.

Using the existing frozen exchange rate USD1.0855/EUR, **two TB continuously occupied by payable data for a full year produce USD32.40, approximately EUR29.85, in storage fees**. This assumes actual occupancy, not merely offering a two-TB allocation. It excludes egress income, which has not been forecast, as well as fee/holdback effects. The ordered Mac's nominal two-TB SSD is not assumed to be entirely available.

For comparison, at EUR0.2994/kWh, an extra continuous **5W costs EUR13.11/year**; a whole PGX at the earlier illustrative **40W idle costs EUR104.91/year**. If the machine would already be on, charge only incremental power; if storage keeps it on, charge the extra operating time. These scenarios are not wall measurements. Storage alone is not a reason to run an otherwise idle PGX or purchase more disks for this goal.

### Sia

The official [hosting page](https://sia.tech/provide-storage) displayed Siascan data dated 10 December: **USD1/TB-month median asking storage price**, 526 providers and 3.22PB used out of 7.73PB offered. This network occupancy is not a new host's expected fill or guaranteed price. At that asking rate, two fully occupied TB would represent only USD24/year in storage fees before other income/costs.

The [Linux setup](https://docs.sia.tech/provide-storage/setting-up-hostd/linux/other) includes ARM64. Hosting nevertheless locks Siacoin collateral in persistent contracts and requires retaining/proving customer data until contract end. Loss or failure to prove data can forfeit collateral. An agent can monitor disk, proofs and wallet balance; it cannot make retained data freely disposable when the owner wants the space. This is a separate storage operation with little use for these GPUs.

## 5. Two tempting paths that do not presently pay cash

**SheepIt:** the [official FAQ](https://api.sheepit-renderfarm.com/faq) defines points as priority for rendering one's own frames and says they are non-transferable. This can reduce future rendering expense, but no cash-payout route was established. It should not be added to euro revenue.

**Silicon Network:** its [model publishing page](https://www.siliconnetwork.io/marketplace/publish) advertises a 70% operator share, Apple-engine participation and operator review, but explicitly states that payouts are currently off and balances remain pending. A royalty percentage cannot establish present income when cash settlement is disabled. A future payout launch would be a reason to recheck, not to buy another Mac now.

## What agent control genuinely changes

For an admitted service, an agent can collect job and payout ledgers, watch whole-machine power, stop new admission where supported, drain work, restart a failed approved service and produce a daily exception report. Use explicit service-state rules and preserve customer jobs. Periodic diagnosis is more useful than repeatedly restarting a node with no work.

It cannot fix a missing ARM64 worker, create paying demand, turn an emission into a customer fee, release locked collateral, change the stopping contract or make an inactive payout system settle money. These are the reasons most candidates above remain lower priority than a confirmed creative/batch worker on the existing machines.

Machine-readable evidence: [specialized.json](specialized.json). Every income number in this note is either a dated provider/network observation or explicitly conditional arithmetic; none is a promise of earnings for the user's hardware.
