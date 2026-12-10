# Generated financial scenarios

Research date: 2026-12-10. Reproduce with `python model/calculate.py --write`.

A model year is 8,760 calendar hours from the chosen start, not the remaining part of 2026. Monthly values are annual / 12.

Electricity: EUR 0.2994/kWh. Frozen FX: USD 1.0855 per EUR (2026-12-10).

Baseline: online 100.00% of calendar hours; active-power fraction equals paid fraction. These fractions are independent inputs in evaluate(); unpaid activity is varied separately in sensitivity.csv. Income tax, tax savings, VAT refunds and resale are outside the model. Optional repairs, labor and extra internet total EUR 0.00/year.

Revenue reversals: 0.00%. Payout fee: 0.00% of unreversed revenue plus EUR 0.00/year. Zero defaults are assumptions, not guaranteed costs.

## Two PGXs separately

Fleet income per eligible paid hour before optional adjustments: EUR 1.018885.

| Calendar paid | Host income/year EUR | Electricity/year EUR | Contribution/year EUR | Contribution/month EUR | Capital recovered | Simple payback years |
| --- | --- | --- | --- | --- | --- | --- |
| 0% | 0.00 | 209.82 | -209.82 | -17.48 | -1.92% | never at this margin |
| 10% | 892.54 | 267.52 | 625.02 | 52.09 | 5.73% | 17.44 |
| 20% | 1785.09 | 325.22 | 1459.87 | 121.66 | 13.39% | 7.47 |
| 25% | 2231.36 | 354.07 | 1877.29 | 156.44 | 17.22% | 5.81 |
| 30% | 2677.63 | 382.92 | 2294.71 | 191.23 | 21.05% | 4.75 |
| 40% | 3570.17 | 440.62 | 3129.55 | 260.80 | 28.71% | 3.48 |
| 50% | 4462.72 | 498.32 | 3964.40 | 330.37 | 36.37% | 2.75 |
| 60% | 5355.26 | 556.02 | 4799.24 | 399.94 | 44.03% | 2.27 |
| 65% | 5801.53 | 584.87 | 5216.66 | 434.72 | 47.86% | 2.09 |
| 70% | 6247.80 | 613.72 | 5634.08 | 469.51 | 51.69% | 1.93 |
| 75% | 6694.08 | 642.57 | 6051.50 | 504.29 | 55.52% | 1.80 |
| 80% | 7140.35 | 671.42 | 6468.93 | 539.08 | 59.35% | 1.68 |
| 90% | 8032.89 | 729.12 | 7303.77 | 608.65 | 67.01% | 1.49 |
| 100% | 8925.44 | 786.82 | 8138.61 | 678.22 | 74.67% | 1.34 |

## Two PGXs as one pair

Fleet income per eligible paid hour before optional adjustments: EUR 1.154307.

| Calendar paid | Host income/year EUR | Electricity/year EUR | Contribution/year EUR | Contribution/month EUR | Capital recovered | Simple payback years |
| --- | --- | --- | --- | --- | --- | --- |
| 0% | 0.00 | 209.82 | -209.82 | -17.48 | -1.92% | never at this margin |
| 10% | 1011.17 | 267.52 | 743.65 | 61.97 | 6.82% | 14.66 |
| 20% | 2022.35 | 325.22 | 1697.13 | 141.43 | 15.57% | 6.42 |
| 25% | 2527.93 | 354.07 | 2173.86 | 181.16 | 19.94% | 5.01 |
| 30% | 3033.52 | 382.92 | 2650.60 | 220.88 | 24.32% | 4.11 |
| 40% | 4044.69 | 440.62 | 3604.07 | 300.34 | 33.06% | 3.02 |
| 50% | 5055.86 | 498.32 | 4557.54 | 379.80 | 41.81% | 2.39 |
| 60% | 6067.04 | 556.02 | 5511.01 | 459.25 | 50.56% | 1.98 |
| 65% | 6572.62 | 584.87 | 5987.75 | 498.98 | 54.93% | 1.82 |
| 70% | 7078.21 | 613.72 | 6464.49 | 538.71 | 59.31% | 1.69 |
| 75% | 7583.80 | 642.57 | 6941.22 | 578.44 | 63.68% | 1.57 |
| 80% | 8089.38 | 671.42 | 7417.96 | 618.16 | 68.05% | 1.47 |
| 90% | 9100.55 | 729.12 | 8371.43 | 697.62 | 76.80% | 1.30 |
| 100% | 10111.73 | 786.82 | 9324.90 | 777.08 | 85.55% | 1.17 |

## Legacy EUR 0.48/node-hour reproduction

Fleet income per eligible paid hour before optional adjustments: EUR 0.960000.

| Calendar paid | Host income/year EUR | Electricity/year EUR | Contribution/year EUR | Contribution/month EUR | Capital recovered | Simple payback years |
| --- | --- | --- | --- | --- | --- | --- |
| 0% | 0.00 | 209.82 | -209.82 | -17.48 | -1.92% | never at this margin |
| 10% | 840.96 | 267.52 | 573.44 | 47.79 | 5.26% | 19.01 |
| 20% | 1681.92 | 325.22 | 1356.70 | 113.06 | 12.45% | 8.03 |
| 25% | 2102.40 | 354.07 | 1748.33 | 145.69 | 16.04% | 6.23 |
| 30% | 2522.88 | 382.92 | 2139.96 | 178.33 | 19.63% | 5.09 |
| 40% | 3363.84 | 440.62 | 2923.22 | 243.60 | 26.82% | 3.73 |
| 50% | 4204.80 | 498.32 | 3706.48 | 308.87 | 34.00% | 2.94 |
| 60% | 5045.76 | 556.02 | 4489.74 | 374.14 | 41.19% | 2.43 |
| 65% | 5466.24 | 584.87 | 4881.37 | 406.78 | 44.78% | 2.23 |
| 70% | 5886.72 | 613.72 | 5273.00 | 439.42 | 48.38% | 2.07 |
| 75% | 6307.20 | 642.57 | 5664.63 | 472.05 | 51.97% | 1.92 |
| 80% | 6727.68 | 671.42 | 6056.26 | 504.69 | 55.56% | 1.80 |
| 90% | 7568.64 | 729.12 | 6839.52 | 569.96 | 62.75% | 1.59 |
| 100% | 8409.60 | 786.82 | 7622.78 | 635.23 | 69.93% | 1.43 |

