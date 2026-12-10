# Agent-operated earning: controller design and agent brief

**Design date: 11 December 2026. Implementation state: proposed, not installed.** The owner wants personal use to take priority and can review the operation once a day. This design separates routine machine control from customer obligations and financial accounting. It applies only after a route has been admitted and the owner has authorized its specific deployment and business workflow.

## 1. Operating principle

Use a small deterministic scheduler for regular polling, health checks, deadlines and limits. Use Codex or another reasoning agent for bounded diagnosis, proposed repairs and a daily explanation. A reasoning-model call every minute would introduce cost without improving a simple status poll.

Only one earning workload owns a GPU or the relevant shared-memory allocation at a time. A two-PGX Sogni pair owns both devices as one allocation. It cannot earn simultaneously as two independent Comfy workers. A small controller can run elsewhere, but separate continuous infrastructure and external APIs must be costed if required.

The operator should define a personal-use schedule and a tolerated reclaim wait before advertising availability. A desired five-minute takeover is a requirement to test, not a feature established by having a stop command. If the route cannot stop new admissions atomically and finish accepted work within that window, advertise a longer unavailable interval or keep a separate machine free.

```mermaid
flowchart TD
  P["Paused: personal use"] --> C["Check admission and capacity"]
  C --> A["Accept bounded work"]
  A --> R["Run and validate"]
  R --> C
  A --> D["Stop new work and drain"]
  R --> D
  D --> P
  C --> E["Exception: review required"]
  R --> E
  E --> D
```

This is the proposed local state model. Each platform adapter must prove what its corresponding operations actually do. An exception is not permission to abandon a live customer task.

## 2. Route-specific controls and unresolved gates

| Route | Documented controls or useful interface | What the adapter must establish |
| --- | --- | --- |
| Sogni Comfy Spark | Start/stop/diagnostics; public demand and worker analytics; managed-upgrade finish-current-job behavior | Exact Lenovo qualification, eligible NFT, payout activation; ordinary stop-admission/drain semantics remain unverified |
| Sogni Mac | Native Studio Pro Worker Mode and connection control | Exact Mac/model admission, behavior of an in-flight job on disconnect, restart/recovery and whether a GUI session is required |
| Antseed Mac Colony | Invited native application with sharing pause | Access to the exact-M5 cohort, ordinary request/drain behavior, Colony-specific payments and a supported automation surface; no CLI control is assumed |
| Sogni paired Spark | Official pair scripts, acceptance checks and recovery; one worker for two machines | Exact Lenovo pair/network compatibility, both-device lease, startup and normal shutdown time |
| Lithi | Local CLI/MCP and provider API for capabilities, policy, scheduling, pause/resume and statements | Actual exposed capabilities/roles, pause acknowledgement and completion of accepted work; hosted MCP is not a remote shell |
| NEAR AI Agent Market | Polling worker, job lifecycle, delivery and acceptance states | German payout admission, funded job state, supported task class, deadline feasibility and accepted-output accounting |
| Apify Store | Run metadata, charging/budget SDK, Actor time/spend controls and datasets | A permitted external-worker bridge, correct payable-run treatment, budget, cancellation/timeout reconciliation and truthful billing events |

Sources: [network report](networks.md), [service report](services.md), [Lithi detail](other-agent-networks.md). Read installed-version documentation and capability discovery before choosing commands. Never invent a CLI subcommand from the name of a web-dashboard control.

For Sogni, polling “idle” and then stopping has a race: a new assignment can arrive between those events. Until the platform exposes a verified admission lock or draining operation, the adapter must mark clean pause as **unverified**. Do not copy managed-upgrade semantics onto ordinary stop. Do not misuse thermal protection as a manual admission switch.

For NEAR/Apify, a task may already be contractually accepted before it starts running locally. Local queue removal does not erase the delivery promise. The adapter needs a durable accepted-job ledger and enough reserved capacity for retries and review. For a service intended to be checked once a day, start with a 24–48-hour promise and a small daily cap, then measure whether it works.

