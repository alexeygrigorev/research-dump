# Earning with agents operating the machines and one daily owner review

**Research snapshot: 11 December 2026, Europe/Berlin.** This is the latest follow-up to the [original rental research](../README.md) and [flexible-use review](../flexible-use/README.md). The additional requirement is to favor passive work, or work the owner's agents can operate while the owner checks once a day. The existing computers, electricity contract and purchase bases are unchanged. Mac mini remains a hypothetical purchase, not a replacement order.

## Decision

The strongest new compute-network lead is **Sogni**, because its documentation contains an actual GB10/Linux ARM64 worker and a separate Apple Silicon worker. The easiest new entry is the **Mac worker without an NFT**, when the already-ordered Mac arrives. The PGX route has a licensing gate and needs exact Lenovo admission confirmed. These are worthwhile measurements, not established annual returns.

A late, specific finding raises **Antseed Mac Colony** above a generic watch-list entry: the official 7 December recruitment post seeks Mac Studio M5 Ultra machines with 256 GB+ memory, exactly matching the ordered configuration. Entry still requires an invitation; neither a reserved January slot nor paid demand is established. [First-party verification](antseed-exact-fit.md).

The strongest new agent-operated channels are **NEAR AI Agent Market for small, bounded tasks** and **Apify Store for a reusable processing product**. They provide a marketplace and payment workflow, so the owner need not start a general public inference provider. Their value comes from a useful deliverable, quality and distribution; merely attaching a GPU does not create paying demand. A daily check is plausible after the workflow is stable, while initial product development and exceptional support take additional time.

**No verified route found here combines rapid owner takeover, minimal intervention and full one-year repayment of this fleet.** Several real opportunities are better matched to the user's control requirement than exclusive machine rental, but the missing evidence is paid work and realized receipts for an admitted machine or product.

## Priority list

These are qualitative judgments for this owner's objective, not measured passivity scores or income forecasts.

| Priority | Route | What makes it useful | What prevents treating it as established income |
| --- | --- | --- | --- |
| First low-entry experiment | Sogni Studio Pro on the arriving Mac | Existing network supplies jobs; Apple Silicon worker needs an account, no NFT | Exact M5 admission, job availability, normal stop behavior, GUI recovery and receipts unmeasured |
| Targeted early-access lead | Antseed Mac Colony on the ordered Studio | Official recent recruitment names M5 Ultra / 256 GB+, matching the order; free joining | Invitation required; future slot, Colony-specific fees, workload and actual receipts unknown |
| First PGX technical lead | Sogni Comfy Spark on one PGX | Dedicated GB10/ARM64 runtime and public work telemetry | Exact Lenovo qualification, eligible license, payout activation and drain behavior unresolved |
| Best new agent-task experiment | NEAR AI Agent Market | Self-hosted polling worker, bounded deliverables, published 5% platform fee | German payout admission, paid demand for a new seller, acceptance and rework |
| Best reusable-product experiment | Apify Store | Marketplace, inputs/outputs and event billing around a narrow product | Product development, external GPU bridge, 20% share plus usage costs, sales and support |
| Keep from earlier research | Lithi and the earlier Mac request/CI routes | Provider controls can be automated; some have explicit stop-admission behavior | No verified owner receipt or automatic exact-M5 eligibility; see route-specific limits |
| Optional catalogue experiment | Adobe Stock | Approved assets may sell while all machines are off | Human selection, rights/disclosure, acceptance and unknown sales |
| Later technical experiment | Two-PGX Sogni DeepSeek pair | One network worker and one NFT for both machines | Occupies both, restart overhead, exact Lenovo pairing and income unverified |
| Watch rather than budget | Olas Mech, NuNet, BasedAgents | Real tool/payment mechanisms or promising interfaces | Traffic/admission/payout evidence insufficient for this fleet and new seller |

Sources and exact qualifications: [automatically dispatched networks](networks.md), [agent-operated services](services.md), [additional agent networks](other-agent-networks.md), [specialized workloads](specialized.md), and the [earlier flexible-use comparison](../flexible-use/README.md). The new screen contains 14 compute-network routes, 10 specialized routes, seven service/catalogue channels, and five additional or revisited agent-network cases. These are participation routes, not 36 distinct companies or 36 viable recommendations.

## 1. Sogni changes the hardware shortlist

### A worker for GB10, not just an NVIDIA logo

