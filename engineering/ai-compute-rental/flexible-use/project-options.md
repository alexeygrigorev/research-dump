# Project income with flexible use of the machines

**Research snapshot: 10 December 2026.** This follows the owner's preference to use the PGXs and Mac for personal work, then resume earning. It excludes building a competing public inference service. Purchase and electricity figures are in [inputs and provenance](../inputs-and-provenance.md); compare the [flexible-use financial results](results.md).

**Best fit:** sell a bounded evaluation, processing batch or training experiment, using the machines as an engineering lab. A project can promise delivery by a date while leaving the owner control of computing hours. Its income pays for engineering, judgment and a deliverable as well as computation; it is not passive hardware yield.

## What the public market actually shows

All advertised amounts below are **USD**. These are recent buyer budgets or seller asking prices, not awarded contracts or verified receipts. Some direct page retrievals failed; indexed official listings were readable. Availability, final scope and payment remain unverified.

| Public evidence | Observed terms | Interpretation |
| --- | --- | --- |
| [DGX Spark industrial video analytics](https://www.upwork.com/freelance-jobs/apply/Cross-Platform-CCTV-Video-Analytics-Software-Development_~022130686158729146496/) | Dec 9; worldwide; **$800 fixed**; RTSP and batch defect detection, reports | Exact-hardware interest. The broad production scope makes this a poor basis for assuming an easy profitable project. |
| [DGX Spark local models and agents](https://www.upwork.com/freelance-jobs/apply/Applied-Engineer-NVIDIA-DGX-Spark-Local-LLMs-Multi-Agent-Infrastructure_~022121158147804411881/) | Approximately four weeks old; worldwide; **$15–32/hour**, 1–3 months | Demand for deployment and optimization skills. The rate may be unattractive for the owner, and it does not pay for renting his machines. |
| [Long-horizon agent evaluation](https://www.upwork.com/freelance-jobs/apply/Developers-Needed-Evaluate-Model-Long-Horizon-Real-World-Agentic-Workflows_~022128745629587323634/) | Dec 4; worldwide; **$200**, two milestones; 1–2 developers | Requires an existing workflow and objective tests. Buyer provides an API endpoint; frontier-model reruns are not reimbursed. A small expertise project, not local-GPU revenue. |
| [Local document automation](https://www.upwork.com/freelance-jobs/apply/Local-LLM-for-documents-analysis-and-automation_~022125174496751410939/) | German buyer; worldwide; body says **$1,000**, while page shows hourly **$24–48** | German/English OCR, classification, RAG and feedback on the customer's initially CPU-only machine. Budget and contract display conflict; scope is much larger than a simple batch. |
| [Evaluation plus small LoRA experiment](https://www.upwork.com/freelance-jobs/apply/engineer-build-LLM-eval-and-run-small-fine-tuning-experiment-fixed-price-weeks_~022128316996991021655/) | Dec 3; **$6,000**, 2–4 weeks; agreed API/compute covered | **US freelancers only: not an eligible Berlin lead.** It illustrates willingness to budget for evaluation, training and analysis, subject to that restriction. |
| [Apple Silicon setup offer](https://www.upwork.com/services/product/development-it-a-private-ai-server-set-up-on-your-apple-silicon-mac-2118856707759006127) and [LoRA/deployment offer](https://www.upwork.com/services/product/development-it-i-will-fine-tune-your-llm-with-lora-for-classification-private-deployment-2104588203644640851) | Seller asks **$120/$220/$350** for Mac setup; another asks **$250** for LoRA and deployment | Competing offers, not buyer demand or proven sales. Basic installation alone is unlikely to command a premium. |

The useful signal is demand for reliable local-AI outcomes. The hardware advantage is access to a reproducible test environment; the owner still needs a buyer and a controlled scope.

## Three offers to test

The EUR prices below are **proposed tests**, not established market rates or forecasts. Sell one small scope before developing reusable infrastructure. The Mac comparison starts only after delivery and verification.

### 1. Local-model decision sprint

**Question:** which model, quantization and hardware configuration meets a customer's workload requirements?

Proposed price: **EUR 1,000–2,500**. Deliver a comparison of up to three agreed configurations, held-out task results, latency/throughput/memory measurements, energy readings where available, a runnable repository and a recommendation. A PGX/Mac comparison can be useful; its measurements do not establish performance on a different server.

Acceptance should require reproducible runs, complete agreed metrics and explained failure cases. It should permit a negative feasibility finding. Fix the dataset size, model count and one review round; new workloads or configurations require a new milestone. Evaluations can run in short recorded batches around personal use.

### 2. Document-processing or dataset pilot

**Question:** can a defined corpus become reliable structured data at an acceptable correction cost?

Proposed pilot: **EUR 500–1,500**. Agree document/page and layout limits, fields, output format and a representative sample. Deliver JSON/CSV or labels, source references, uncertain/rejected records and a quality report. Quote the full corpus after measuring processing and manual-review time.

Acceptance uses an agreed held-out sample, field-level metrics and an explicit handling policy for missing information. Additional layouts, fields or manual corrections change the quote. Persist results per document so completed work survives pauses. Customer permission and appropriate data handling are prerequisites; home hosting in Germany alone establishes no privacy compliance guarantee.

### 3. Small LoRA experiment with handover

**Question:** does limited fine-tuning improve an agreed task over a simpler baseline?

Proposed price: **EUR 2,000–4,000**. Deliver the data split, baseline, one bounded training experiment, held-out evaluation, error analysis, adapter and deployment notes. Set limits on data cleaning, model size, runs and support. Validate compatibility and run time before promising delivery.

Acceptance can be completion of the agreed experiment and reproducible evidence, including a finding that tuning adds no value. A guaranteed improvement requires a separately negotiated risk allowance. Additional experiments need change approval. Hand over to the customer's infrastructure so the owner's PCs carry no continuing availability obligation.

## How pause/resume would work

Prefer batch pipelines with stable input IDs, saved outputs and a progress ledger. Stop taking new work, finish the current small chunk, release memory, then resume from completed results. The owner chooses the schedule while meeting the contracted deadline.

Training needs tested checkpoints. [Hugging Face Trainer](https://huggingface.co/docs/transformers/main_classes/trainer) distinguishes full optimizer/scheduler/RNG state from model-only saves. Its [checkpointing guide](https://huggingface.co/docs/transformers/en/trainer_recipes) describes graceful saving after the current training step and adequate shutdown time. [MLX LM's adapter-resume option](https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/LORA.md) reloads fine-tuned weights; do not assume identical restoration of all optimizer and data-progress state. Freeing the GPU may take minutes, and an uncheckpointed interval may need repeating.

## Could projects recover the price within a year?

Cash recovery is possible in principle; verified demand is still missing. [Upwork's published freelancer fee](https://support.upwork.com/hc/en-us/articles/211062538-Learn-about-the-Freelancer-Service-Fee) ranges from **0–15% per contract**, shown before acceptance. The following example deliberately assumes 15%:

| Hypothetical project | Amount |
| --- | ---: |
| Customer price, excluding tax | EUR 2,500 |
| Marketplace fee | −EUR 375 |
| Other direct costs provision, including power/API/payment/sales costs | −EUR 100 |
| Cash contribution before owner pay | **EUR 2,025** |

Six such projects contribute **EUR 12,150**, covering the pair's EUR 10,900 basis before owner labor. Eleven contribute **EUR 22,275**, covering the PGX basis plus documented net Mac cost of EUR 21,731.05. Twelve would cover the EUR 23,788.95 combined basis using the gross Mac cost.

However, at an assumed **25 owner hours per project**, including acquisition and revisions, eleven projects take **275 hours**. Valuing those hours at a hypothetical **EUR 60/hour** subtracts EUR 16,500, leaving **EUR 5,775**. Doubling the hours makes the labor-adjusted result negative. This is consulting that can fund hardware; the cash receipt is not evidence that the hardware alone earned that return. Avoid adding rental revenue for the same occupied hours.

## Bounties and prizes

No current funded, unclaimed cash bounty matching GB10 or this Mac was verified. [Basalt's catalogue](https://www.basaltcompute.com/bounties) lists Tenstorrent targets and usage royalties, not a fixed-cash queue for these devices. [ARC Prize 2026](https://www.kaggle.com/competitions/arc-prize-2026-arc-agi-2/) closed submissions November 2. Competitions and unpaid model-port requests can be useful learning or portfolio work, but should contribute zero to a repayment forecast until an actual payment is earned.

## First practical test

Prepare one public-data sample report, then seek one paid, tightly scoped decision sprint through the owner's existing audience or an appropriate buyer. Agree the deliverable, turnaround, funded milestone and revision limit. Record actual computing hours, all owner time and direct costs. Compare the completed project's cash and labor-adjusted contribution with the flexible-compute pilot before expanding.
