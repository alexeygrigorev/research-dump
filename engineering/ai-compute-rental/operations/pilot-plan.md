# A measured pilot and the decision it should support

This is a proposed plan, not an instruction that has been executed. No hosting or banking account has been created. The user already owns the devices: the question is how much unused capacity can offset ownership cost while preserving useful personal access.

## 1. Choose one machine and one commercial experiment

**First PGX candidate: GPUwerk, conditional on being comfortable dedicating the system.** Its exact Lenovo support and contract are comparatively well documented. Start with one box to learn actual demand, reversals, power and payout behavior. The [existing setup notes](../../pgx-boxes/README.md) say PGX 2 was nearly empty, so it is the lower-migration-cost candidate, subject to a fresh inventory and backup. A listing requires an OS wipe; this research does not authorize or perform that wipe.

Keep the other PGX useful for the owner's work initially. If preserving the stock installation matters more, evaluate Primcast/ServerRoom first, after confirming Lenovo acceptance, payout eligibility and renter egress through the residential IP. These storefronts are affiliated, so they do not represent two unrelated demand sources. Vast is worth a pilot only if the network and dedicated-use requirements can be met without a disproportionate upgrade cost. See [PGX providers](../providers/pgx.md).

**Mac: wait for delivery, then evaluate one inference path.** Darkbloom and RentGPUPower are the most concrete documented candidates in this review. A successful hardware check, account credit and a withdrawable bank transfer are separate gates. The exact M5 Ultra reward-catalog question at Darkbloom must be resolved from the actual machine identifier; do not assume any base subsidy. See [Apple Silicon providers](../providers/apple-silicon.md).

## 2. Establish prerequisites before installing a marketplace agent

Run the [read-only diagnostic prompt](agent-checks.md). Measure wall power with the intended host workload. Establish wired network performance and whether simultaneous machine traffic shares a limited upstream. Record whether paid use can be ended by the renter or drained before the owner needs the device. Read the actual current accepted contract, not just its marketing FAQ.

For GPUwerk, a power or connection loss over 15 minutes can reverse the whole affected rental's earnings. Its existing Ubuntu/SSH/Tailscale configuration will be replaced; personal use occurs through the platform while idle. That consequence should be part of the choice of machine, backup and maintenance plan. [Current agreement](https://gpuwerk.com/legal/partner-agreement/)

For Mac, identify the installed macOS license and ask which commercial use the marketplace covers. An Apple GPU served through a native model API is a different product from giving a customer unrestricted access to macOS or a Linux CPU sandbox. Confirm the promised product before comparing rates.

## 3. Observe four milestones

| Milestone | Evidence needed | What it does not prove |
| --- | --- | --- |
| Machine admitted | Current platform checks pass and node is listed | A customer wants it |
| Customer work completed | Paid rental hours or paid tokens; settled earnings | Earnings can be withdrawn |
| Withdrawal available | KYC/payment eligibility complete; withdrawable balance | Money has reached the bank |
| Bank/wallet receipt | Actual receipt reconciled to fees, FX and reversals | Future utilization will remain the same |

A short 48-hour smoke test can reveal installation and connectivity problems. It cannot establish an annual yield. Use **at least 30 calendar days** of stable listing to estimate local demand, and allow additional time for the platform's payout schedule. A 45-60 day pilot may be needed to include a first bank payment. Keep a dated record when prices, models, routing or admission rules change; do not pool unlike periods without noting the change.

## 4. Collect aggregate owner metrics only

Use [pilot-log-template.csv](pilot-log-template.csv). Store real machine identifiers and detailed network data privately; pseudonymous `pgx-1`, `pgx-2`, `mac-1` are sufficient for public analysis. Do not copy renter prompts, files, source code, model inputs or credentials.

Measure:

- Calendar hours, powered/online hours, listed hours, paid device-hours and unpaid active hours.
- Separate own-use time and paid reservation time that holds a machine but does not keep its GPU busy.
- Wall-energy kWh, including idle waiting and the power adapter; identify any meter interval overlapping personal work.
- Eligible host revenue after marketplace charges, refunds/reversals, payout fee, FX rate and cash received.
- For tokens: paid input and output tokens and their separate rates; exclude local self-requests and promotional subsidies from customer-funded revenue.
- Incidents and operator minutes, even if owner labor is not charged in the base calculation.

Calculate `calendar_paid_fraction = paid_device_hours / calendar_device_hours` and `listed_paid_fraction = paid_device_hours / listed_device_hours`. A machine listed for 50% of the year at 40% paid occupancy of those hours has only 20% calendar paid occupancy. For a pair rented as a cluster for one hour, record two device-hours but only one pair-hour's total fee; never bill each box at the full pair price.

`Operating cash margin = eligible host revenue - reversals - payout/FX fees - incremental electricity - other incremental cash costs`. Calculate both accrued margin and received cash if payment timing differs. Annualization from a short period remains a scenario.

## 5. Decide from measured opportunity cost

Choose a personal threshold before launch: a minimum monthly margin worth the effort and a limit on hours of administration. The model's 25% annual recovery target for the PGX pair corresponds to EUR 2,725/year after electricity, before other costs. Compare observed cash margin to this target, not a quoted retail hourly price.

At review, choose among continuing one node, moving the second node to the better-performing route, offering a cluster after measured demand, or keeping capacity for personal use. Do not purchase more hardware based on marketplace estimates. A low rental margin can still offset some cost for equipment already owned; it does not prove that purchasing that equipment as an investment was justified.

Resale is a separate option. If using a sale scenario, get a current net sale quote, subtract transaction/shipping costs and compare `rental margin + net sale proceeds - purchase basis`. The earlier 70% resale figure was merely an assumption. Do not combine depreciation as a cost with a full capital-payback subtraction without explaining the accounting basis.

## 6. Alternative: one direct paid workload

If the user prefers running a service, start with a defined deliverable such as a batch of model evaluations or inference for a course/research team. Specify model, context, concurrency, latency tolerance, data retention and a limited service window. Price that deliverable and measure its full cost. Existing audience reach is a possible acquisition channel, not evidence that anyone has agreed to pay.

A shared API gateway can route work to the two CUDA/ARM hosts and the native MLX Mac; it does not merge all 512 GB into one memory pool. Building authentication, metering, scheduling, billing, support and isolation is additional work. This option should be compared with marketplace margin plus the owner's time, rather than advertised as passive income.
