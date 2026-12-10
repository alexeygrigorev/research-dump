# Sources and verification limits

Retrieved/rechecked 10 December 2026. Baseline prices and tariff come from the already verified [private-input transcription](../inputs-and-provenance.md). The new review uses provider documentation, source repositories, official licences, primary marketplace postings and public endpoints. A published statement establishes the provider's stated terms, not independently audited demand, security or payment performance.

## Interruption and Mac CI

| Source | Evidence used |
| --- | --- |
| [Darkbloom CLI](https://docs.darkbloom.dev/provider/cli-reference) | Normal drain, force behavior, owner-priority local API, schedules and waitlist |
| [Darkbloom scheduling](https://docs.darkbloom.dev/provider/scheduling) | Stop admission; accepted jobs finish; no instant release at window end |
| [Darkbloom CI hosting](https://docs.darkbloom.dev/provider/sandbox-hosting) | November host rates; 60-minute CI versus 24-hour agent jobs; VM/inference exclusion; hardware, power, session and network requirements |
| [Darkbloom setup](https://docs.darkbloom.dev/provider/sandbox-setup) | Slot planner, zero Linux / maximum two macOS slots, disabling agent sessions, approval and pause |
| [Darkbloom earnings](https://docs.darkbloom.dev/provider/earnings) | Paid seconds; failed jobs unpaid; withdrawable balance and Stripe; funding queue possibility |
| [Darkbloom billing](https://docs.darkbloom.dev/billing/pricing) | Signed-in current rate source, distinction from documentation prices |
| [Public sandbox statistics](https://api-sandbox.darkbloom.dev/v1/public/stats) | Direct unauthenticated GET succeeded; [preserved aggregate](darkbloom-ci-snapshot.json) at 23:34 Berlin, 10 December; executed network task totals, not paid per-host occupancy |
| [Public inference statistics](https://api.darkbloom.dev/v1/stats) | [Selected chip/model cohorts](darkbloom-inference-snapshot.json), with retrieval timestamp and response hash; model medians cannot be added into one machine's income |
| [Darkbloom terms](https://www.darkbloom.ai/terms) | Third-party licence obligations are not solved by signing up |
| [Apple macOS licence](https://www.apple.com/legal/sla/docs/macOSGoldenGate.pdf) | Sections 2B(iii), 3: virtual hosting restrictions and developer leasing conditions; written exceptions possible |
| [GPUwerk agreement](https://gpuwerk.com/legal/partner-agreement/) | Version10, December8: locked OS, owner use while idle, whole-rental reversal |
| [GPUwerk FAQ](https://gpuwerk.com/rent-out-your-spark/faq/) | Current owner-use behavior takes precedence over old categorical blog statements |
| [Vast hosting](https://docs.vast.ai/host/hosting-overview) | Contract end date fixed at booking; unlisting does not change it |
| [Vast verification](https://docs.vast.ai/host/verification-stages) | Networking and ARM requirements remain separate gates |
| [Primcast terms](https://primcast.com/marketplace-terms) | Existing rental exclusivity; pause while unrented; unavailability adjustments |
| [RentGPUPower Mac guide](https://rentgpupower.com/guides/rent-out-your-mac) | Native model service is a time rental; pause/reliability distinction |
| [RentGPUPower owner control](https://rentgpupower.com/guides/is-it-safe-to-rent-out-my-gpu) | Pause versus going offline; delivered earnings retained, reliability affected |
| [RentGPUPower model hosting](https://rentgpupower.com/guides/offer-your-own-ai-model) | Model capacity still rented exclusively by time |
| [RentGPUPower withdrawals](https://rentgpupower.com/guides/withdraw-your-earnings) | 90% share, hold, EU payout route and separate payout fees |
| [United Compute FAQ](https://unitedcompute.si/faq) | Automatic owner-activity pause; payouts not yet live |
| [Antseed Colony](https://antseed.com/colony/) | Managed pool invitation; pause claim; exact earnings/drain unverified |

## Distributed work and mining

| Source | Evidence used |
| --- | --- |
| [Katara hardware](https://docs.katara.com/providers/hardware/) | Explicit M5 Ultra256GB table; runtime/profile qualification |
| [Katara Linux](https://docs.katara.com/providers/linux-windows/) | ARM64 binary exists but no published serving profile |
| [Katara node](https://docs.katara.com/providers/node/) | Graceful Ctrl-C, accepted work drains, live/test distinction |
| [Katara provider overview](https://docs.katara.com/providers/overview/) | USDC, no stake/minimum commitment, pricing is not demand |
| [Katara availability](https://api.katara.com/v1/discovery/availability) | Two public snapshots returned33 models with0 active offers; latest observed response checkedAt1796940778 = Dec10 23:12:58 Berlin |
| [TAH FAQ](https://docs.macrocosmos.ai/product-and-services/tah/faqs) | Immediate stop; no formal penalty; rewards only when active, threshold, fees, frozen entitlements and zero contribution |
| [TAH hardware](https://docs.macrocosmos.ai/product-and-services/tah/hardware-requirements) | Mac route; Linux planned; actual delivered device to verify |
| [TAH user guide](https://docs.macrocosmos.ai/product-and-services/tah/tah-user-guide) | Earned, pending and paid are different records |
| [Lium tiers](https://docs.lium.io/providers/portal/node-tier) | Spot interruption differs from Secure and FLEX obligations |
| [Lium architecture](https://docs.lium.io/providers/architecture) | Generic NVIDIA matching and some ARM hardware do not certify GB10 |
| [Lium node requirements](https://docs.lium.io/providers/nodes/quickstart) | Sysbox, public IP, exclusive GPU use and additional idle-reward checks |
| [Bittensor miners](https://www.bittensor.com/docs/guides/mining) | Competitive registration, scoring and limited slots; exact subnet rules matter |
| [Chutes miner](https://github.com/chutesai/chutes-miner) | Intel TDX requirement for the current worker route |
| [Gensyn testnet](https://docs.gensyn.ai/testnet) | Paused RL Swarm and sunset older programmes; no forecast airdrop income |
| [KRig GPU list](https://github.com/kryptex/krig-miner/blob/master/GPUs.md) | Explicit GB10 Blackwell ARM / sm_121 support |
| [KRig repository](https://github.com/kryptex/krig-miner) | Vendor binaries and licence; not verified open implementation source |
| [Kryptex DGX Spark](https://pool.kryptex.com/device/gpu/nvidia/nvidia-spark) | Observed gross snapshotUSD572.09/year,120TH/s,140W; inconsistent1100W metadata, electricity assumption differs |
| [Kryptex PRL pool](https://pool.kryptex.com/en/prl) | PPS+3%,1PRL minimum; potential inclusion in hardware quote uncertain |
| [Gonka host guide](https://gonka.ai/docs/participant/quickstart/) | Large datacenter reference layouts and availability obligations do not establish this fleet's fit |
| [Gridcoin magnitude](https://gridcoin.us/wiki/magnitude) | Project-specific scientific reward, no verified return on these machines |

## Project evidence

Actual posting URLs, budgets and qualification notes are preserved in [project-options.md](project-options.md). Primary platform fee source: [Upwork freelancer fees](https://support.upwork.com/hc/en-us/articles/211062538-Learn-about-the-Freelancer-Service-Fee), currently0–15% per contract. Technical checkpoint evidence: [Hugging Face Trainer](https://huggingface.co/docs/transformers/main_classes/trainer), [Trainer recipes](https://huggingface.co/docs/transformers/en/trainer_recipes), [MLX LoRA guide](https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/LORA.md).

## Mac mini purchase and alternatives

| Source | Evidence used |
| --- | --- |
| [Apple Germany specifications](https://www.apple.com/de/mac-mini/specs/) | Current M6 12-core and M5 Pro 15/18-core configurations, memory/SSD options; CPU counts are distinct from GPU cores |
| [Apple Germany live configurator](https://www.apple.com/de/shop/buy-mac/mac-mini) | Browser-observed selected totals on 10 December: M6 12CPU/32GB/512GB EUR1,709 gross; M5 Pro18CPU/64GB/1TB EUR3,649 gross. Exact selection and increments in [mini review](mac-mini.md); URL is not configuration-specific |
| [Apple wall-power publication](https://support.apple.com/de-de/103253) | M6 16GB/256GB 4W idle/70W max; M5 Pro64GB/8TB 6W/145W. Test configurations differ from purchase scenarios; no CI average established |
| [Pinned fallback planner](https://github.com/Layr-Labs/d-inference/blob/80d7f5656b7a21911e7bc4123a7cfdb5e14c06e7/provider-swift/Sources/darkbloom/Sandbox/SandboxEligibility.swift) | Resource reservations and Linux-first estimate; current compiled add-on owns the real plan |
| [Pinned planner tests](https://github.com/Layr-Labs/d-inference/blob/80d7f5656b7a21911e7bc4123a7cfdb5e14c06e7/provider-swift/Tests/DarkbloomCLITests/SandboxEligibilityTests.swift) | 12core/32GB with Linux slots set to zero does not automatically gain a Mac slot |
| [Pinned current workload shapes](https://github.com/Layr-Labs/mlx-swift-lm/blob/54204154f6fe3ee6ad61d8c48d6aa623d6ef7933/FORKDIFF.md) | 4x16,4x24,8x16,12x32 jobs; newer smaller shapes lack a verified current host rate |
| [Add-on release manifest](https://api-sandbox.darkbloom.dev/v1/addon/install) | Retrieved 10 December: version1.3.14, macOS27 minimum; reading metadata did not execute software |
| [Lithi work](https://lithi.ai/connect/docs/work), [earnings](https://lithi.ai/connect/docs/earnings) | Bounded AI tasks, not customer builds on the Mac; 50% eligible settled revenue pool; no fixed hourly return verified |

The focused CI alternatives review links each primary service source in [mac-mini.md](mac-mini.md#6-other-ci-services-are-not-interchangeable-payout-routes). Cirrus, Namespace, MacStadium, Bitrise, Depot and GitHub customer/self-hosting documentation did not establish another ordinary home-owner payout program. This is a scoped search result, not a proof that no bespoke arrangement exists.

## What this research could not verify

- No fresh measurement on the user's computers, successful worker enrollment or receipt of a payout.
- The web reader failed on some Darkbloom endpoints, but ordinary unauthenticated HTTP reads subsequently succeeded for public sandbox and inference statistics. Their dated aggregates are preserved. Current sandbox rates require authentication (public request returned401); the owner's paid utilization and actual bank receipt remain unverified. CI rate calculations remain dated documentation scenarios, with current smaller workload classes separately identified.
- Some Upwork direct pages were inaccessible. The research used indexed primary posting contents; open/filled status needs checking before pursuing a lead. Advertised budgets and seller asking prices are not completed sales.
- Katara's public endpoint describes active supply in one returned context. Zero offers cannot establish the absence of all customers or historical transactions. It is not a utilization sample.
- PRL revenue moved during this research. The final model freezes the later observed quote; market price, difficulty, accepted shares, conversion costs and German payout availability remain uncertain.
- Apple's published default licence was retrieved. No special agreement authorizing this specific short-job partner arrangement was established. The installed licence after delivery may need another check.
- No one-year repayment forecast is presented for generic token networks, bounties, competitions or unsigned customer projects. Their uncertainty is not filled with zero-cost token appreciation or unsupported occupancy assumptions.