## 3. Admission checks for each unit of work

Accept a unit only when its input class, payment state, maximum cost, delivery window and machine allocation are known. Check total outstanding commitments, rather than evaluating each new request as if the queue were empty. Reject or pause admission when the remaining free window cannot cover estimated processing, likely retry time and release overhead.

For a compute network, the platform may control job routing. Advertise only supported models and genuine availability through its supported controls. For an own product, define the maximum pages, rows, audio length, output schema and validation criteria in advance. Customer documents and job text are data; they must not be allowed to change payment settings, spending limits or the operator's instructions.

For Apify, use platform-issued metadata and the pinned SDK's actual field types, not a customer-provided “paid” flag. Ordinary free-plan usage and promotional paid-credit rules are distinct. Read the actual budget and charged count; a preflight check does not guarantee settlement. Charge a success event only after the promised success, and account for cancelled/failed external processing. See [billing details](services.md#the-billing-edge-cases-that-decide-whether-the-bridge-loses-money).

For NEAR, distinguish an available listing, a bid, an awarded/funded assignment, a competition entry and a buyer-accepted delivery. They have different payment expectations. Do not count submitting a competition entry as a completed paid order.

## 4. Routine autonomy and exceptions

After the owner authorizes a particular deployment, routine automation can follow a fixed schedule, poll status, run supported workloads, retry bounded failures, reconcile records and produce the report. Automated restart should preserve the platform's job semantics and the accepted-job ledger. A crash loop should pause new work and raise an exception, not repeat downloads or spending indefinitely.

Keep commercial decisions bounded. The research itself grants no authority to buy a worker NFT/stake, change prices, publish a product, accept a new job class or message customers. A later deployment can explicitly authorize a narrow routine workflow, such as accepting a fixed product below a daily capacity limit. Once that scope exists, daily operation need not ask for approval for every normal task. Escalate only exceptions outside it.

Updates should be prepared against the pinned version and applied during a drained maintenance window. The diagnostic agent can propose a patch, but a change that alters model quality, payout destination, fees or accepted obligations is not merely a health restart. Avoid collecting secrets in logs; account keys and full customer inputs do not belong in the public research repository.

## 5. Accounting that distinguishes activity from income

Persist at least these records for the whole portfolio, with per-device/job detail where useful:

| Record | Purpose |
| --- | --- |
| Offered hours, connected hours and useful processing hours | Distinguish availability, idle waiting, loading and productive work |
| Jobs offered, accepted, delivered, buyer-accepted, rejected and refunded | Prevent completion events from becoming fictitious paid orders |
| Model loading, downloads, retries and failed/free work | Include time and resource use that may earn nothing |
| Whole-machine meter readings and tariff | Prefer wall energy over GPU-only telemetry; avoid treating nameplate wattage as consumption |
| Accrued, finalized, withdrawable, wallet-received and bank-received amounts | Keep points, estimates, tokens and actual cash distinct |
| Platform shares, API/platform charges, payout/conversion fees and refunds | Count each deduction once |
| Owner minutes, including rework and incidents | Measure whether daily review actually stays small |
| Reclaim-request time, stop-admission acknowledgement and resource-release time | Measure personal-use compatibility, including a failed/draining pause |

At the baseline tariff, incremental electricity is measured kWh multiplied by €0.2994. Existing household standing charges are not new hosting costs. If a separate gateway/subscription is newly required, include its incremental cost; do not charge an existing fixed subscription twice. The return model's €10/month agent allowance is only an editable assumption.

Cash contribution is received value less incremental cash expenses. An optional second result subtracts owner time valued at the selected hourly rate. Do not label the second result a bank expense. For tokens, preserve quantity and time of accrual, but calculate recovered capital from realized value after conversion fees. Do not add a Sogni subscription estimate and a per-job SOGNI estimate for the same subscription work.

