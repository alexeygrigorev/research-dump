# Corrections and unresolved assumptions

Audit date: **10 December 2026**. This document supersedes earlier conversational estimates wherever they implied verified prices, compatibility, income or measurements that the evidence does not establish. The calculations remain scenarios until actual paid work and withdrawals are measured.

## 1. Revenue and payback are conditional

No researched service guarantees this owner's utilization, earnings or repayment period. An advertised renter price, earnings calculator, supported hardware family or invitation to host is insufficient evidence of host income. **The earlier EUR 0.75 per Mac-hour figure was hypothetical, not a verified market rate.** Mac income must be modelled separately until a real price, paid usage and payout route exist. Darkbloom is a conditional pilot candidate; its historical USD 30/month tier is not a current M5 Ultra subsidy promise. [Apple provider research](providers/apple-silicon.md)

## 2. Platform recommendations need qualification

Umbra's current cash-out restriction excludes German connected accounts. United Compute explicitly says withdrawals are not live. MLX Network rewards are its own token, not EUR cash. Recursive's promotional earnings lack sufficient corroboration. RunPod is not accepting new Community Cloud hosts; old TensorDock host terms are no longer a verified current offer. These cannot be interchangeable cash-income alternatives. [Apple provider research](providers/apple-silicon.md), [RunPod](https://docs.runpod.io/pods/choose-a-pod), [TensorDock redirect](https://www.tensordock.com/host.html)

## 3. Network requirements differ by platform

GPUwerk's 300 Mbps download / 100 Mbps upload figures are recommendations; slower connections are explicitly allowed. Its outbound connection does not require public IPv4 or port forwarding. Primcast also uses an outbound relay and allows CGNAT. Vast's verified-host route instead requires public IPv4, forwarded ports and wired 500/500 Mbps. Existing Tailscale access proves none of those external requirements. No home uplink or reachability measurements were performed. [GPUwerk](https://gpuwerk.com/rent-out-your-spark/requirements/), [Primcast](https://primcast.com/marketplace), [Vast](https://docs.vast.ai/host/verification-stages)

## 4. Two-machine rental support changed

GPUwerk now supports partner clusters, including eligible Lenovo PGX pairs after link validation. Its published two-node retail rate is USD 1.79/hour, with USD 1.253/hour for the host at 70%. This supersedes any categorical statement that partner clustering is unavailable. Primcast pairing is restricted to two NVIDIA-branded Founders Edition Sparks; the two Lenovos cannot use that pairing offer. [GPUwerk requirements](https://gpuwerk.com/rent-out-your-spark/requirements/), [Primcast Spark](https://primcast.com/marketplace/spark)

## 5. Fees and customer prices were being conflated

Primcast's “nothing deducted” applies to the host-set rent; Primcast sets a separate customer price. It does not imply zero platform margin. Primcast and ServerRoom are affiliated distribution, not demonstrated independent demand pools. Vast likewise adds a renter surcharge to host-set income: a typical 25% markup means USD 0.50 retail corresponds to about USD 0.40 host income, not USD 0.375. Typical markup is not a universal fee guarantee. [Primcast terms](https://primcast.com/marketplace-terms), [ServerRoom terms](https://serverroom.net/marketplace-terms), [Vast pricing change](https://vast.ai/article/june-2024-product-update), [Vast earnings article](https://vast.ai/article/how-much-money-can-you-earn-renting-out-your-gpu-on-vast-ai)

## 6. Utilization is not one interchangeable number

Online hours, listed hours, GPU busy time, billable rental hours and paid tokens measure different things. Unpaid tests and loaded idle models consume electricity. GPUwerk reports 40% European partner utilization for 6 November–6 December, using **listed hours**, not a whole calendar year. Its figures are company-reported, utilization is rounded in five-percentage-point steps, and the sample size is undisclosed. They inform scenarios but do not forecast these machines. [Statistics and methodology](https://gpuwerk.com/rent-out-your-spark/stats/)

## 7. Purchase and electricity bases need precision

The pair's approximate EUR 10,900 cost comes from the user; its invoice VAT basis was not verified. A tax deduction does not establish a VAT-exclusive price. Mac net EUR 10,831.05 and gross EUR 12,888.95 are separate documented bases. Taxes are excluded from the model without silently relabelling cash costs. [Inputs and provenance](inputs-and-provenance.md)

Electricity costs EUR 0.2994/kWh gross. The EUR 35 advance is neither an allowance nor a cap; the letter schedules ten payments. The 772 kWh figure is a forecast for the billing period, not measured annual household usage. The existing EUR 11.50/month standing charge is excluded from incremental hosting; including it adds EUR 138/year once for the household. Price protection has exclusions. [Contract transcription and assumptions](inputs-and-provenance.md#electricity-document-what-it-actually-says)

## 8. Power and memory were simplified assumptions

PGX 40 W idle / 150 W busy and Mac 30 W / 200 W are unmeasured scenarios. Adapter ratings and chip power limits are not average wall consumption. Apple's published 9 W idle / 385 W maximum reference uses a different M5 Ultra configuration. Measure the actual delivered hardware and workload. The inventory's **512 GB total** is distributed across three machines; it is not one unified memory pool. Pairing PGXs requires distributed software and does not make all advertised memory available to a model. [Hardware analysis](hardware-and-operations.md), [Apple power reference](https://support.apple.com/en-ie/102027)

## 9. Personal use has contractual costs

“Stop whenever needed” is inaccurate during active rentals. GPUwerk's 8 December rules can forfeit all earnings of an affected rental after an owner interruption or outage exceeding 15 minutes. Its installation replaces the existing system. Primcast's relay does not conceal renter internet egress behind a provider IP. These affect suitability for intermittently personal machines. [GPUwerk agreement](https://gpuwerk.com/legal/partner-agreement/), [Primcast terms](https://primcast.com/marketplace-terms)

## 10. Recalculate rather than preserve old totals

Earlier combined scenarios must be regenerated from explicit machine counts, host rates, FX, paid occupancy and power assumptions. Keep calendar availability separate from occupancy; use 8,760 hours for a full operating year, not calendar 2026. Preserve the legacy EUR 0.48 PGX-hour example separately from the current USD 0.553 rate and dated FX. Payback requires a positive annual operating margin; a 70% resale assumption is unverified. No diagnostic prompt was executed, no software installed and no payout tested. Existing setup notes are prior records, not fresh checks. [Inputs and provenance](inputs-and-provenance.md)
