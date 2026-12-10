# Apple Silicon rental and inference research

Research date: **2026-12-10, Europe/Berlin**. Scope: a privately owned Mac Studio in Berlin, available around the owner's own work. The order configuration supplied in the conversation is **M5 Ultra, 36 CPU cores, 80 GPU cores, 32 Neural Engine cores, 256 GB unified memory, 2 TB SSD**. Those order details are inputs, not evidence that any platform has qualified this exact machine.

## Decision

**Darkbloom and RentGPUPower have the clearest public paths worth evaluating first.** Darkbloom has more evidence of an actual distribution channel; RentGPUPower publishes comparatively concrete host bank-payout terms. Neither establishes a predictable income for this Mac. DePIN.as needs its seller dashboard economics confirmed before allocating a machine. Antseed is an optional USDC-based service marketplace, with a separate invitation-only Mac Colony.

**No verified €0.75 per paid Mac-hour rate was found.** Retain that figure only as an explicitly hypothetical scenario. Do not combine a Mac scenario with Lenovo income and label the total a forecast.

| Service | Home Mac participation | Payout position for a Berlin owner | Exact M5 Ultra qualification | Research verdict |
|---|---|---|---|---|
| Darkbloom | Documented inference provider; separate approved VM/CI add-on | Stripe withdrawals documented; destination eligibility/fees must be checked | M5 Ultra appears in model/runtime docs; reward-catalog caveat below | Pilot candidate, conditional |
| RentGPUPower | Native model API or CPU-only Linux sandbox | EU bank payouts documented; 10% platform fee plus payout costs | Broad Apple Silicon support; no exact-model benchmark found | Pilot candidate, conditional |
| DePIN.as | OrchardWorker on Apple Silicon | EUR bank payouts advertised; currency inconsistency and seller rates unresolved | Broad family support only | Clarify economics first |
| Antseed own provider | Local model backend via provider software | USDC on Base; no direct EUR-bank promise | Backend compatibility rather than machine qualification | Advanced optional pilot |
| Antseed Mac Colony | Invitation-only early access | Wallet claims; public unit economics absent | Any Apple Silicon can join waitlist | Watchlist |
| Umbra | Apple Silicon provider documented | Current provider agreement restricts cash-out to Hong Kong connected accounts | Broad family support only | **Not a current German cash-out option** |
| United Compute | Private-alpha Apple Silicon provider | **Withdrawals not live** | M1+, macOS 14+, 16 GB; M3+ broader workloads | Research only; no cash income model |
| Recursive | Markets home Mac/PC hosting | USDC/Arc claims; fees, eligibility and payout evidence unresolved | Host page names M2/M3 Ultra | Insufficient evidence for financial planning |
| MLX Network | Apple Silicon token-mining client | Own MLX token; locks and sale/liquidity risks | M1+ family claim | Exclude from EUR cash-income baseline |
| SomeNodes / Smarty Pants | Invite-only first cohort | Intro earning offer **US only** | Apple Silicon 16 GB+ | Exclude Berlin intro programme |

All statements in the table are expanded with sources below. A documented product is not an independently verified payment history.

## 1. Darkbloom

### Current technical path and commercial terms

