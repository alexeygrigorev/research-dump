# PGX rental marketplaces: evidence review

Research snapshot: **10 December 2026**. Scope: two existing Lenovo ThinkStation PGX / NVIDIA GB10 / 128 GB machines at a home in Berlin. This is a document review, not an onboarding test, independent security audit, or verification that any provider actually paid the owner. Prices are USD unless explicitly stated otherwise.

## Decision

**GPUwerk is the clearest documented GB10/Lenovo route, with important availability restrictions. Primcast/ServerRoom is the main alternative to verify if retaining the installed system matters. Vast.ai is a credible ARM/GB10 marketplace but depends much more heavily on the home's public IPv4, upload speed and willingness to dedicate the machines.** RentGPUPower is an additional experimental lead. Other platforms below do not currently provide a sufficiently confirmed route for these two home PGXs.

Do not treat technical compatibility, acceptance into a marketplace, paid utilization and completed bank payout as the same milestone. None of the user's machines has passed these platform checks in this research.

| Platform | GB10 / Lenovo evidence | Home connection | Compensation basis | Research disposition |
|---|---|---|---|---|
| GPUwerk | Lenovo PGX explicitly named; partner cluster documented | Outbound HTTPS + UDP; wired; 300/100 Mbps recommended | 70% of actual eligible renter charges | First candidate if OS replacement and uninterrupted rentals fit |
| Primcast | ARM64/GB10 explicit; other-maker GB10 allowed individually; no Lenovo-specific test evidence found | Outbound TCP 2222 relay; CGNAT allowed; no minimum upload | Host chooses host rent; platform independently prices the customer | Candidate; verify Lenovo, German payout setup and usable rental periods |
| ServerRoom | DGX Spark and ARM hosts explicit; Lenovo-specific validation absent | Same relay model | Host rent, with independently set customer price | Related alternative storefront, not independent demand diversification |
| Vast.ai | Official ARM/GB10 support | Public IPv4; ports; 500/500 Mbps for verification | Host-set rate is host earnings; customer surcharge | Candidate only after network and dedicated-use checks |
| RentGPUPower | DGX Spark catalogue and supplier invitation; exact Lenovo/ARM host workflow untested | See platform host setup before installation | Advertised 90% host share; payout charges additional | Experimental; no Spark price history or online supply in retrieved snapshot |
| RunPod | No new Community Cloud suppliers | Not applicable | Not modelled | No current small-home-host entry route established |
| TensorDock | Old host page now redirects to Lightning AI | Not established | Not established | Do not use cached legacy onboarding terms |
| Salad | Individual app requires Windows/x86 | Not applicable | Not modelled | Does not fit stock ARM/Linux PGX |
| io.net | Official device list lacks GB10; Linux instructions specify AMD/Intel | Not established for PGX | IO tokens, not a EUR rental payment | No documented PGX route |
| Akash | Official docs conflict with newer ARM release | Full provider/Kubernetes operation | Separate provider business model | Technical investigation only, not a validated PGX marketplace |

## 1. GPUwerk

### Compatibility and installation

The provider names Lenovo PGX among supported 128 GB GB10 models. Hosting wipes the existing OS and storage, installs GPUwerk's system, and requires burn-in plus review. Listed machines have no owner local shell; free personal use is through a GPUwerk instance when idle. Thus this is a substantial change to the user's existing Ubuntu/Docker/Tailscale/model setup. [G1, G3]

The current requirements specify outbound HTTPS and UDP, wired Ethernet with DHCP, TPM 2.0 and Secure Boot after installation. No public IPv4 or port forwarding is required. The 300 Mbps download / 100 Mbps upload numbers are recommendations; current platform rules expressly allow a slower line. A blocked UDP tunnel remains a problem. [G2, G4]

### Rate and bookings

The partner single-node offer is $0.79/hour to the renter and a standard 70% host share: **$0.553 per paid node-hour** before electricity and currency conversion. The price and hours are not guaranteed. Renters can select a particular partner node. For any-location bookings, GPUwerk's own fleet receives priority. Promotional or trial usage and personal use do not generate host earnings. [G1, G3]

The requirements now support **partner clusters**, including the user's pair: two machines cost renters $1.79/hour together, yielding $1.253/hour for both before rounding and expenses. A ConnectX cable and provider link validation are needed. Unoccupied members can remain available as individual nodes; a cluster is not one coherent 256 GB RAM pool. The extra pair revenue versus two separately rented nodes at the same time is $0.147/hour, approximately 13.3%, before power. [G2, G4]

