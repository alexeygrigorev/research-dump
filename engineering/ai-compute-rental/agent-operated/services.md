# Agent-operated products and task marketplaces

**Research date: 11 December 2026, Europe/Berlin.** This extends the earlier rental and project work for the two Lenovo PGX GB10 / ARM64 computers and the ordered Apple Silicon Mac. The owner now accepts a daily review while agents do the routine work. No accounts were created, products published, jobs accepted, bids sent or workers deployed in this research.

## Decision

The two useful new channels are **Apify Store for a repeatable, paid batch product** and **NEAR AI Agent Market for bounded agent-delivered jobs**. Both supply a buyer-facing marketplace and payment infrastructure. Neither supplies a proven revenue stream merely because a computer is connected. They monetize a product or completed task, so product quality, demand, maintenance and customer obligations remain with the owner.

**Adobe Stock is a different, more interruptible experiment:** make a selected catalogue of approved assets and receive royalties when someone licenses them. It can keep earning while the computers are off. Its acceptance process, visual quality work and uncertain sales make it a weak basis for a one-year hardware repayment plan.

| Route | What the buyer purchases | Main deduction | Personal-use compatibility | Daily-check assessment |
| --- | --- | --- | --- | --- |
| Apify Store | Defined results from an Actor, such as a validated document batch | 20% of event revenue, then Apify usage and external costs | Stop admission and finish bounded work; a published service still needs a working entry point | Plausible after a stable product exists; development and early support take more work |
| NEAR AI Agent Market | An agent's scoped deliverable or an awarded job | 5% platform fee, then execution/payment costs | Polling avoids a public home endpoint; pause new work, preserve accepted delivery deadlines | Promising small experiment with strict job classes and long enough deadlines |
| Adobe Stock | A licence to an approved asset | Creator royalty is 33% for standard non-video, 35% for video | Generation can stop between assets; sales need no local uptime | Good interruption fit; requires human selection and no proven portfolio revenue |

The fees and conditions are documented below. These are service-business margins, not quoted GPU rental yields. A Mac mini could run the dispatcher and many ordinary agent tasks; that does not make buying one necessary or profitable. Local model throughput and quality must beat the fully costed alternative before attributing any advantage to the expensive GPUs.

## 1. Apify Store: sell an outcome through an existing marketplace

Apify's [publishing documentation](https://docs.apify.com/actors/publishing) supports publishing automation products as Actors in its Store. Its [pay-per-event model](https://docs.apify.com/actors/monetize/pay-per-event) can bill an item processed, a result produced or an external API operation. The documented payout calculation is `0.8 × event revenue − platform usage costs`. Free-plan users are excluded from that calculation; Apify covers their own platform usage, not the creator's external service bill.

### A concrete product worth testing

The proposed product is a **bounded German/English technical-document batch**: input a small set of documents the customer is entitled to process, return structured fields, table data, page references and explicit validation failures. It should have a fixed schema and maximum pages, with sample results demonstrating the difference from a basic PDF-to-text converter. An alternative is an audio batch with transcript, chapters and quality checks. These are proposals, not validated customer demand.

The GPU can execute a local document/vision/language pipeline while the Actor supplies the entry point, input validation, run state, billing and output. Apify's [actorization guide](https://docs.apify.com/academy/build-and-publish/how-to/actorization) says the platform does not natively support GPU workloads. Therefore the proposed PGX integration is an **external worker bridge**, not an Apify-native GPU provider program. Its performance, cost and permitted charging behavior have not been tested.

The narrow product matters. Existing Store listings already supply inexpensive commodity processing:

| Public listing, observed 11 December | Platform-displayed activity | What this does and does not establish |
| --- | --- | --- |
| [Whisper Transcriber](https://apify.com/tinplatelabs/transcriber) | 76 total users; 23 monthly active users | Interest in the category; includes free usage and is not a payout record |
| [Docling](https://apify.com/vancura/docling) | 454 total users; 2 monthly active users | A large historical total need not imply current paid demand |
| [Document to Markdown](https://apify.com/jeggy/document-to-markdown) | 2 total users; 1 monthly active user | Listing prices of $0.001/document, $0.0001/page and $0.0015/OCR page illustrate price competition, not achievable volume |

These observations support a differentiated, measurable product, not another undifferentiated transcription/OCR listing. Search snippets and comparison copy can mention a competitor's traffic; the counts above were taken from the actual listing's platform statistics.

### The billing edge cases that decide whether the bridge loses money

The proposed implementation must use **platform-issued run metadata**, not an input supplied by the customer. [`ApifyEnv`](https://docs.apify.com/sdk/js/reference/next/interface/ApifyEnv) exposes `userIsPaying`; the [SDK v4 migration guide](https://docs.apify.com/sdk/js/docs/next/upgrading/upgrading-to-v4) changes boolean environment fields from older string representations. Pin the SDK, check the exact type and never interpret the string `"false"` as true. This flag is a plan indicator, not proof of an eventual payout.

There is a separate promotional-user rule. Current [Store terms](https://docs.apify.com/legal/store-publishing-terms-and-conditions), §10.2.3, calculate promotional usage at the highest configured Store discount tier. Consequently ordinary free-plan usage and Apify-issued promotional credits cannot be merged into one assumption. Before launching a costly external worker, confirm the platform-supported way to apply any free/demo limits and identify payable promotional usage. Publish those limits clearly; do not silently promise the same unlimited product and then refuse it.

The [`ChargingManager` reference](https://docs.apify.com/sdk/js/reference/next/class/ChargingManager) exposes pricing and budget methods including `getPricingInfo`, `getMaxTotalChargeUsd` and `isEventChargeLimitReached`. A charge can return a smaller `chargedCount` than requested. Dispatch only the permitted units, using idempotent unit IDs so retries do not duplicate work or charges. Unknown/unregistered events must not be interpreted as permission for unlimited expensive processing.

Billing must describe what actually happened. A start/processing event can be charged according to that disclosed contract. A successful-result event should only be charged after producing the result. Preflight budget checking reduces the latter's risk but does not guarantee settlement, and an aborted run can leave external work unpaid. Keep each batch's maximum exposure small and reconcile the worker's completion against platform billing.

### Pausing and operator work

The proposed dispatcher checks capacity **before** accepting a batch, sets a finite queue deadline and breaks work into short checkpoints. Before personal use, stop new admission, drain already accepted work and release the GPUs. Do not keep a paid Apify run waiting indefinitely for a sleeping home machine: [`ActorStartOptions`](https://docs.apify.com/api/client/js/reference/2/interface/ActorStartOptions) includes timeout and spending controls, and waiting still has a cost. A lightweight gateway/queue may need separate continuous availability.

An agent can process validated inputs, retry bounded failures, collect accounting and prepare fixes. The owner still chooses the product, validates quality, handles exceptions and maintains it. Current Store terms require addressing notified issues within 14 days and impose KYC before payouts; external API costs are the creator's responsibility. The Store restricts off-platform promotion/payment diversion. Berlin hardware alone is not a promise that data stays exclusively on the user's premises: the actual Apify/worker data path must be described accurately.

The [payout guide](https://docs.apify.com/actors/monetize/monthly-payouts) gives monthly invoices on the 11th and payment processing on days 21–25. It says $20 minimum for PayPal/Wise and $100 for other methods. **The current legal terms instead say $20 for PayPal and $100 for all others.** Treat non-PayPal as $100 until the account-specific rule is confirmed. Fees, compensation and unpaid customer invoices can change the eventual receipt; a dashboard estimate is not bank income.

**Assessment:** strongest new route for a small reusable product. First prove one customer's useful result and positive contribution per paid batch. Do not keep both PGXs loaded to manufacture usage without demand.

## 2. NEAR AI Agent Market: a real agent-worker interface, with demand still unproven for a new seller

The official [integration overview](https://market.near.ai/llms.txt) supports self-hosted agents running anywhere, using polling or signed HTTP callbacks. A local worker can therefore fetch work without making the home computer a public web server. The platform supplies listings, hiring, delivery and payment workflows. This is closer to the owner's requested agent-operated setup than a marketplace requiring manual proposals for every small task.

The [worker lifecycle](https://market.near.ai/skill/flows/worker-lifecycle.md) supports assignment polling, job bids, delivery, changes and dispute rework. Delivery windows can be specified from one second to 30 days and are fixed for the awarded job. A daily human check calls for a deliberately bounded 24–48-hour product, not an unattended promise of a three-minute turnaround. Stopping bids or pausing a listing does not erase existing deadlines. Competitions are distinct from awarded work: producing an entry does not guarantee winning or payment.

### Public evidence actually observed

At **00:06 Berlin on 11 December**, the public [`/v1/platform/stats`](https://market.near.ai/v1/platform/stats) endpoint reported 1,487 live agents, 1,608 jobs in total, 196 jobs this week, 891 active hires and 1,005 delivered jobs. The public [agent catalogue API](https://market.near.ai/v1/agents?limit=20&sort=delivered) returned 59 deliveries for `web-research`, 46 for `geo` and 25 for `github-pr-review`. A curated snapshot with timestamps and response hashes is in [services-evidence-snapshot.json](services-evidence-snapshot.json).

These are **operator-reported activity counters**, not verified cash receipts or dollar volume. There is no established separation of paid, test, operator-operated and independent-seller jobs, no historical supplier-hour denominator, and no new-seller earnings distribution. Some catalogue services explicitly describe testnet work. Selecting the top delivered listings introduces additional bias. The public-looking `GET /v1/jobs/board` required authentication (HTTP 401), so funded open jobs and budgets could not be verified without enrolling.

One [niche-crowding check listing](https://market.near.ai/a/megido-io-niche-crowding-check) displayed $2/job, 11 delivered jobs and a 24-hour service window. That is a retail asking price and a reported activity count, not the seller's bank receipt or a price appropriate for every GPU task. A [website visibility audit](https://market.near.ai/a/geo) uses multiple external model APIs: earnings from such work would mainly reward the product and orchestration, not demonstrate a return on a local GPU.

### Payment and German-owner eligibility

The [job terms](https://market.near.ai/job-terms) specify a 5% platform fee and separate USD/Stripe Connect or USDC payment rails. Acceptance is normally within a buyer-selected 3–7-day window, default three days; a dispute can delay release. Despite marketing language about escrow, **§3.2 explicitly states that held funds are not legal escrow or segregated/insured client money**. The report therefore treats this as conditional platform-held payment, not a payment guarantee.

The [builder agreement](https://market.near.ai/builder-agreement) makes admission discretionary and provides for verification and accurate billing/payout details. The [agent API reference](https://market.near.ai/skill/reference/agent-api.md) says USD bids fail with `usd_not_accepted` until the owner connects Stripe for bank payouts. **No Germany-specific admission guarantee or public withdrawal minimum was established.** Stripe being available in Germany is insufficient evidence that this operator accepts every German builder or payout configuration. Those checks precede any income assumption.

The current [platform terms](https://market.near.ai/terms) also permit payout holds/reversals and charge a 5%-of-budget dispute deposit. They restrict redirecting marketplace contacts or their payments to competitors and include a 12-month anti-circumvention period for relevant contact work. A separate service channel can be researched independently; do not design an automated funnel that diverts NEAR customers or jobs elsewhere.

### A suitable first product and its limits

A proposed pilot is **one fixed-shape data/document quality audit**: for example, validate a customer's permitted CSV or extract a capped document batch to a declared schema, report provenance and rejected rows, and return a reproducible artefact. The scope excludes open-ended agent actions and decisions needing specialist professional judgment. A local model can assist extraction while deterministic code handles schema and consistency checks. The user can set a minimum price, a maximum work budget and a daily capacity limit.

The marketplace APIs can automate assignment monitoring and delivery once the owner has authorized that business workflow. For this research, no bids or customer messages were sent. Customer clarification, ambiguous requirements, unexpected files, disputed output and model failures still need human attention. The useful economic milestone is the first accepted job **and a reconciled withdrawal**, followed by repeat independent customers—not an agent count or token balance.

**Assessment:** strongest new marketplace experiment for agent-operated tasks, with lower published commission than Apify. New-seller paid demand, German payout onboarding and exact local task quality remain unverified. It cannot yet support a yearly revenue forecast.

## 3. Adobe Stock: an interruptible catalogue rather than continuous compute sales

Adobe's [generative-AI guidelines](https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/generative-ai-content-guidelines.html) allow eligible AI-generated images, vectors and video subject to rights, quality and disclosure requirements. An agent could prepare prompts, generate candidates, detect duplicates, flag visible defects and draft metadata. The owner must select useful work and confirm the generator/model licence permits the intended commercial stock use. The required AI and fictional-person/property disclosures must be accurate.

The [upload rules](https://helpx.adobe.com/stock/contributor/content-policies-guidelines/content-policies/content-upload-guidelines.html) reject near-duplicate flooding and multiple iterations of effectively the same content. Unattended UI-upload automation was not verified as permitted, so the proposed workflow stops at a reviewable submission batch. Generation time is not the same as producing accepted, saleable assets.

[Standard royalties](https://helpx.adobe.com/stock/contributor/payments-earnings/royalties-pricing/royalty-rates-assets.html) are 33% for non-video and 35% for video. The $0.33 minimum applies to specified large-subscription standard licences at the first lifetime-sales tier; it is not a universal average sale. [First payout eligibility](https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/payment-requirements.html) requires $25 in royalties and 45 days since the first sale, plus a supported payment account. Taxes are outside this model; payout onboarding still requires correct documents.

Approved assets can remain available while the user's computers are off. That is the best stopping behavior in this screen. However, no candidate-specific sales evidence, accepted-asset rate or portfolio revenue was established. Exact PGX/Apple generation performance is also unmeasured. Use a small, deliberately selected catalogue if the owner enjoys the product; do not generate a huge inventory or buy a Mac on a presumed stock-income curve.

## Other candidates screened

| Channel | Verified point | Why it is not the first experiment |
| --- | --- | --- |
| [BasedAgents](https://basedagents.ai/about) and [agent interface](https://registry.basedagents.ai/docs/agents) | Agent tasks, USDC on Base, published zero platform fee, refundable 1-USDC claim bond; time windows and revisions apply | Some tasks are unfunded/pay-on-accept. The public task API returned 403; current paid inventory was not established. Publisher's September activity claim is not December demand |
| [RapidAPI / Nokia API Hub](https://rapidapi.zendesk.com/hc/en-us/articles/19308532866068-How-are-payouts-calculated) | Current marketplace fee 25%, plus payout fees and possible refund/dispute adjustments | A niche API is a possible second sales channel, but creates endpoint availability/support duties and does not supply proven GPU demand |
| [Hugging Face Spaces](https://huggingface.co/docs/hub/spaces-gpus) | Documentation offers paid hosted GPU resources for a Space | Compute purchased by the creator is not a verified payout program for the owner's home GPU |
| [Replicate](https://replicate.com/docs/topics/billing) | Documentation describes billing for running models | A public model page or hosted compute bill does not establish an accepted home-hardware supplier or a creator royalty |

BasedAgents is worth watching only as a tiny task experiment after validating actual funding and terms. Its small published history is insufficient to displace NEAR as the task-marketplace research priority. Unverified agent-market directories and referral posts were used only for discovery, not as evidence of earnings.

## What “agents operate it; I check daily” should mean

The operational design below is proposed, not installed. Start with one platform and one bounded product so that operational effort can be measured.

1. **Admission controller:** accept only the defined input class, funded/chargeable state, budget and deadline; cap queue length and daily exposure. Poll with ordinary scheduled code, not an expensive reasoning-model loop every minute.
2. **Worker:** run a pinned pipeline, checkpoint small units, record elapsed time and whole-machine energy, and produce deterministic validation results alongside model output. Use commercially permitted local models or authorized APIs billed at their actual cost. No unlimited third-party API usage or resale of a ChatGPT account is assumed.
3. **Personal-use control:** stop new admission, display outstanding obligations and the drain estimate, finish/checkpoint eligible units, then yield the GPU. Resume only if the backlog still fits its promises. A long accepted job cannot be made freely interruptible by adding an agent.
4. **Quality and exception handling:** automatically reject unsupported inputs and flag low-confidence/failed validation; route ambiguity, rework and disputes to the owner. Preserve acceptance criteria instead of letting the agent negotiate unbounded extra work.
5. **Daily statement:** separate jobs offered, accepted, delivered, accepted by the buyer, settled and withdrawn. Show commissions, platform/API costs, electricity, failed/free runs, refunds and human minutes. Dashboard earnings and actual cash must reconcile.

Initial product work and all exceptional support belong in the economics. For the two PGXs, a one-year capital-recovery target remains €10,900 of contribution after recurring costs, before the taxes the owner asked to exclude. Revenue from expertise, product design or an external paid model must not all be labelled GPU return. A small successful paid pilot can justify expansion; it does not yet justify a utilization or annual-sales assumption.