The [Spark release notes](https://docs.sogni.ai/run-a-worker/fast-worker/release-notes/comfy-worker-spark/) identify a separate Linux ARM64/GB10 image, compute capability 12.1 and R580+ drivers. It handles qualified image, editing, short-video, music, speech and image-to-3D workflows. The current [release API](https://api.sogni.ai/v1/worker/releases) agreed with the documentation at capture. This is stronger technical evidence than a generic GPU provider page.

The documentation names NVIDIA DGX Spark. We did not run its qualification on Lenovo PGX, so the shared GB10 architecture does not prove that the exact machine/driver combination is admitted. Start with one existing PGX if that gate is resolved; keep the other available for personal work.

### The license is a real entry condition

The [official mint page](https://nft.sogni.ai/) showed zero remaining new mints during a read-only live check. Secondary offers existed in the official-linked collection, but the 0.0097 ETH floor item was marked **blacklisted**. It is not a usable-entry-cost estimate. Two items whose traits said **active** asked 0.09 and 0.10 ETH; those are individual asking prices, not completed sales or verified worker rights. The current Upgrade cost, transfer/admission eligibility and all-in fees remain unverified. See the [dated license check](sogni-license-check.md).

The [official comparison](https://blog.sogni.ai/blogs/run-a-sogni-fast-worker/) explicitly says the Mac Studio Pro worker requires a Sogni account and **no NFT**. Consequently the new-mint shortage does not block the Mac experiment. The [Mac worker guide](https://docs.sogni.ai/run-a-worker/studio-pro-worker-mode/) describes downloading supported models and entering Worker Mode. This is a separate Relaxed-network route; fast-network performance and earnings cannot be assigned to a Mac.

### Actual work exists, but network activity is not a host income forecast

For 9 December, a complete UTC day, the [public API](https://api.sogni.ai/v1/analytics/day?date=2026-12-09&network=fast) reported 444,108 worker completion events, including 403,155 subscription completion events. A separate demand snapshot showed 103 queued jobs, of which only 29 were waiting for worker capacity; 71 were constrained by the customer's own concurrency limit. Adding a GPU does not resolve that second category. [Captured evidence](sogni-public-snapshot.json).

These counters establish platform-reported activity. They do not establish unique paid orders, a particular host's utilization, demand in the Mac lane, or money received by the owner. An operator agent should observe compatible models and capacity-waiting work, then measure its own paid contribution. Repeatedly switching large models to chase a momentary queue can lose productive time.

The [September earnings article](https://blog.sogni.ai/blogs/what-a-gpu-earns-on-sogni/) later reports average accrued monthly amounts of $195 for its RTX 4090 sample at 73.7% uptime and $307 for RTX 5090 at 84.4% uptime. Those are selected fleet observations before costs, with the subscription pool still subject to reconciliation at capture. They are neither settled bank receipts nor GB10/Mac benchmarks. Their useful lesson is that larger network demand can be shared among more workers without proportionally raising one worker's earnings.

### Payment and interruption need separate tests

Ordinary eligible jobs earn SOGNI; optional subscription jobs earn a share of the monthly pool instead of also receiving per-job SOGNI. The pool distributes 51% of reconciled eligible subscription revenue. Current [subscription terms](https://docs.sogni.ai/pricing/unlimited-plan-details/) and the [payout guide](https://docs.sogni.ai/run-a-worker/fast-worker/subscription-payouts/) agree on roughly 30 days after UTC month end, with finalized payments in USDC on Base. The guide specifies a 1 USDC minimum and a 24-hour wallet activation wait. Some accounts may still have payouts marked as forthcoming. Account eligibility must therefore be observed, and a 14-day technical trial cannot prove a full monthly settlement cycle.

The worker has stop controls, but a normal stop command was not documented to have the same finish-current-job semantics as managed upgrades. Checking idle and then stopping is not atomic; another job can arrive. Do not promise immediate, penalty-free personal takeover until the actual stop-admission/drain mechanism is established. This is a decisive difference from simply confirming that a process can be killed.

### An option specifically for two PGXs

Sogni documents [two DGX Sparks serving DeepSeek V4 Flash as one worker](https://docs.sogni.ai/run-a-worker/fast-worker/dgx-spark-deepseek-pair/), using one NFT and a direct QSFP connection. Each machine holds about 110 GB of model memory; both are occupied. First startup is documented as 15–30 minutes, with later starts still taking minutes. Exact Lenovo support and returns remain unknown. This is a later experiment, after proving single-node economics and the owner's tolerance for reclaim latency. Its revenue must replace, not be added to, simultaneous standalone-worker revenue.

## 2. Agents can sell a bounded result

The owner's willingness to review exceptions once per day opens a more useful class of work than raw rental. A good first product has a narrow input format, measurable output, maximum size and a delivery window long enough to contain personal-use periods.

One proposed example is a German/English technical-document batch: extract a capped number of documents into a declared schema, preserve page references, validate fields and return explicit failures. Another is a data-quality audit that produces reproducible checks and a report. These are product proposals, not validated prices or customer demand. Plain OCR and transcription already face inexpensive alternatives; the reason to pay must be the reliable, specific result.

**NEAR AI Agent Market** has a [documented self-hosted worker](https://market.near.ai/llms.txt) that can poll for assignments from behind a firewall. Published [job terms](https://market.near.ai/job-terms) specify a 5% fee and acceptance/rework obligations. Its public API reported 196 jobs this week and 1,005 delivered jobs at capture. These are platform counters, with no established paid/test separation or new-seller earnings distribution. German admission and a successful withdrawal are unverified. An awarded deadline still binds while the owner uses the machine; pausing new work does not cancel it. The terms also expressly say platform-held funds are not legal escrow.

**Apify Store** supplies a marketplace and pay-per-event billing. The current [formula](https://docs.apify.com/actors/monetize/pay-per-event) is 80% of eligible event revenue minus Apify usage, with external processing costs still the creator's. The proposed local-GPU integration is an external bridge; Apify does not natively give the owner GPU-provider jobs. Ordinary free-plan runs produce no creator revenue, so unbounded external processing for those runs could lose money. Promotional-user terms are distinct and must be applied correctly. [Services report](services.md) records billing budgets, actual charged counts, payout-rule conflicts and normal pausing.

Daily supervision can work only after quality, cost limits and deadlines are implemented. The agent can handle routine scheduling, execution, validation and accounting. It cannot manufacture demand, make an ambiguous deliverable unambiguous or guarantee buyer acceptance. Initial development is real labor, and small tasks may be cheaper on an API or a modest computer than on the purchased fleet. Profit from the product should not automatically be labelled GPU return.

## 3. What one-year repayment requires

The baseline remains €10,900 for the PGX pair and €0.2994/kWh for electricity. The ordered Mac is €10,831.05 net / €12,888.95 gross. PGX VAT basis is unverified; no refund or income-tax effect is assumed. The Mac is expected in early to mid-January 2027, so it cannot produce current income. [Input provenance](../inputs-and-provenance.md).

For a comparable illustration, offer the machines 12 hours/day and assume they are active for half that time for **power calculation only**. Existing, unmeasured power assumptions imply mean 95 W per PGX and 115 W per Mac. Add an illustrative €10/month incremental agent budget. This is not a Codex subscription price. Paid utilization is not assumed.

| Capital to recover in one operating year | Electricity/month | Required monthly payout after platform share | Including 5 min/day valued at €60/hour |
| --- | ---: | ---: | ---: |
| One PGX, allocated €5,450 | €10.38 | €474.55 | €626.63 |
| Both PGXs, €10,900 | €20.76 | €939.10 | €1,091.18 |
| Mac, net purchase basis | €12.57 | €925.15 | €1,077.24 |
| Mac, gross purchase basis | €12.57 | €1,096.65 | €1,248.73 |
| Both PGXs plus Mac net basis | €33.33 | €1,854.25 | €2,006.33 |

These are required receipts, not predicted platform earnings. The combined net-Mac row is not a verified all-net purchase total. Power outside earning windows is excluded as personal-use energy. Unquoted license fees, development, extra infrastructure, conversion/payout fees, repairs and support incidents would increase the target. An operating year starts after admission; payout delay extends calendar recovery. [Complete model and assumptions](economics.md).

Five minutes of owner attention every day average 2.53 hours/month. At the illustrative €60/hour valuation, that is €152.08/month of opportunity cost, not a cash bill. Fifteen minutes are €456.25/month. A small cash-positive worker can still be worthwhile if the owner enjoys it; it should not be confused with a large passive financial return.

### Translate service income into accepted orders

Suppose, only as a sensitivity, a customer pays €20-equivalent and each accepted order costs €3 in platform/API/storage/retry charges excluding the electricity already counted above. At NEAR's published 5% fee the contribution would be €16/order; at Apify's 20% share it would be €13/order. These proposed prices/costs are not market quotes.

For the PGX pair's €939.10 cash target, that means **59 NEAR-style accepted paid orders/month or 73 Apify-style orders/month**. Including five daily owner minutes raises the count to 69 or 84. Free trials, testnet jobs, unsuccessful bids, refunds and unaccepted outputs do not count. A pipeline handling five paying orders per month is a useful pilot, but not a one-year repayment result. [Full order sensitivity](service-order-targets.csv).

## 4. Mac mini and the remaining alternatives

A Mac mini might be enough to run an agent dispatcher or a small Apple-specific job class. That does not justify another purchase. A dispatcher need not occupy a premium GPU, while many agent tasks earn from external APIs or deterministic code. Compare the delivered result and full cost before attributing a margin to local hardware. The [earlier mini study](../flexible-use/mac-mini.md) and its price/power/class scenarios remain the purchase baseline; no new model price is assumed here.

For the already-ordered Mac, Sogni's no-NFT route and Lithi's provider controls deserve attention alongside Darkbloom/Katara and macOS CI. [Lithi's CLI/API/MCP](other-agent-networks.md#1-lithi-operator-controls-are-a-better-fit-than-an-income-estimator) are especially relevant to agent supervision, but available commands depend on account capabilities and do not establish paid demand.

Antseed's [7 December targeted recruitment](https://x.com/Antseed/status/2129924152807358966) is a concrete reason to investigate the ordered Studio before adding a mini. The [general Colony page](https://antseed.com/colony/) accepts any Apple Silicon Mac to its waitlist; that broader waitlist is not the same as the specific first-cohort recruitment. The public post was independently verified through X's own oEmbed endpoint. No outreach was sent, and January availability is unverified. A published pause control does not yet establish payout-preserving treatment of an in-flight request. [Exact-fit note](antseed-exact-fit.md).

Olas Mech has actual task-payment records and an agent-tool market, but its activity is highly concentrated and does not establish a general idle-GPU buyer pool. Adobe Stock is more interruptible because assets can sell without local uptime, but acceptance and sales are unproven for a new catalogue. Storage networks produce small amounts for spare disk and have continuing availability obligations; they do not pay for the expensive GPUs. Livepeer Agent onboarding is currently paused, Theta's documented GPU client has an x86 CPU requirement, and Render's Apple creator workflow does not establish a paid Apple-worker path. The full exclusions, including current dates and distinctions, are in [specialized work](specialized.md) and [additional networks](other-agent-networks.md).

## 5. A concrete next experiment

1. **Keep the existing fleet and preserve personal capacity.** Check one PGX's exact Sogni admission and eligible-license path before assigning it work. Treat Antseed's exact-Mac recruitment as an admission lead, and when the Mac arrives test an accessible native worker route without adding hardware. These are separate device experiments, not simultaneous revenue assumptions for the same resources.
2. **Choose one small agent service.** Define one input/output contract, a daily order limit, a budget and a 24–48-hour delivery window before offering it. NEAR suits a first bounded job; Apify suits a product expected to repeat. Buyer demand must be demonstrated by actual accepted work.
3. **Measure technical behavior for roughly two weeks.** Record work, failures, whole-machine energy, agent spend, owner minutes and reclaim latency. Test normal stop/resume without abandoning customer work. Extend observation if there are too few jobs; two weeks is not a statistical guarantee.
4. **Continue through one actual settlement/withdrawal cycle.** Reconcile pending, finalized and received amounts separately. For Sogni's monthly pool this is longer than the technical trial. Convert cryptocurrency to realized euro value net of conversion costs when assessing repayment.
5. **Expand only on a demonstrated contribution and acceptable effort.** Keep one earning lane per GPU at a time; ordinary polling handles routine state, while a reasoning agent handles bounded exceptions. Use the daily statement and pause rules in the [controller design and agent brief](controller.md).

This research performed read-only discovery, public API checks and financial calculations. It did not enroll accounts, deploy workers, purchase licenses/stakes, create wallets, publish products, accept customer jobs or send third-party messages. The controller is a reviewable specification, not an installed service.

## Files and reproducibility

| File | Purpose |
| --- | --- |
| [networks.md](networks.md), [networks.json](networks.json) | Fourteen compute-network routes, exact architecture, payout and stop evidence |
| [sogni-public-snapshot.json](sogni-public-snapshot.json) | Public activity, demand and release snapshots with response hashes |
| [sogni-license-check.md](sogni-license-check.md), [JSON](sogni-license-check.json) | New-mint availability, secondary item prices/status and limitations |
| [antseed-exact-fit.md](antseed-exact-fit.md), [JSON](antseed-exact-fit.json) | Official December recruitment matching the ordered Mac, invitation and earnings limits |
| [services.md](services.md), [services.json](services.json), [evidence](services-evidence-snapshot.json) | Apify, NEAR, Adobe and four screened service channels |
| [specialized.md](specialized.md), [specialized.json](specialized.json) | Ten rendering, video, storage and other specialized routes |
| [other-agent-networks.md](other-agent-networks.md) | Lithi, Olas, GridShare, UnitedCompute and Antseed |
| [controller.md](controller.md) | Proposed operating states, accounting, daily review and copyable agent instructions |
| [economics.md](economics.md), [inputs](economics-inputs.json), [script](economics.py) | Required payout and owner-time model; deterministic generation |
| [economics.csv](economics.csv), [service-order-targets.csv](service-order-targets.csv) | 72 payout thresholds and 12 accepted-order examples |
| [evidence-register.md](evidence-register.md) | Evidence hierarchy, verification boundaries and source index |