## Mac sensitivities at 50.00% calendar paid

Every rate below is hypothetical. There is no default forecast for the Mac.

| Case | Contribution/year EUR | Contribution/month EUR | Capital recovered | Payback years |
| --- | --- | --- | --- | --- |
| mac_hypothetical_0.10_net | 136.38 | 11.37 | 1.26% | 79.42 |
| mac_hypothetical_0.10_gross | 136.38 | 11.37 | 1.06% | 94.50 |
| mac_hypothetical_0.25_net | 793.38 | 66.12 | 7.33% | 13.65 |
| mac_hypothetical_0.25_gross | 793.38 | 66.12 | 6.16% | 16.25 |
| mac_hypothetical_0.50_net | 1888.38 | 157.37 | 17.43% | 5.74 |
| mac_hypothetical_0.50_gross | 1888.38 | 157.37 | 14.65% | 6.83 |
| mac_hypothetical_0.75_net | 2983.38 | 248.62 | 27.54% | 3.63 |
| mac_hypothetical_0.75_gross | 2983.38 | 248.62 | 23.15% | 4.32 |
| mac_hypothetical_1.00_net | 4078.38 | 339.87 | 37.65% | 2.66 |
| mac_hypothetical_1.00_gross | 4078.38 | 339.87 | 31.64% | 3.16 |

## Hypothetical mixed fleet at 50.00% calendar paid

Two separately rented PGXs plus one Mac. The Mac rate and identical utilization across all assets are imposed assumptions.

| Case | Contribution/year EUR | Contribution/month EUR | Capital recovered |
| --- | --- | --- | --- |
| mixed_fleet_hypothetical_mac_0.25_net | 4757.78 | 396.48 | 21.89% |
| mixed_fleet_hypothetical_mac_0.25_gross | 4757.78 | 396.48 | 20.00% |
| mixed_fleet_hypothetical_mac_0.75_net | 6947.78 | 578.98 | 31.97% |
| mixed_fleet_hypothetical_mac_0.75_gross | 6947.78 | 578.98 | 29.21% |

## Calendar utilization needed for annual capital recovery

| Case | Target | Required paid | Feasible <=100.00% online |
| --- | --- | --- | --- |
| pgx_gpuwerk_separate | one_quarter | 35.15% | True |
| pgx_gpuwerk_separate | one_third | 46.03% | True |
| pgx_gpuwerk_separate | one_half | 67.80% | True |
| pgx_gpuwerk_separate | all | 133.08% | False |
| pgx_gpuwerk_pair_cluster | one_quarter | 30.78% | True |
| pgx_gpuwerk_pair_cluster | one_third | 40.31% | True |
| pgx_gpuwerk_pair_cluster | one_half | 59.36% | True |
| pgx_gpuwerk_pair_cluster | all | 116.52% | False |

## Mac rate needed at 50.00% calendar paid

Required rate is after marketplace share and before the optional payout/reversal adjustments stated above.

| Capital basis | Target | Required EUR/paid-hour |
| --- | --- | --- |
| net | one_quarter | 0.687073 |
| net | one_third | 0.893143 |
| net | one_half | 1.305283 |
| net | all | 2.541704 |
| gross | one_quarter | 0.804533 |
| gross | one_third | 1.049756 |
| gross | one_half | 1.540203 |
| gross | all | 3.011545 |

## PGX sensitivity examples

Except reduced availability, cases use 40.00% calendar paid. Unpaid-active adds 10.00 percentage points of load without income. Rate haircut is 20.00%; electricity price increase is 20.00%.

Reduced availability means online 50.00% × paid 40.00% of listed hours = paid 20.00% of calendar hours. Unavailable hours assume off-state draw of 0 W/device. This is powered-off time, not owner personal-use time; electricity consumed by personal work must be added separately.

| Change | Paid | Active | Online | Electricity/year EUR | Contribution/year EUR |
| --- | --- | --- | --- | --- | --- |
| active_power_150W_each | 40% | 40% | 100% | 440.62 | 3129.55 |
| active_power_200W_each | 40% | 40% | 100% | 545.53 | 3024.64 |
| active_power_240W_each | 40% | 40% | 100% | 629.46 | 2940.72 |
| additional_unpaid_active | 40% | 50% | 100% | 498.32 | 3071.85 |
| host_rate_haircut | 40% | 40% | 100% | 440.62 | 2415.52 |
| electricity_price_increase | 40% | 40% | 100% | 528.75 | 3041.43 |
| reduced_availability | 20% | 20% | 50% | 220.31 | 1564.78 |

## Interpretation limits

Simple payback assumes an unchanged annual contribution forever; it is not a forecast. Negative recovery means electricity and optional expenses exceed receipts, not that any purchase cost was recovered. Price changes, machine acceptance, unbilled activity, forfeiture, downtime and bank settlement can all change outcomes. Adapter ratings in the power sensitivities are upper stress assumptions, not measured consumption. CSVs preserve nine decimal places for reproducibility; platform invoice rounding and real FX can differ.
