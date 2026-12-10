# Hardware, software, power and operating constraints

Research date: **2026-12-10, Europe/Berlin**. This memo uses primary manufacturer/project documentation. It establishes capabilities of the product families; it is **not a diagnostic report of the owner's machines**. No equipment was accessed, reconfigured or benchmarked.

## 1. Inventory and the Mac model question

| Item | Owner-supplied / order fact | Public manufacturer cross-check | Remaining unknown |
|---|---|---|---|
| Lenovo ThinkStation PGX | Two machines; €10, 900 total purchase basis supplied in chat; 128 GB each | Lenovo PSREF: NVIDIA GB10, 20-core Arm CPU, Blackwell GPU, 128 GB LPDDR5x unified memory, 273 GB/s bandwidth, DGX OS, 10GbE RJ45 and ConnectX-7 200 Gbps connectivity [H01] | Actual MTM/SKU, SSD capacity, installed OS/firmware, network, cable ownership, warranty details |
| Mac Studio | Order email:2026 M5 Ultra, 36-core CPU, 80-core GPU, 32-core Neural Engine, 256 GB unified memory, 2 TB SSD;€10, 831.05 net/€12, 888.95 gross including shipping; expected early–mid January2027 | Apple's current main specs page offers that M5 Ultra core configuration, 256 GB and2 TB; 1.2 TB/s memory bandwidth, 10GbE and Thunderbolt5 are documented [H02] | Device not yet delivered; serial/model identifier, installed macOS, platform validation and actual workload measurements pending |

**Do not change the order to “M3 Ultra.”** The current main Apple specification page matches the M5 Ultra order. Some regional pages still show older models; that is a documentation freshness issue, not a basis to override the order. The order and delivery estimate remain evidence from the owner's correspondence, not manufacturer shipment guarantees. Prices above come from the conversation, not public catalog prices.

## 2. Memory and workload compatibility

Both families use memory shared between CPU and GPU. Their advertised capacity is system memory, not a separate dedicated VRAM allocation in addition to system RAM. MLX explicitly describes CPU and GPU access to the same memory pool [H03]. NVIDIA documents that `nvidia-smi` can report **Memory-Usage: Not Supported** on its integrated GPU; this is expected behavior and should not by itself cause a diagnostic FAIL. CUDA memory reports can also understate reclaimable memory [H04].

Practical inference: reserve room for OS, model weights, KV cache, temporary tensors and simultaneous requests. A parameter count alone does not establish that a model will fit, deliver acceptable latency, or meet a customer's context/concurrency requirement. Neither128 GB nor256 GB is a guaranteed billable model-memory allocation. The “512 GB total across three computers” is inventory arithmetic only.

| Deployment dimension | PGX | Mac Studio |
|---|---|---|
| Native application environment | Linux Arm64 with NVIDIA CUDA/Blackwell software | macOS Apple Silicon with MLX/Metal-oriented software |
| Docker GPU path | NVIDIA Container Runtime bridges containers to GPU; factory Spark stack includes the toolkit [H05] | Ordinary Linux-container `--gpus` passthrough is not the Apple GPU path; Docker documents its passthrough feature for Windows/WSL2 [H06] |
| Inference serving | Use GB10-compatible Arm64 images and framework versions; check each image/model support matrix [H07] | Native MLX or a supported native inference runner; Docker Model Runner supports Apple Silicon but runs engines outside containers in a macOS sandbox [H08] |
| Consequence | RTX/x86-oriented host agents and containers cannot be assumed compatible | A CUDA GPU marketplace cannot accept the Mac merely because it has an80-core GPU |

Do not equate Apple's GPU core count with NVIDIA CUDA cores, or compare the PGX's advertised sparse FP4 petaFLOP directly with arbitrary model throughput. Commercial performance must be measured for the actual model, precision, context, batch size and serving implementation. These are engineering conclusions from the architecture differences, not a benchmark claim.

The NVIDIA NGC documentation also distinguishes development access from production licensing for **NIM**. If choosing NIM for a commercial service, check its NVIDIA AI Enterprise licensing and the chosen model license. This is specific to that software path; it does not imply every open-source inference server requires AI Enterprise [H07].

## 3. Two PGX machines form a distributed system

Lenovo specifies compatible ConnectX-7 cabling; NVIDIA's current playbooks configure a high-speed network and start a model-serving container on each node. A head node exposes the API while model execution spans both machines [H01, H09, H10]. This makes larger aggregate-memory workloads possible; it does **not** make two devices transparently interchangeable with one256 GB machine.