The provider overview documents Apple Silicon inference and a separate CI/sandbox add-on. Inference has a **0% platform fee during public alpha**; sandbox time charges leave **90% to the host**. Sandbox jobs pause inference, so the two revenues should not simply be added as if each occupied the full machine simultaneously. New network providers require **macOS 27 and current App Attest authorization**; outbound connectivity suffices. The overview says MDM is no longer used. [Provider overview](https://docs.darkbloom.dev/provider/overview)

The installation guide describes a signed application, local configuration/model cache and a persistent user LaunchAgent. Its current path requires no sudo and installs no MDM profile. It offers network-only and local-priority modes and scheduling; selecting or stopping work is separate from changing the Mac's OS. The quickstart and installation page disagree on whether first start asks a question or defaults to both local and network use, so inspect the actual release before running it. [Install](https://docs.darkbloom.dev/provider/install) · [Quickstart](https://docs.darkbloom.dev/quickstart-provider)

Settled inference and sandbox work credit a withdrawable balance. Bought credits and invitations do not. Payouts use Stripe; its console shows the rail, bounds and fee for the selected destination. A withdrawal can queue when payout funding is low. These are **published withdrawal mechanics**, not proof that this owner or a German host has received money. Check onboarding eligibility before running a lengthy pilot. [Earnings](https://docs.darkbloom.dev/provider/earnings)

### Why the M5 Ultra needs an extra check

The project's hardware document, updated December 4, explicitly recognizes M5-family capabilities and names M5 Ultra for some models. However, it also says the disputed **Mac17,15** identifier is excluded from the base-reward catalog pending confirmation. It says this does not itself block model serving. The document distinguishes model registration, available-memory gates and actual physical qualification. Thus neither an M5 label nor 256 GB alone proves earnings eligibility or throughput. Check the delivered machine's actual identifier and the coordinator's current verdict. [Hardware requirements](https://github.com/Layr-Labs/d-inference/blob/master/docs/provider/hardware-requirements.md)

### Base subsidy and demand evidence

The public base-reward troubleshooting document gives a **historical** tier snapshot: a catalogued 256 GB Mac would fall into the $30/month tier if those constants still applied. The author explicitly says that snapshot is not proof of deployed policy; the current allocator has moved to another repository. A healthy local diagnostic and inference earnings do not prove a base-reward grant. Count subsidy rows separately from paid inference. **The current subsidy for this ordered M5 Ultra is unknown, and a prudent financial base case assigns it zero.** [Base rewards](https://github.com/Layr-Labs/d-inference/blob/master/docs/provider/base-rewards.md)

The website's estimator uses an assumed generation duty cycle; the displayed example was for a different Mac. Its fixed-pool rewards require eligibility and sufficient online time. The terms describe a public alpha, allow changes to rewards and decline a stable-income promise. The August terms still discuss MDM whereas the current install/attestation docs retire it: record this as documentation drift. [About](https://www.darkbloom.ai/about) · [Terms](https://www.darkbloom.ai/terms) · [Current attestation](https://docs.darkbloom.dev/security/attestation)

OpenRouter lists Darkbloom as a provider, its model catalog and aggregate token activity. This is stronger evidence of a distribution channel than a host earnings calculator. It still cannot tell us this Mac's allocation, paid output tokens, achieved rate or bank receipts. OpenRouter's privacy metadata should also be checked per route; a provider's direct API claims do not automatically describe intermediary routes. [OpenRouter provider](https://openrouter.ai/provider/darkbloom) · [Provider registry](https://openrouter.ai/Providers)

Direct retrieval of Darkbloom's documented public `/v1/stats`, `/v1/pricing` and seven-day earnings leaderboard failed in the research reader. Consequently no live host-utilization distribution or independently checked € income estimate is recorded. Historical September observations from third-party dashboards cannot establish December utilization.

**Pilot gate:** actual hardware identifier; macOS 27 availability on delivered device; current App Attest admission; model fit and measured output; Germany Stripe eligibility; a successful withdrawal. Track organic earnings, subsidy, paid token counts and wall-power separately.

## 2. RentGPUPower

The official Mac guide offers two distinct products: a model served natively through Ollama/LM Studio, or a **CPU-only Linux sandbox** through Docker. It does not expose the Apple GPU as a CUDA GPU inside that sandbox. The owner chooses a listing price and can stop after rentals finish; interrupting a booked rental refunds unused service and harms reliability. Native-model customers only reach supported model API calls, not a shell. [Mac guide](https://rentgpupower.com/guides/rent-out-your-mac)

Host traffic uses an outbound connection, so port forwarding is not required. Public documentation distinguishes model API rentals from full sandbox access. These are the platform's stated isolation controls; they were not penetration-tested in this research. [Technical documentation](https://rentgpupower.com/docs)

Hosts retain **90%**. Earnings normally become withdrawable after **72 hours**. EU banks are served through Stripe Connect. Published Stripe-path costs are **0.25% + $0.25 per withdrawal**, an additional **0.25%** for cross-country payouts, and **$2 in each month with a bank payout**. The stated minimum is **$20**; FX treatment and exact German destination fees need confirmation in the dashboard. Individuals can receive payouts. Keep platform fee, payout costs and conversion separate. [Withdrawal guide](https://rentgpupower.com/guides/withdraw-your-earnings)

A retrieved search snapshot of its Mac marketplace showed low-price CPU/small-model offers, including an M2 Max 96 GB CPU listing at $0.06/hour and small models at $0.03–$0.05/hour. The direct page retrieval did not preserve the same filter/state, and its API could not be fetched. Treat these as dated **asking-price observations**, not executed rentals, utilization or a comparable quote for the ordered 256 GB Mac. [Mac marketplace](https://rentgpupower.com/market?kind=mac)

**Pilot gate:** verify exact Apple Silicon model service, installation signature, EU payout onboarding and achievable listing price. Complete one paid rental and one withdrawal before assuming annual earnings.

## 3. DePIN.as

The site advertises Apple Silicon inference, model routing, euro bank payouts, user resource controls and an EU-based operator. It also says USD in one part of the same homepage. Its fleet-size and latency counters are company claims, not independently verified demand. Its advertised generic ~30 W Mac figure must not substitute for a measured M5 Ultra loaded system. [Homepage](https://depin.as/)

The operator's setup article describes OrchardWorker, a hardware probe, Apple Silicon 16 GB minimum, 24 GB preferred, 25 GB free SSD and unmetered stable internet. No exact M5 Ultra 256 GB qualification or numerical upload threshold was found there. [Setup article](https://depin.as/blog/make-money-with-your-mac-2026)

The seller agreement expressly allows zero earnings; payments depend on demand, verified work and dashboard rules that can change. No public host percentage, unit-rate table, minimum payout or schedule was established. The subprocessor disclosure identifies Stripe and Revolut for seller payments, but that is not proof of completed payouts. It also acknowledges processing outside the EU/EEA and that consumer Macs are not confidential-computing hardware. [Seller terms](https://depin.as/seller-terms) · [Subprocessors](https://depin.as/subprocessors)

**Questions before pilot:** actual EUR/USD settlement and FX; German seller eligibility; fees; unit prices; worker signature and privileges; CPU/GPU cap; minimum withdrawal; real paid jobs and invoices rather than counters.

## 4. Antseed: two different paths

The own-provider path accepts a local Ollama/llama.cpp backend. It requires Node 20+, on-chain registration, some ETH on Base for gas, and public reachability on **UDP 6881 and TCP 6882**. Staking is optional for selling. This is operating a model service with price setting and monitoring, not automatically renting out an entire Mac. [Provider setup](https://antseed.com/docs/provide/)

The FAQ documents buyer-signed usage settlement in **USDC on Base**, a current **4% protocol fee** and independent providers setting unit prices. ANTS incentives are separate from USDC sales and are not guaranteed. Fiat conversion and chain fees are additional economics; neither a stablecoin balance nor ANTS should be silently reported as EUR bank income. No per-machine utilization guarantee exists. [FAQ](https://antseed.com/docs/faq/)

The Mac **Colony** is a distinct early-access product: waitlist, small invite batches, app download supplied only with the invitation, macOS 14+, Apple Silicon, wallet claims and pause controls. Its pool allocates requests. No public per-Mac rate, commission schedule or Germany cash-out evidence was established. [Colony](https://antseed.com/colony/)

**Verdict:** technically interesting for a deliberately managed service if USDC is acceptable; Colony remains a waitlist experiment. Never infer the Mac pool's availability from the generic desktop app download.

## 5. Umbra

The provider agreement currently restricts withdrawals to a payout-enabled **Hong Kong Stripe connected account**, explicitly saying the Hong Kong platform cannot transfer to connected accounts in other countries. It is an experimental alpha and the agreement is marked draft. A $25 withdrawable minimum does not make Germany eligible. This overrides the previous broad recommendation for a Berlin owner. [Provider agreement](https://tryumbra.dev/provider-agreement/)

The first 50 provider offer advertises 90% share plus readiness rewards, but projections are not payable balances. Apple Silicon and macOS 14+ are supported by the client. [Provider offer](https://tryumbra.dev/become-a-provider/)

Umbra still requires an explicitly approved MDM attestation profile. Its download disclosure says that profile does not grant remote lock/wipe/general control, identifies the signed publisher and describes manual profile removal. Those are publisher statements, not an audit. [Download disclosure](https://tryumbra.dev/download/)

**Verdict:** do not allocate the Mac for expected German payouts unless country eligibility is changed and verified.

## 6. United Compute

The FAQ calls it **private alpha with payouts not live**. Current price examples charge buyers $0.108/hour for MLX inference or transcription, $0.180 for Blender and $0.216 for training; hosts receive 90%, giving $0.0972/$0.162/$0.1944 per active hour respectively. Jobs pause when the owner returns; availability is not paid utilization. The family requirement is M1+, macOS 14+, 16 GB; M3+ may run more workload classes. These are rates for **alpha balances**, not a bank-payable earnings forecast. [FAQ](https://unitedcompute.si/faq) · [Earn](https://unitedcompute.si/earn)

**Verdict:** research/watchlist. The advertised rates alone are much lower than the earlier hypothetical €0.75/hour, and an unavailable withdrawal cannot repay purchase cost.

## 7. Recursive

The host page advertises Mac Studio/Pro M2/M3 Ultra estimates of $420–$780/month, while the homepage says hosts receive 1¢/second ($36/hour) in USDC via Arc. Retrieved pages also mix fixed and variable prices and display zero/placeholder-looking aggregate values alongside large node counts. These may be dynamic rendering or inconsistent documentation; they are **not proof of fraud**, but they do prevent a defensible estimate. Fees, legal counterparty details, actual mainnet payout receipts, demand and exact M5 support were not established. Do not treat this as the same entity as similarly named inference companies. [Host page](https://recursive.cash/host) · [Homepage](https://recursive.cash/)

**Verdict:** insufficient evidence; exclude advertised payouts from the financial baseline.

## 8. MLX Network

MLX Node pays a separate **MLX token** for network work. The official guide says free-seat rewards are capped at 1 MLX/day per wallet, not promised; mined tokens are locked 30 days, with different limits and 3–20 day locks for dedicated seats. Apple Silicon and macOS 14+ are required. The guide itself warns token value can collapse. This network is not Apple's MLX library, though it uses that library. Do not buy a seat or equate token counts with EUR revenue for the hardware payback model. [Earning guide](https://mlx.app/learn/start-earning-mlx-on-mac)

## 9. Additional alternatives and exclusions

**SomeNodes / Smarty Pants:** the public page describes an invitation-only intro offer for the first 50 supported Macs, **US only**, at about $1/day of eligible readiness. It is not a Berlin option under those published conditions. [Homepage](https://smartypants.network/)

**Mac Mini Vault:** offers dedicated Macs and separately customer-owned Mac Studio colocation from $79.99/month. Colocation means the owner pays to place hardware in its US data centers, with repairs still the owner's responsibility. It does not mean the service pays an owner or supplies customers. Its rental prices are customer alternatives, not host earnings. [Dedicated vs colocation](https://www.macminivault.com/dedicated-mac-studio/)

**MacWeb:** explicitly offers customer-owned Mac colocation in Silicon Valley with space, power, network and optional management. Again this is an expense and deployment option, not evidence of a marketplace paying a Berlin home host. [Colocation](https://macweb.com/colocation)

**Direct clients / own inference API:** a valid business experiment, but it transfers sales, billing, model licensing, isolation and support work to the owner. Start with one defined batch workload and a paid pilot, not a promise of broad 24/7 service. Technical feasibility alone is not willingness to pay. Verify macOS/third-party licensing for the proposed rental form separately.

## 10. Measurement rules for the Mac financial model

1. Keep **availability**, **GPU busy time**, **billable rental time** and **paid inference tokens** as different columns. A loaded model may consume power with no paid requests.
2. Record settled revenue, withdrawable balance and actual bank/wallet receipts separately. Separate promotional subsidies from customer-funded work.
3. Use the actual host rate after platform fees; then subtract payout/FX/chain costs and incremental power. Use €0.2994/kWh from the supplied electricity contract; do not treat an advance instalment as an unlimited electricity allowance.
4. The earlier 30 W idle/200 W loaded assumptions are placeholders. Measure a wattmeter at the wall with the intended model loaded, generation and standby. Do not substitute SoC/GPU telemetry or an adapter maximum.
5. Revenue from token billing is input tokens × input price plus output tokens × output price (per million), less fees. Hardware utilization cannot replace these counters. Model mix, prefill, batching and routing affect the result.
6. Publish the 10/25/50/75/100% calculations only as scenarios until a multiweek pilot exists. For alpha/no-payout services, the cash-income baseline is zero.
7. For personal access, stop accepting new work and drain existing jobs; follow each platform's active-rental obligations. Do not run conflicting host agents or count the same machine-hour twice.

## Scope and evidence limits

No software installed, accounts created, KYC completed, bank accounts connected, funds deposited, providers contacted, jobs bought or payout receipts verified. Public pages and public technical docs were researched. Exact M5 Ultra admission, power, achievable throughput, paid demand and cash-out remain pilot questions. Company-provided counters and projections are labelled as such. Links are dated research references and can change after 2026-12-10.