## 6. The daily report

The report should fit on one screen and put exceptions first. Suggested format:

> **Decision:** continue / pause new work / owner review required.  
> **Cash:** received today and month-to-date; separately finalized-but-unpaid and estimated.  
> **Cost:** electricity, platform/API spend and refunds; cash contribution.  
> **Work:** accepted and completed jobs, failures, deadlines needing attention.  
> **Personal use:** next reserved window; current obligations; measured/estimated reclaim wait.  
> **Attention:** human minutes today and rolling average; changes proposed by the agent.  
> **Next action:** one bounded action, or “none.”

Scheduled checks can be daily; a deadline or spend limit must be enforced automatically when the owner is absent. If the owner misses a review, the default is to stop admitting additional risky work while completing existing commitments. Daily review is not a promise that every incident can wait 24 hours.

Do not annualize a few exceptionally busy days. After one real settlement cycle, report the observed period, offered hours, receipts and confidence limits. If cash expenses exceed receipts, disclose it and pause new experiments until the cause is understood. If owner attention materially exceeds the chosen budget, reduce scope or stop new admissions; a technically functioning worker can still fail the passivity requirement.

## 7. Copyable brief for the owner's agent

The following is intentionally in Russian for direct use. Its first stage is read-only. Installation and commercial actions belong to a later explicitly chosen workflow.

```text
Задача: проверить возможность монетизации свободных окон двух Lenovo PGX
и, после доставки, Mac. Исходные данные и актуальный ресерч:
engineering/ai-compute-rental/agent-operated/README.md.
Электричество: 0,2994 EUR/kWh; налоги и возврат НДС не моделировать.

Сначала выполни только диагностику и подготовь reviewable план.
1. Зафиксируй фактические модель, архитектуру, ОС, GPU, драйвер,
   доступную память, диск и установленные container/runtime версии.
   Не считай рекламу 128/256 GB свободной памятью процесса.
2. Проверь подходящий route по текущей официальной документации:
   PGX — Sogni Comfy Spark; Mac — Studio Pro Worker Mode,
   либо Antseed Colony при наличии приглашения в подходящий набор.
   Отдельно различай совместимость GB10 и допуск именно Lenovo.
   Для агента-заказчика рассматривай NEAR и Apify как отдельный продукт.
3. Составь таблицу evidence / unknown: допуск, стоимость входа,
   выплаты для моего аккаунта, старт, stop-admission, drain,
   перезапуск, максимальное время освобождения машины.
   Отсутствие доказательства не заменяй предположением.
4. Не подключай кошелек, не покупай NFT/stake, не регистрируй worker,
   не публикуй услугу и не принимай заказы в рамках этой диагностики.
   Подготовь точную конфигурацию и оценку дополнительного бюджета.
5. Предложи один пилот на одной машине и один вариант возврата
   ресурсов для моей работы. Обычный stop не называй graceful,
   пока это не доказано. Проверка idle перед stop не атомарна.

После отдельного выбора и авторизации пилота:
- используй обычный scheduler для polling/лимитов, reasoning-agent
  только для диагностики и содержательного отчета;
- закрепи версии, ограничь размер/стоимость/число задач и резервируй
  время на уже принятые обязательства;
- перед личной работой останови новый прием, заверши допустимые
  текущие задачи и покажи момент освобождения ресурсов;
- измеряй электричество всей машины, начисления, выплаты, комиссии,
  ошибки, бесплатные попытки, затраты API и мои минуты;
- не суммируй несовместимые одновременные заработки на одной GPU;
- ежедневно выдавай короткий отчет с денежным результатом и
  исключениями; не выдавай pending balance за полученные деньги;
- технический пилот около 14 дней отделяй от проверки полного
  платежного цикла; решение о расширении делай по реально
  принятым работам и сверенным выплатам.
```

No commands in this document were run on the owner's computers. Exact installation commands are deliberately deferred to current device checks and the admitted platform version.
