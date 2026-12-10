# Required income with a daily owner check

Generated from [inputs](economics-inputs.json); research date 2026-12-11. This is a threshold calculation, not a prediction of Sogni, Lithi, NEAR or Apify revenue.

## Assumptions

Baseline electricity EUR 0.2994/kWh, PGX 40/150 W and Mac 30/200 W idle/active, all unmeasured. Use 50% activity for power only: 95 W per PGX and 115 W per Mac. No paid utilization is inferred. The free window includes waiting and drain; personal-use energy outside it is excluded. Standing charges already paid by the household are excluded.

The cash threshold adds capital recovery, electricity and an illustrative EUR10.00/month incremental agent budget. A separate column values owner attention at EUR60.00/hour. Daily minutes are for the entire selected portfolio, not each device. Under that valuation, 5 minutes every day average 2.53 hours/month, worth EUR152.08; 15 minutes every day average 7.60 hours/month, worth EUR456.25. Existing subscriptions are not automatically new costs.

Initial development, route-specific license acquisition, Upgrade and transaction costs, staking, repairs, additional internet and exceptional support are excluded. Add applicable costs once before an investment decision. No tax effect, VAT refund, resale or token-price growth is included. These thresholds are lower bounds before excluded costs. An operating year starts after admission, not on purchase; delayed settlement extends calendar recovery.

Thresholds are after the platform revenue share but before unmodelled withdrawal/conversion fees. Once actual fee amounts are known, either add them once to the targets and compare before-fee payouts, or deduct them once from payouts and compare with the current targets; do not do both.

## 1-year targets at 12 offered hours/day

Required worker payout is after the platform share, before unmodelled withdrawal/conversion fees and before the operating expenses shown here. Use payout statements to distinguish the before-fee amount from the net receipt; points and provisional token estimates do not establish recovery.

| Capital target | Capital EUR | Power EUR/month | Cash payout needed EUR/month | With 5 min/day valued EUR/month | With 15 min/day valued EUR/month |
| --- | ---: | ---: | ---: | ---: | ---: |
| one_pgx | 5,450.00 | 10.38 | 474.55 | 626.63 | 930.80 |
| pgx_pair | 10,900.00 | 20.76 | 939.10 | 1,091.18 | 1,395.35 |
| mac_net | 10,831.05 | 12.57 | 925.15 | 1,077.24 | 1,381.40 |
| mac_gross | 12,888.95 | 12.57 | 1,096.65 | 1,248.73 | 1,552.90 |
| fleet_mac_net | 21,731.05 | 33.33 | 1,854.25 | 2,006.33 | 2,310.50 |
| fleet_mac_gross | 23,788.95 | 33.33 | 2,025.74 | 2,177.83 | 2,481.99 |

Mac net/gross are alternative capital bases. The PGX basis is the user's EUR10,900.00 statement; a combined net-Mac target is not a verified all-net invoice total. One-PGX cost is half the pair's stated cost, an allocation rather than an individual invoice. Full 12/24-hour and 1/3-year cases are in [economics.csv](economics.csv).

## Accepted-order examples

Illustration only. `near_example` assumes a EUR20.00-equivalent customer price, a 5% platform share and EUR3.00 of non-power variable cost per accepted paid order, leaving EUR16.00 contribution. `apify_example` assumes a EUR20.00-equivalent customer price, a 20% platform share and EUR3.00 of non-power variable cost per accepted paid order, leaving EUR13.00 contribution.

The variable allowance covers per-order platform/API/storage/retry costs and excludes physical electricity already counted separately. No customer demand, conversion, capacity or these prices/costs are established. Failed attempts, revisions and refunds beyond the allowance increase the required count.

| Example | Capital target | Owner min/day | Contribution/order EUR | Monthly target EUR | Accepted paid orders/month |
| --- | --- | ---: | ---: | ---: | ---: |
| near_example | one_pgx | 0 | 16.00 | 474.55 | 30 |
| apify_example | one_pgx | 0 | 13.00 | 474.55 | 37 |
| near_example | one_pgx | 5 | 16.00 | 626.63 | 40 |
| apify_example | one_pgx | 5 | 13.00 | 626.63 | 49 |
| near_example | pgx_pair | 0 | 16.00 | 939.10 | 59 |
| apify_example | pgx_pair | 0 | 13.00 | 939.10 | 73 |
| near_example | pgx_pair | 5 | 16.00 | 1,091.18 | 69 |
| apify_example | pgx_pair | 5 | 13.00 | 1,091.18 | 84 |
| near_example | fleet_mac_net | 0 | 16.00 | 1,854.25 | 116 |
| apify_example | fleet_mac_net | 0 | 13.00 | 1,854.25 | 143 |
| near_example | fleet_mac_net | 5 | 16.00 | 2,006.33 | 126 |
| apify_example | fleet_mac_net | 5 | 13.00 | 2,006.33 | 155 |

Apify's non-power variable allowance must cover its platform costs as well as external service costs; the revenue share does not pay those for the creator. Ordinary free-plan runs and promotional-credit rules must be treated according to actual platform billing. NEAR's fee is not a guarantee of acceptance or German payout approval. These calculations are for completed paid service work, not permission to bid, accept a job or publish a listing.

Sources: [NEAR job terms](https://market.near.ai/job-terms), [Apify pay-per-event economics](https://docs.apify.com/actors/monetize/pay-per-event), [baseline input provenance](../inputs-and-provenance.md).

## Reproduce

```sh
python3 economics.py --check --write
```

The CSV files and this report are deterministic. Edit economics-inputs.json or the shared baseline, then regenerate. The focused report requires the scenario grids to retain 12 offered hours/day, 1 recovery year and owner-minute values 0, 5, 15; validation rejects missing anchors. Additional scenarios may be added to the CSV grids. Prose assumptions and order contributions are generated from the current inputs.
