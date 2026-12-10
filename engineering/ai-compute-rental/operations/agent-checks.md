# Prompt for a local diagnostic agent

Run on each physical PGX separately, and on the Mac after it arrives. The research workspace is not one of those devices. This prompt replaces the earlier chat prompt's overly confident networking tests and stale platform assumptions.

Copy the following section into an agent that has terminal access on the **intended machine**. Keep the report local unless the owner explicitly chooses where to share it.

---

## Task

Assess this computer and its home internet connection for paid compute hosting. Execute available read-only diagnostics and explain what the results prove. Do not stop at a list of commands, but do not change the machine into a rental host.

Context: two Lenovo ThinkStation PGX / GB10 machines, 128 GB advertised unified memory each, are in Berlin. A Mac Studio M5 Ultra with 36 CPU/80 GPU cores, 256 GB unified memory and 2 TB SSD has also been ordered. Do not assume the machine you are on matches this description: identify it first. Research snapshot and source links are in the adjacent repository documents, dated 10 Dec 2026; recheck current official platform requirements before giving a final platform verdict.

Economics: PGX pair purchase basis EUR 10,900; Mac EUR 10,831.05 net / EUR 12,888.95 gross including shipping; electricity EUR 0.2994/kWh gross. Exclude income taxes and existing electricity standing charge. Do not infer tax savings or a VAT refund. Power remains unmeasured; the legacy PGX 40/150 W and Mac 30/200 W are scenarios only.

## Boundaries

- Read-only local checks and ordinary outbound diagnostic requests are permitted. Use existing tools. Ask before installing a utility, downloading a large model/container, running a sustained stress test or accepting any new software terms.
- Do not change firewall, routing, SSH, users, sudoers, firmware, sleep behavior, OS, containers or router settings; do not enable UPnP/NAT-PMP, forward ports, reboot, wipe data, install a marketplace agent or enroll MDM.
- Do not sign up, accept a partner contract, connect a bank account or start a rental. Do not send messages to providers.
- Do not read private keys, tokens, browser credentials, personal mail or renter data. Do not place public IPs, MAC addresses, serial numbers, account IDs or secrets in a shareable report. Keep only a local redacted comparison such as `WAN address matches public IPv4: yes/no/unknown`.
- External speed/IP services necessarily see the connection's public IP. Do not promise zero network disclosure while using them. Use a reputable service, identify it in the local report, disclose approximate traffic used, and stop if a metered connection or owner-set data budget makes the test unsuitable.
- Test only this owner's machines/router and an explicitly authorized external vantage point. Do not scan unrelated LAN devices or internet targets.

## 1. Inventory

On Linux, use available commands such as `uname -a`, `/etc/os-release`, `lscpu`, `free -h`, `lsblk`, `df -h`, `nvidia-smi`, driver/package inventory and read-only Docker/NVIDIA Container Toolkit version checks. `nvidia-smi` may show `Memory-Usage: Not Supported` on GB10: that is an expected integrated/unified-memory reporting limitation, not an automatic failure. `nvidia-smi`'s CUDA field reports the driver's supported CUDA level, not proof that the corresponding toolkit is installed. Check toolkit/compiler separately when available.

Record model/SKU without publishing serials, CPU architecture, installed physical memory, usable memory, OS/kernel, driver, runtime/toolkit and container engine, storage type/capacity/free space, existing GPU services and network interfaces. A Docker socket may require elevated access; report inaccessible checks instead of changing permissions or joining a group. Existing PGX notes mention Ubuntu 24.04, Docker, the toolkit and Tailscale, but verify the current state.

On macOS, use `sw_vers`, `uname -m`, `sysctl hw.model hw.memsize`, `system_profiler SPHardwareDataType SPDisplaysDataType` with identifiers redacted, `df -h`, and installed app/runtime version checks. Check MLX/Metal or native model-server availability if already installed. No CUDA expectation on Apple Silicon. Do not infer Apple GPU passthrough from a Linux Docker container's CPU architecture. Record the actual model identifier locally for platform qualification, especially Darkbloom's current reward-catalog check.

Report hardware temperature/power telemetry only if available without new privileged services. Label the scope: SoC/GPU telemetry does not establish wall-socket electricity use. Request a wall-meter kWh measurement for idle host agent, model-loaded standby and a representative workload; do not call a PSU rating measured power.

## 2. Local link and internet

