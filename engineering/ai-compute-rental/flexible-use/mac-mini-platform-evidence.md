# Mac mini: admission, job sizes and operational evidence

Research date: **2026-12-10**. No installer or Mac software was executed. Public documentation, source files, installer text, release metadata and public network statistics were read. Mac prices/configurations below are supplied by the accompanying purchase research; this note establishes platform feasibility, not current Apple pricing.

## Purchase conclusion

**Do not buy a mini on the assumption that a certain core count earns $1.08 or $2.16 per hour.** Hardware fit, an offered slot, coordinator approval, an actual job's billing class, paid demand and withdrawal are separate conditions.

The 18-core/64-GB configuration has a materially stronger documented path to macOS CI than a 12-core/32-GB machine: it fits the preferred 12-core/32-GB VM after the documented reservations. The smaller mini needs explicit confirmation of a Mac-only plan and smaller accepted workloads. Neither has a verified paid occupancy or current payout rate.

## Two candidate configurations

These are calculations from the public fallback rules, consistent with the guide's stated reservation policy. They assume sufficient actual free disk. They are **not a run of the current production planner**.

| Candidate from purchase research | CPU left for jobs | RAM left, CI only / inference detected | Default fallback slots | What is physically plausible to confirm |
| --- | ---: | ---: | --- | --- |
| M6: 12 CPU cores, 32 GB, 512 GB SSD; €1,709 | 9 | 24 / 16 GiB | 1 Linux, 0 macOS | One 8x16 or 4x16 macOS task under an approved Mac-only plan; 4x24 requires inference absent. A 12x32 task does not fit. |
| M5 Pro: 18 CPU cores, 64 GB, 1 TB SSD; €3,649 | 14 | 48 / 32 GiB | 1 Linux, 1 macOS | One 12x32 macOS task fits, but cannot run alongside a 4-core Linux task within the 14-core budget. A Mac-only plan avoids that competition. |

The formula reserves `max(2, floor(CPU/4))` cores and `max(8 GiB, RAM/4)` memory for the owner. Inference, when detected, reserves another RAM/4. The public probe counts total `hw.ncpu`, not just performance cores. It also treats a surviving add-on socket as evidence of inference, so check the plan's actual memory reserve rather than assuming a stopped process releases it.

The default 18-core plan's macOS slot is sized at the **8-core/16-GiB nominal class**: Linux 4 + macOS 8 = 12 cores, which fits the 14-core budget. It does not promise a concurrent 12-core macOS job plus Linux; 12 + 4 = 16 exceeds that budget. The larger job can fit only when enough resources are actually free.

Two nominal 8-core macOS slots would need 16 available cores; neither candidate has that budget. Smaller 4-core jobs do not by themselves establish permission for two Mac slots. The platform and OS caps still apply.

## Recommended tier versus enforced planner