### Availability and contract risk

**Partner Agreement v10 and Platform Rules v6, dated 8 December 2026, supersede the earlier 24-hour-loss description.** An interrupted rental can forfeit **all revenue of that rental on the affected node**. The rule covers owner unlisting/switching off, over 15 consecutive minutes unreachable, and certain provider suspensions. Planned maintenance cannot begin while rented. Safe personal use therefore requires waiting for an idle machine; "pause anytime" is not costless during a rental. [G3, G4]

Statements are in EUR. SEPA is available; standard payment is within 30 days after the chosen payout interval, with a selectable minimum beginning at EUR 20. Identity/business/payout checks must finish before payment. Review the actual agreement in the account before enabling hosting. [G3, G4]

### Demand evidence

GPUwerk published a **company-reported** snapshot covering 6 November–6 December 2026: 45% of listed partner hours were paid, 40% for Europe; Europe's busiest quartile reached at least 65%. Median host earnings were $160 per machine/month, busiest quartile at least $250 and busiest tenth at least $330, before operating expenses. It reports 90% of new nodes received a paid rental within 48 hours.

These are not audited results or a Berlin forecast. Actual sample size is undisclosed; groups must contain at least ten machines/five hosts. Partial-month earnings are extrapolated; utilization is rounded to 5% increments and money down to $10. The denominator is **listed hours**, not all 8,760 calendar hours. Free jobs are excluded from paid utilization but may consume electricity. [G5]

### Egress and optional colocation

GPUwerk describes an outbound tunnel, home-LAN isolation, and renter internet traffic exiting its own IP addresses. These are provider architecture claims, not an independent penetration test. [G6]

The current agreement also introduces sent-in GB10 hardware from EU countries. Public rules quote EUR 29 per machine/month excluding VAT for housing; approval, shipping, insurance, wipe and return terms apply. This is a separate alternative to home hosting, not a requirement. It sacrifices immediate physical access and needs a separate cost comparison. [G3, G4]

## 2. Primcast and ServerRoom

### What is actually offered

Primcast explicitly publishes a native ARM64 agent and accepts GB10 machines on domestic connections. The GB10-specific page names DGX Spark, ASUS GX10 and HP ZGX Nano; it also states that other manufacturers' GB10 machines can list individually. **Lenovo-specific acceptance is a reasonable compatibility inference, not a tested fact.** Existing DGX OS/drivers remain; the agent provisions the rental container and may stop the desktop while testing/rented. [P1, P2]

Hosts choose the rent **paid to the host**. Primcast chooses the customer-facing price separately. "Nothing deducted from host rent" is therefore **not equivalent to zero marketplace margin** or a guarantee of matching GPUwerk's retail price while retaining all of it. A monthly host rent is divided by 720 to compute earnings per rented online hour; other offered periods use 1, 24 or 168 hours. Its own advertised $509.15/month Spark is a **12-month-term retail comparison**, not a host earnings promise. [P1, P3]

### Networking and security

The agent connects outbound to a relay on TCP 2222. Public IPv4 and router port forwarding are unnecessary; CGNAT is allowed and there is no minimum upload speed. Measurements appear in listings. On GB10, rental isolation uses a hardened container rather than GPU passthrough to a VM. The root agent installs software and firewall rules, so it is not a read-only add-on. [P2, P3]

**The relay does not hide outbound renter traffic:** marketplace terms say internet egress uses the host's public IP. Home network isolation and external IP attribution are different issues. The terms describe encrypted rental storage and network blocking, while expressly declining to guarantee perfect isolation. [P3]

### Pairing, control and money

Pausing/repricing/removing is permitted when not rented; already-paid rentals retain their terms. Pairing exists but is restricted to **exactly two NVIDIA-branded DGX Sparks**, same account and relay, monthly rental only. Other-maker GB10 machines cannot pair. Therefore **the two Lenovo PGXs must remain separate listings under these published conditions**. [P1]

Payouts are monthly within the first ten days, with no platform minimum. Identity and payment-provider verification and foreign-status tax paperwork apply. Primcast uses Stripe, and banking/conversion fees can reduce receipts. German bank eligibility must be confirmed during actual payout setup; generic support for countries where Stripe operates is insufficient proof that this particular Connect configuration pays Germany. [P3]

ServerRoom's own terms identify Data Room, Inc. and explicitly describe affiliate supply through Primcast LLC; Primcast terms reciprocate. Treat them as affiliated distribution, **not two independent customer pools**. ServerRoom offers comparable host-rent pricing, monthly bank payout and relay architecture. No independent utilization/paid-host statistics were established for either. [S1, S2]