A useful technical caveat: NVIDIA's current porting guide explicitly says classic **GPUDirect RDMA is unsupported** on Spark because of its memory architecture, and gives alternative buffer-handling guidance. This does not contradict ConnectX network RDMA support. Use the supported Spark software path rather than assuming a discrete-GPU cluster recipe works unchanged [H11].

The business consequence is separate: technical clustering capability does not prove a marketplace will list, pay for, or schedule a two-device host cluster. Obtain that answer from the marketplace before using a cluster retail rate in revenue calculations.

## 4. Power: keep specifications, measurements and assumptions separate

| Number | Evidence | Correct use |
|---|---|---|
| PGX240 W adapter | Lenovo PSREF [H01] | Adapter rating; not a measured continuous draw and not directly a wall-meter result |
| GB10SoC140 W TDP, 240 W supplied PSU | NVIDIA Spark hardware guide; 100 W budget for other components [H12] | Hardware design information for the Spark family; do not substitute SoC TDP for full-system electricity use |
| PGX40 W idle/150 W active | Earlier conversation's modeling assumptions | Preserve as editable scenario inputs until the actual PGX is metered |
| Mac30 W idle/200 W active | Earlier conversation's modeling assumptions | Preserve as legacy scenario, not official M5 Ultra inference measurement |
| Mac M5 Ultra 9 W idle / 385 W maximum | Apple Support table, 36 CPU / 80 GPU **512 GB / 16 TB test configuration**; wall power including losses, idle with Finder only, and compute-intensive max [H13] | Official reference range for that tested machine; not an exact forecast for owner's 256 GB / 2 TB machine or marketplace idle agent |
| Mac M5 Ultra approximately300 W peak in selected LLM tests | Apple's ML research benchmark on512 GB systems [H14] | Motivation to add300 W active sensitivity; peak is not workload-average draw |
| Mac480 W maximum continuous specification | Apple technical specifications [H02] | Electrical specification; not normal inference consumption |

Apple's idle measurement describes **Finder-only idle**, not a running inference server. Neither maximum benchmark power nor PSU rating should be presented as a normal daily average.

NVIDIA's January2026 Spark release notes describe up to18 W saving when the unused ConnectX-7 adapter can power down. They explicitly warn that GB10 OEM updates may arrive on a different schedule. Thus firmware, connected cables and software state can materially change idle consumption; do not install a Founders Edition image on a Lenovo solely to reproduce that note [H15].

### Measurement plan

Use a wall-energy meter for each machine, including its power supply. Record kWh over representative periods with:idle host agent enabled; a loaded but unrequested model; real customer-style inference; and sustained CPU/GPU work. Record the model and run settings next to power data. Keep GPU/SoC telemetry as diagnostic context:it need not include PSU losses, storage, networking and all system rails. NVIDIA's management documentation scopes its power data to GPU/board circuitry [H16].

For economics at €0.2994/kWh, every additional continuously consumed10 W is €26.23/year. At50% paid utilization, an additional100 W only during active periods costs €131.14/year. These are arithmetic sensitivities, not measurements. Idle waiting, unpaid benchmarks, failed jobs and model-download time may consume electricity without earning revenue. If cooling or extra networking is purchased, measure/add those incremental costs separately.

## 5. macOS rental license question

Apple's published Tahoe26 SLA §§2I/2J limits some service-bureau, time-sharing and rental arrangements. §3 provides a specific developer-services leasing route with minimum24-hour consecutive leases, exclusive lessee use/control, acceptance of license terms and prior notice to Apple. Its definition concerns software development/build/test services [H17].

**Applicability remains an open item:** the ordered Mac may ship a newer macOS. The GoldenGate PDF was located but its relevant sections could not be reliably extracted in this research run; the actual delivered license must be checked. Apple itself says the license accompanying the product can differ from its current web copy [H18]. Ask the prospective platform which licensing arrangement covers its precise service. Do not infer either that all hourly Mac rental is permitted or that all hosted inference APIs are prohibited. No legal conclusion is offered about the user's particular arrangement.

## 6. Home-operation checks that change the decision

No factual claim can yet be made about the user's provider, speeds, public IPv4, CGNAT, DS-Lite, router capabilities or incoming port reachability. A10GbE machine port does not establish a10 Gbps internet connection. Test the wired upload/download rate, latency/jitter/loss, router WAN/public-IP relationship and inbound reachability from an external vantage point. A local scan alone cannot conclusively prove ISP blocking or external accessibility. Check shared upstream capacity when all machines operate together.