The [hosting guide](https://docs.darkbloom.dev/provider/sandbox-hosting) recommends at least 16 cores/64 GB for its preferred 12-core/32-GB macOS work and calls its 10–14-core tier Linux-only. It also lists an 8-core/16-GB macOS class. This distinction matters: the preferred tier describes a larger workload, not proof that every smaller macOS job is forbidden.

The [setup guide](https://docs.darkbloom.dev/provider/sandbox-setup) gives Linux slots priority. Its nominal sizes are Linux 4 cores/16 GiB and macOS 8 cores/16 GiB. Consequently a machine can physically fit a small Mac VM yet receive no Mac slot because Linux consumed the cores first.

Official [provider source](https://github.com/Layr-Labs/d-inference) was inspected at commit `80d7f5656b7a21911e7bc4123a7cfdb5e14c06e7`:

- [SandboxEligibility.swift](https://github.com/Layr-Labs/d-inference/blob/80d7f5656b7a21911e7bc4123a7cfdb5e14c06e7/provider-swift/Sources/darkbloom/Sandbox/SandboxEligibility.swift) is explicitly an **old fallback estimate** for an installer that returns no plan. The current add-on owns the real plan.
- [Its tests](https://github.com/Layr-Labs/d-inference/blob/80d7f5656b7a21911e7bc4123a7cfdb5e14c06e7/provider-swift/Tests/DarkbloomCLITests/SandboxEligibilityTests.swift) verify that 12 cores/32 GB with only `--linux-slots 0` still gets zero Mac slots in the fallback. Removing Linux after allocation does not redistribute its resources. Explicit counts replace the estimate; that is not proof of production job admission.
- [SandboxHostProbe.swift](https://github.com/Layr-Labs/d-inference/blob/80d7f5656b7a21911e7bc4123a7cfdb5e14c06e7/provider-swift/Sources/darkbloom/Sandbox/SandboxHostProbe.swift) provides the CPU/memory and inference-detection details above.

The public [installer](https://api-sandbox.darkbloom.dev/install.sh) downloads and verifies a compiled application. The [new-host release manifest](https://api-sandbox.darkbloom.dev/v1/addon/install), retrieved **2026-12-10**, named **add-on 1.3.14**, requiring **macOS 27.0**. Its complete current planner was not found in the public provider repository. This research did not execute the binary.

Before a new purchase, obtain the actual signed planner's output for the candidate with **both** `--linux-slots 0 --macos-slots 1`, compare it with the default, and ask the platform to confirm accepted job profiles and rates. The documented `--plan` mode avoids enrollment and persistent installation, but **still downloads and executes signed installer code**; reading source text alone does not produce a current plan. A resource calculation alone is not that confirmation.

## Current smaller jobs exist, but their host rates are unverified

Current public project code goes beyond the November price table. At commit `54204154f6fe3ee6ad61d8c48d6aa623d6ef7933`, [Layr-Labs/mlx-swift-lm's job-size policy](https://github.com/Layr-Labs/mlx-swift-lm/blob/54204154f6fe3ee6ad61d8c48d6aa623d6ef7933/FORKDIFF.md) lists signed **4x16, 4x24, 8x16 and 12x32** macOS sizes. An unspecified size uses the approved 12x32 default. Its [Fork Tests workflow](https://github.com/Layr-Labs/mlx-swift-lm/blob/54204154f6fe3ee6ad61d8c48d6aa623d6ef7933/.github/workflows/fork-tests.yml) requests 12x32 for builds, 4x16 for Metal/coverage and 4x24 for test shards; [lint](https://github.com/Layr-Labs/mlx-swift-lm/blob/54204154f6fe3ee6ad61d8c48d6aa623d6ef7933/.github/workflows/pull_request.yml) requests 4x16.

This establishes actual smaller workload definitions. It does not establish a mini's admission or a paid completed job on one. In particular, assigning every 4-core task the November 8-core host rate of **$1.08/hour** would be unjustified. The [current sandbox rates endpoint](https://api.darkbloom.dev/v1/sandbox/rates) returned **HTTP 401 Unauthorized** to a public request. Signed-in rate verification is required. The existing financial model is a conditional calculation for its explicitly named November classes, not the current job mix.

## Disk and unattended operation

The setup rules preserve 10% of each actual volume, bounded to 50–100 GiB. With agent sessions disabled, a first Linux slot budgets 4+30 GiB for image/scratch; a first macOS slot 46+40 GiB. Derived minimum free space for **one Mac-only slot** is about **136 GiB / 146 GB on a 512-GB disk**, or **179 GiB / 192 GB on an actual 1,000-GB volume**. Add practical room for image updates, OS/user data and cache. Nominal disk size is not a free-space measurement; a 1-TB purchase alone proves nothing about the space remaining later.

An external work disk is supported: a powered, connected Thunderbolt/USB4 NVMe SSD, APFS with ownership enabled. Each disk retains its own free-space floor. Include its actual quote in the purchase total when needed. It is optional if the internal volume has sufficient room, and it adds a cable/power dependency.

Operationally, the platform allocates work, creates VMs, handles billing and automatically updates its add-on. The owner does not have to sell a public inference API. However, the Mac must stay awake, connected and logged into its desktop; reboot needs login, and FileVault needs unlocking. Interrupted jobs can be unpaid. Pause/schedules finish accepted work; disabling the default long agent sessions limits CI job runtime to 60 minutes. There is no verified monthly maintenance-hours estimate. The main research's macOS licensing question remains an unresolved prerequisite.

## Public demand: work is visible, paid mini occupancy is not

The [official public statistics endpoint](https://api-sandbox.darkbloom.dev/v1/public/stats) was read directly without authentication. An **earlier** observation at **2026-12-10 22:28:18 UTC / 23:28:18 Berlin** reported the following. The [published aggregate snapshot](darkbloom-ci-snapshot.json), retrieved later at **23:34 Berlin**, supersedes it and reports **118 online hosts and 459 jobs over the preceding 24 hours**; do not mix the two observations.

| Metric | Last 24 hours | Last 30 days |
| --- | ---: | ---: |
| Jobs | 460 | 149,967 |
| macOS task seconds | 61,345 | 19,825,782 |
| Derived macOS task-hours | 17.04 | 5,507.16 |
| Linux task seconds | 103,413 | 35,964,965 |
| Projects | 1 | 6 |

At that instant it listed **120 online hosts, 393 total slots, 365 free slots and zero running jobs**. The listed leading project over the last day was `Layr-Labs/mlx-swift-lm`.

These are platform-reported sandbox-network task totals, not audited payments. The API does not separate free owner jobs, exact runner sizes, or paid mini occupancy; the extent to which its job totals include interactive sessions was not independently established. The guides explicitly say work paid by a Mac owner's own account settles at zero on that owner's Mac. A current host count is not a valid historical denominator. Therefore neither the job totals nor available slots justify assuming 50–75% paid occupancy.

The useful next gate is a trial on already purchased hardware: actual accepted classes, recorded completion payments and a successful withdrawal. Only then compare a verified mini plan with the Studio's opportunity cost and the mini's full purchase price.

## Reproducible evidence

Primary documentation and pinned source links appear beside the relevant claims. The published [sandbox-network aggregate snapshot](darkbloom-ci-snapshot.json) preserves the later observation used by the main report. The [inference snapshot](darkbloom-inference-snapshot.json) is separate: its model/chip cohorts are not CI returns and their medians cannot be added into a typical machine's income.