## 3. Vast.ai

Official product updates and the current GB10 page confirm ARM-based NVIDIA/GB10 support. New hosts create a distinct supplier account, pass identity checks and install the hosting software. The verified-machine route requires public IPv4, at least five forwarded ports/GPU (100 recommended), wired 500/500 Mbps and Ubuntu Server; CGNAT/shared ISP IP is not supported. ARM64 requires CUDA 12.6+. Verification is a separate acceptance process and depends on supply/demand as well as tests. [V1, V2, V3]

An editorial inconsistency remains: the verification table lists ARM64 and also AVX. AVX is an x86-specific requirement and must not be used by a diagnostic agent to reject ARM GB10. Run the supported ARM self-test and obtain an authoritative answer to GB10-specific checks rather than improvising an x86 test. [V2]

Dedicated use is required while hosting; the provider says unrelated desktop/personal workloads fail verification. Maintenance must honor existing rental contracts. This reduces suitability for arbitrary switches between renting and personal work. [V2, V3]

**Fee correction:** since June 2024, the host-set price is the host's income and Vast adds a renter surcharge. A May 2026 official article says renter prices are typically about 25% above host income. Thus a $0.50 renter price would suggest roughly $0.40 host income, not $0.375; this typical markup is not a guaranteed fixed fee for every offer. [V4, V5]

Payout providers are Wise, PayPal and Stripe; the host must verify its ability to receive B2B payments in its country. Invoices are normally weekly on Fridays after a $20 balance, with first payment typically taking up to two weeks and provider processing extra. [V6]

The public GB10 page returned **no current offers** in the retrieved snapshot. This may reflect inventory, filters or page rendering; it is not evidence that no GB10 customer demand exists. Third-party aggregators reported lower prices, but a current official offer with matching RAM, region, duration and reliability was not verified. Do not copy $0.79 from GPUwerk into a Vast forecast. Vast says host dashboards expose occupancy statistics after machine registration, so the owner can gather more useful data during a pilot. [V5, V7]

## 4. Other candidates screened

**RentGPUPower:** a DGX Spark page invites owners to list, suggests $0.35/hour and says hosts retain 90% (exact arithmetic $0.315 before payout charges; page rounds to $0.31). It simultaneously reports no Spark price history and no online Spark. This is suggested pricing, not completed-transaction evidence. Exact Lenovo support/ARM install path remains to verify. [R1]

**RunPod:** current official "Choose a Pod" docs explicitly state no new Community Cloud hosts. Existing renter availability does not create an onboarding route for these two machines. Its private/hybrid compute feature, if used, should not be mistaken for automatic marketplace demand. [O1]

**TensorDock:** direct-open of its former host application page now redirects to "TensorDock is now Lightning AI". Search snippets still contain old 25% fee, datacenter, 1 Gbps and passthrough requirements. These are historical leads, not verified present commercial terms. [O2]

**Salad:** individual hosts require Windows 10/11 and x86 CPU. The Linux build is limited to a closed fleet beta and macOS is unsupported. Stock ARM/Linux PGX does not fit this route; installing Windows in a VM is not a supported workaround. [O3, O4]

**io.net:** the official supported-device table lacks GB10 and M5 Ultra; the Linux install guide says AMD/Intel CPUs. IO rewards documentation says suppliers are paid in IO Coin. Compatibility, actual task demand and token conversion are unresolved for PGX, so this cannot be treated as a verified EUR revenue option. [O5, O6, O7]

**Akash:** its current provider hardware guide says x86 only, but the project's Q3 engineering report says ARM64 shipped in provider v0.16.4; the release confirms architecture reporting/filtering. The discrepancy means "Akash cannot use ARM" is too categorical, while "PGX is supported" is equally unproven. Need a demonstrated GB10 provider stack, current GPU attributes, ARM container scheduler and working paid lease. Full Kubernetes/provider operation also adds administrative cost absent from simple agent marketplaces. [O8, O9, O10]

## Pilot questions and measurements

