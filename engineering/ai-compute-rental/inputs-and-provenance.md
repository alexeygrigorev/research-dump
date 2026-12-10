# Inputs, documents and scope

Verified on **10 December 2026**, using the user's conversation, the attached seven-page electricity document, the specified MacTrade emails, and the existing PGX setup notes in this repository. Research describes opportunities; no account was opened, provider contacted, software installed, machine wiped or rental activated.

## The user's objective

The user owns two Lenovo PGX machines in Berlin, expects to use them intermittently, and wants to monetize unused capacity. The pair cost approximately **EUR 10,900**. A Mac Studio is ordered and not yet delivered. The requested financial view excludes taxes and asks what fraction of the investment could be recovered over one year, as well as a simple payback period. Income after platform charges and electricity is therefore called **operating cash margin**, not accounting profit.

The earlier request for a local diagnostic-agent prompt is retained and improved in [operations/agent-checks.md](operations/agent-checks.md). No measurements from those prompts have been supplied.

## Purchase inputs

| Item | Recorded value | Provenance / limitation |
| --- | --- | --- |
| PGX count | 2 | User |
| PGX purchase basis | Approx. EUR 10,900 pair / EUR 5,450 each | User; invoice and VAT basis not verified |
| PGX configuration | GB10, 128 GB advertised unified memory each | Manufacturer confirmation; exact SKU/SSD not supplied |
| Mac configuration | M5 Ultra, 36 CPU cores, 80 GPU cores, 32 Neural Engine cores; 256 GB unified memory; 2 TB SSD | MacTrade order dated 2 Nov 2026; exact configuration also listed by current Apple specs |
| Mac hardware line | EUR 12,879.00 including VAT | Order |
| Mac shipping | EUR 9.95 including VAT | Order |
| Mac total paid basis | EUR 12,888.95 including VAT | Order |
| Mac total before VAT | EUR 10,831.05 | Order |
| VAT shown | EUR 2,057.90 | Recorded only; no refund or tax benefit assumed |
| Delivery | Early to mid-January 2027 | Seller's 13 Nov 2026 estimate, not guaranteed |

**Capital denominators:** PGX EUR 10,900; Mac EUR 10,831.05 for the business-cost sensitivity and EUR 12,888.95 for the gross cash-cost sensitivity. Adding the user's PGX basis to Mac net gives EUR 21,731.05; adding it to Mac gross gives EUR 23,788.95. Do not label the first total a proven all-net invoice total. A tax deduction does not itself establish that the purchase amount excludes VAT, and no tax saving is modelled.

## Electricity document: what it actually says

The original attachment is `gasag.pdf`, seven scanned pages. All seven pages were visually inspected again. Relevant values:

| Field | Value | Document location |
| --- | --- | --- |
| Supplier / tariff | GASAG / GASAG STROM Fix | p. 1 |
| Variable price, gross | **29.94 ct/kWh = EUR 0.2994/kWh** | p. 1 tariff table |
| Variable price, printed net | 25.16 ct/kWh | p. 1 tariff table |
| Standing charge, gross | EUR 11.50/month | p. 1 tariff table |
| Standing charge, printed net | EUR 9.66/month | p. 1 tariff table |
| Supply starts | 5 March 2026 | p. 1 |
| Minimum contract duration | 24 months | p. 1 |
| Notice | 1 month; after initial term continuation is indefinite with monthly cancellation | pp. 1 and 6 |
| Advance payment | EUR 35.00 gross (EUR 29.41 net + EUR 5.59 VAT) | p. 2 |
| Schedule shown | 10 advances, 27 March through 27 December 2026 | p. 2 |
| Forecast consumption | 772 kWh for the forecast billing period | p. 2; not established as a full-year household consumption measurement |
| Annual reading / billing date | 11 January | p. 1 |
| Price protection | Supply/procurement components protected during initial term; specified regulated components, taxes and other excluded charges can change | p. 6 |

The standing charge already exists for the home, so incremental hosting calculations exclude it. Adding it as a new project expense would subtract another EUR 138/year from combined margins. Do not charge it once per computer. The EUR 35 advance is neither the electricity price nor a cap: extra usage still creates an additional bill. No later tariff amendment was provided; the model holds EUR 0.2994 constant as an explicit assumption.

Page 3 contains account details; page 4 contacts, network-operator information and customer-rights guidance; page 5 electricity-mix disclosure; page 7 service information. None adds a hosting fee or a different per-kWh rate. This letter references separate general conditions; it does not by itself establish the permissions under every applicable electricity, internet or home-use contract. No unsupported statement that business hosting is prohibited is made.

## Existing machine setup

[PGX setup notes](../pgx-boxes/README.md), committed 10 Dec 2026, already record Ubuntu 24.04/aarch64, Docker and NVIDIA Container Toolkit on both devices, SSH/Tailscale connectivity and approximately 200 GB of models on PGX 1. Those are repository records, not fresh measurements in this research run. PGX 2 was described as nearly empty. They matter because an OS replacement would remove the existing setup and data. A successful Tailscale connection does not prove public IPv4, port-forwarding availability, upload speed or rental readiness.

Manufacturer evidence and its limits are collected in [hardware-and-operations.md](hardware-and-operations.md): [Lenovo PSREF](https://psref.lenovo.com/syspool/Sys/PDF/ThinkStation/ThinkStation_PGX/ThinkStation_PGX_Spec.PDF), [current Apple specifications](https://www.apple.com/mac-studio/specs/) and [Apple power measurements](https://support.apple.com/en-ie/102027).

## Assumptions that are not observations

| Input | Base scenario | Why it remains uncertain |
| --- | --- | --- |
| PGX power at wall | 40 W idle; 150 W busy, each | Carried forward for comparability; no meter reading |
| Mac power at wall | 30 W idle; 200 W busy | No delivered machine or measurement; also evaluate 300/385 W busy |
| Annual calendar hours | 8,760 | Full operating year after onboarding; actual online availability is a separate factor; not calendar 2026 revenue |
| Mean month | 730 hours | 8,760/12; actual invoices use actual usage |
| Paid occupancy | 0-100% sensitivity | Not GPU percentage or online availability; provider statistics use listed hours instead |
| FX | EUR 1 = USD 1.0855 on 10 Dec 2026 | ECB reference frozen for examples, not future settlement rates |
| Mac earnings | Unknown | EUR 0.75/hour from the previous chat was an invented scenario, not a verified offer |
| Resale after a year | Unknown | Previous 70% assumption was not a market valuation |

The prior PGX example used EUR 0.48 per paid machine-hour after fees and an assumed USD-to-EUR rate of 0.87. That legacy case is reproduced separately; current examples use the dated ECB rate and exact USD 0.553 before currency conversion. Net electricity of EUR 0.2516 is recorded but not silently substituted for the actual gross cash charge.

## Source handling

This public repository stores the research-relevant configuration, prices, dates and tariff conditions requested by the user. Original billing scans and private email bodies are not copied: they contain residential, account and transaction identifiers unnecessary for the analysis. Private source provenance is retained by document title/date/page rather than public inbox or order-access links. Public claims link to the original provider/manufacturer sources. A provider publishing a statement establishes what it says, not independent proof of payout, demand or security.

Machine-readable inputs are in [data/inputs.json](data/inputs.json). The research snapshot is dated; terms and prices should be rechecked immediately before enrollment.