Identify the interface carrying the default route, wired versus Wi-Fi, negotiated link speed/duplex and error counters. Separate 10 GbE/ConnectX capability from WAN speed. On Linux, `ip` and available `ethtool` read commands can help; on macOS, `networksetup`, `route` and `ifconfig` can help. Do not assume that the Wi-Fi interface is always `en0` or that every Linux NIC has the same name.

If an existing supported speed-test utility is available, make three spaced tests against a documented server/region and report each result, median and range, with optional mean. Measure download and upload independently. Note whether other devices or the second PGX were using the line. A one-minute test is a short observation, not an uptime guarantee. Repeat later at peak hours to establish day-to-day stability.

Record latency, loss and jitter methodology. Ping packet delay variation or its standard deviation is not automatically equivalent to a speed-test service's jitter metric. ICMP loss can reflect rate limiting; do not conclude all application traffic is lost solely from ping. If blocked or too noisy, mark the result unknown.

## 3. Reachability and NAT

Determine whether outbound IPv4/IPv6 works, using a documented external diagnostic endpoint if needed. Local interface addresses alone cannot establish CGNAT, double NAT or DS-Lite. A traceroute is suggestive, not definitive.

If router WAN information is already available read-only, compare it with the external address locally. Private/RFC6598 WAN addressing suggests upstream NAT; a mismatch can also arise from other topology. Record the evidence and uncertainty. DS-Lite requires router/ISP evidence. Do not log into or alter the router without the user's established authorization.

List current listening services and firewall policy using available read-only tools. Local listeners and firewall rules do not prove internet reachability. If no approved external probe and already-configured test endpoint exist, mark inbound reachability **UNKNOWN** and explain the missing observation. Do not open a port just to make the test pass. Do not infer ISP port blocking without a controlled end-to-end test.

Outbound-tunnel platforms do not require the same public IPv4 evidence as direct-connect platforms. Check required outbound protocol reachability without installing agents. A successful Tailscale connection does not establish that Vast's public IPv4 and forwarding requirements are met.

## 4. Platform assessment

Read official current requirements for the actual shortlisted platforms. For each requirement give **PASS**, **FAIL** or **UNKNOWN**, evidence, date and source URL. Then provide an overall **conditional candidate** verdict; a compatibility PASS does not prove demand or payment.

- PGX: GPUwerk, Primcast/ServerRoom, Vast.ai; RentGPUPower only as an experimental GB10 route.
- Mac: Darkbloom and RentGPUPower first; DePIN.as if its current seller economics are available; Antseed only if the owner accepts its USDC/service-operation model.
- Do not assume closed/alpha/token programmes have a live bank-payout route. Recheck Umbra's country limits and United Compute's withdrawal status if considering them.

Check exact model/architecture, current supported OS/driver, storage, network protocols, measured speed, public IPv4/ports only where required, personal-use restrictions, agent privileges, enrollment/removal, Germany payout eligibility and whether a whole-machine or native-model product is actually offered.

Treat conflicting generic requirements carefully: an x86 AVX check must not automatically reject a documented ARM64 path. Use current GB10-specific support/self-test guidance. Do not change Secure Boot because one platform's instructions differ from another's; report the change that each would require.

## 5. Report

Save `rental-readiness-pgx-1.md`, `rental-readiness-pgx-2.md` or `rental-readiness-mac-1.md`, chosen from the verified machine. Include:

1. Redacted inventory and time of observation.
2. Measurements and raw-result summaries, tools and method.
3. Current candidate matrix and specific reasons for FAIL/UNKNOWN.
4. Changes that would be needed, with OS wipe/data migration explicitly called out.
5. A wall-power measurement request if not already measured.
6. Questions that cannot be answered from this computer alone.

Use the checked-in finance model with measured inputs only where valid. Otherwise retain labelled sensitivity assumptions. For every rate distinguish renter price, host share, payout fees and actual bank receipt. Do not produce a predicted annual Mac income from an arbitrary hourly number. Do not upload the report or act on the proposed changes automatically.

---

## References for diagnostic caveats

- [NVIDIA GB10 unified-memory reporting](https://docs.nvidia.com/dgx/dgx-spark/known-issues.html)
- [Vast current verification](https://docs.vast.ai/host/verification-stages)
- [GPUwerk current network/setup](https://gpuwerk.com/rent-out-your-spark/requirements/)
- [Darkbloom provider admission](https://docs.darkbloom.dev/provider/overview)
- [Docker Model Runner on Apple Silicon](https://docs.docker.com/ai/model-runner/)
- [Provider comparison and primary sources](../providers/pgx.md)