1. Verify the actual firmware/model/SSD and measure wall-socket watts for idle, paid loads and model loading; chip TDP is not wall consumption.
2. Measure both machines on the home network, including simultaneous upload contention. Test reachability before assuming Vast eligibility; neither local IP inspection nor Tailscale alone proves public IPv4 inbound support.
3. Before GPUwerk wipe, export/restore the existing system and models and confirm whether a predictable personal-use reservation or drain mode exists.
4. Ask each shortlisted provider about current acceptance, German payout completion, typical rental duration, unpaid tasks, host-side interruptions and customer egress. Prepare questions without sending them until requested.
5. Record calendar hours, listed hours, paid hours, unpaid active hours, electricity kWh, reversals, payout fees and actual EUR credited. A quoted retail price cannot substitute for these.
6. If testing different providers, use one PGX each, not two agents concurrently on one GPU. Do not read renter files or inspect workloads while collecting aggregate host metrics.

## Sources

All read on 2026-12-10. Primary official pages unless noted. Detailed claims above are deliberately paraphrased; source pages contain binding/current detail.

| ID | Source | Evidence role |
|---|---|---|
| G1 | https://gpuwerk.com/rent-out-your-spark/ | Current offer, $0.79 partner rate, 70%, direct node choice |
| G2 | https://gpuwerk.com/rent-out-your-spark/requirements/ | Lenovo eligibility, setup, network, partner clusters |
| G3 | https://gpuwerk.com/legal/partner-agreement/ | v10, 8 Dec 2026; binding earnings, wipe, forfeiture, payout and sent-in schedules |
| G4 | https://gpuwerk.com/legal/platform-rules/ | v6, 8 Dec 2026; network/outages/fees/payout thresholds |
| G5 | https://gpuwerk.com/rent-out-your-spark/stats/ | Self-reported Nov6–Dec6 partner utilization and method |
| G6 | https://gpuwerk.com/rent-out-your-spark/safety/ | Provider's isolation and egress description |
| P1 | https://primcast.com/marketplace/spark | ARM GB10, pairing restriction, retail comparison |
| P2 | https://primcast.com/marketplace | Host networking, agent setup and OS conditions |
| P3 | https://primcast.com/marketplace-terms | v2026-10-07; contract, payout, egress, affiliate supply |
| S1 | https://serverroom.net/marketplace-terms | Reciprocal affiliation; host-rent and payout terms |
| S2 | https://serverroom.net/marketplace | Current supplier offer |
| V1 | https://vast.ai/article/august-2026-product-update | Official ARM/GB10 support |
| V2 | https://docs.vast.ai/host/verification-stages | Network, CPU/CUDA, storage, dedicated-use verification requirements |
| V3 | https://docs.vast.ai/host/hosting-overview | Supplier setup, offers, rental obligations |
| V4 | https://vast.ai/article/june-2024-product-update | Host-set pricing change; surcharge replaces deduction |
| V5 | https://vast.ai/article/how-much-money-can-you-earn-renting-out-your-gpu-on-vast-ai | Typical retail/host relation and dashboard occupancy access |
| V6 | https://docs.vast.ai/host/payment | Payment providers, minimum and schedule |
| V7 | https://vast.ai/pricing/gpu/GB10 | GB10 description, current-offer availability not established |
| R1 | https://rentgpupower.com/gpu/dgx-spark | Suggested price, host invitation and absent Spark history |
| O1 | https://docs.runpod.io/pods/choose-a-pod | New Community Cloud hosts closed |
| O2 | https://www.tensordock.com/host.html → https://www.tensordock.com/lightning | Legacy host offer replaced by Lightning AI redirect |
| O3 | https://support.salad.com/faq/compatibility/is-my-machine-compatible-with-salad/ | x86/Windows requirements |
| O4 | https://support.salad.com/faq/compatibility/do-you-support-macos-and-linux/ | Linux closed beta and no macOS |
| O5 | https://io.net/docs/guides/workers/supported-devices | No GB10 or M5 Ultra listed |
| O6 | https://io.net/docs/guides/workers/install-on-ubuntu | Linux AMD/Intel requirement |
| O7 | https://io.net/docs/guides/workers/rewards-wallets | IO Coin rewards |
| O8 | https://akash.network/docs/providers/getting-started/hardware-requirements/ | Official x86-only statement |
| O9 | https://github.com/orgs/akash-network/discussions/1541 | Project engineering report of ARM64 deployment |
| O10 | https://github.com/akash-network/provider/releases/tag/v0.16.4 | Release adds architecture reporting/bid filter |

## Retrieval caveats

Direct opens often differed from indexed snippets. Critical examples were GPUwerk's new outage rule and clustering/network policy, and TensorDock's redirect. Treat current contract text as the source for terms; retain uncertainty where marketing, technical docs or public listings conflict. No account was created, provider contacted, software installed, OS changed, purchase made or rental initiated in this research.