For arbitrary customer jobs, use a dedicated clean system with personal credentials and files absent, and isolate its network from home devices with rules actually enforced at the router/firewall. Docker documents that daemon control and permissive host mounts can give host-level access; default container isolation is not an unlimited security guarantee [H19]. Inspect any host agent's privileges, remote-management/MDM powers, update channel and removal procedure before enrollment. This is a practical implementation recommendation, not a statement that a specific provider is malicious.

Availability for rental, billed utilization and actual GPU load are different measurements. Record maintenance, reboots, personal-use reservations, paid hours, unpaid workload hours, refunds and settled payouts separately. A device cannot be promised simultaneously to two whole-machine tenants. Draining existing leases before taking a machine back for personal use is a platform-contract question.

## Source list

All accessed2026-12-10. Short paraphrases only; no full copyrighted pages preserved.

| ID | Primary source | Evidence / scope |
|---|---|---|
| H01 | [Lenovo PGX PSREF PDF](https://psref.lenovo.com/syspool/Sys/PDF/ThinkStation/ThinkStation_PGX/ThinkStation_PGX_Spec.PDF) | Nov17,2026 edition,pp2–3 |
| H02 | [Apple Mac Studio specifications](https://www.apple.com/mac-studio/specs/) | M5 Ultra configuration and electrical/network specification |
| H03 | [MLX unified memory](https://ml-explore.github.io/mlx/build/html/usage/unified_memory.html) | CPU/GPU share memory |
| H04 | [NVIDIA Spark known issues](https://docs.nvidia.com/dgx/dgx-spark/known-issues.html) | UMA memory reporting |
| H05 | [Spark NVIDIA Container Runtime](https://docs.nvidia.com/dgx/dgx-spark/nvidia-container-runtime-for-docker.html) | GPU container bridge/toolkit |
| H06 | [Docker Desktop GPU passthrough](https://docs.docker.com/desktop/features/gpu/) | WindowsWSL2 feature and other GPU paths distinction |
| H07 | [NVIDIA NGC on Spark](https://docs.nvidia.com/dgx/dgx-spark/ngc.html) | Arm64 CLI,specific NIM support and production licensing |
| H08 | [Docker Model Runner](https://docs.docker.com/ai/model-runner/) | Apple Silicon and native macOS sandbox |
| H09 | [Connect Multiple Sparks](https://build.nvidia.com/spark/connect-multiple-sparks/overview) | network RDMA cluster architecture |
| H10 | [vLLM across Sparks](https://build.nvidia.com/spark/vllm-cluster/intermediate) | per-node containers,head API,matching-memory recipes |
| H11 | [Spark porting:CUDA](https://docs.nvidia.com/dgx/dgx-spark-porting-guide/latest/porting/cuda.html) | GPUDirect RDMA unsupported;fallback guidance |
| H12 | [NVIDIA Spark hardware](https://docs.nvidia.com/dgx/dgx-spark/hardware.html) | SoCTDP140W,PSU240W |
| H13 | [Apple Mac Studio power consumption](https://support.apple.com/en-ie/102027) | full search extraction of official table and methodology;direct open failed |
| H14 | [Apple ML research:MLX distributed inference](https://machinelearning.apple.com/research/mlx-distributed-inference) | Oct15,2026;M5 Ultra approximate300W peak in selected tests |
| H15 | [NVIDIA Spark release notes](https://docs.nvidia.com/dgx/dgx-spark/release-notes.html) | unused ConnectX power-management and OEM timing caveat |
| H16 | [NVIDIA SMI documentation](https://docs.nvidia.com/deploy/nvidia-smi/index.html) | GPU/board power scope |
| H17 | [Apple macOS Tahoe26 SLA](https://www.apple.com/legal/sla/docs/macOSTahoe.pdf) | English§§2I,2J,3,pp4–7;newer shipped license applicability not established |
| H18 | [Apple software license landing page](https://www.apple.com/legal/sla/) | purchase/shipped terms can differ |
| H19 | [Docker Engine security](https://docs.docker.com/engine/security/) | daemon control,host mounts,capability isolation |

Retrieval caveats:official current Apple M5 Ultra pages were verified; regional older pages should not override them. The generic GoldenGate license URL returned PDF metadata once but relevant text retrieval failed. The Mac power-support page was available through search extraction but failed direct opens. All figures remain time-stamped documentation facts until the physical devices are diagnosed.
