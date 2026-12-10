# Rental economics: first-year capital recovery

**At the checked-in tariff and exchange rate, the two PGXs contribute approximately EUR 3,130 in a full operating year at 40% paid calendar utilization, or EUR 3,964 at 50%.** That recovers 28.7% or 36.4% of the stated EUR 10,900 purchase cost after modelled electricity. These are scenarios at a published eligible-hour rate, not predicted bookings or guaranteed bank receipts. The Mac has no verified revenue rate in this model.

## Inputs and time period

[inputs.json](data/inputs.json) records the source and uncertainty of every economic input. Electricity is **EUR 0.2994/kWh gross**, visually rechecked from the supplied GASAG contract. The existing EUR 11.50/month standing charge is excluded because adding the computers does not add another supply contract. The advance payment is a billing schedule, not an allowance of electricity. No later tariff amendment was supplied.

The PGX capital basis remains the user's approximately **EUR 10,900 for both**. Ignoring income taxes does not establish whether this price includes recoverable VAT. The Mac order provides **EUR 10,831.05 net** and **EUR 12,888.95 gross**, including delivery. Both capital bases are shown, without assuming that any VAT refund actually occurs. Operating electricity stays on the supplied gross tariff in both variants.

One model year means **8,760 hours from the chosen operating start**. It is not revenue earned during the remaining days of 2026. A Mac delivery estimate for January 2027 must not be counted as an available Mac in December 2026. Monthly results divide the model year by twelve; they are average months, not a calendar-specific billing schedule.

The model freezes the [ECB reference](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-usd.en.html) supplied in the inputs: **USD 1.0855 per EUR on 10 December 2026**. Consequently, convert USD receipts to EUR by dividing by 1.0855. Actual provider settlement uses its own contractual conversion date/rule.

## Three different fractions

Let `o` be the fraction of calendar hours online, `u` the paid fraction, and `a` the fraction at the assumed active power. Each lies between zero and one; `u` and `a` cannot exceed `o`. They are independent: free trials can increase `a` without increasing `u`, while a paid reservation or billed hold can make `u` greater than `a`.

For `n` equal devices and annual hours `H`:

```text
kWh = n × H × [idle_W × (o − a) + active_W × a + off_W × (1 − o)] / 1000
host receipts before adjustments = H × u × fleet_host_EUR_per_paid_hour
contribution = receipts − reversals − payout fees − electricity − optional operating costs
first-year recovery = contribution / purchase cost
simple payback years = purchase cost / positive annual contribution
```

Baseline scenarios use `o=1`, `a=u` and zero off-state draw. A 40% paid share of **listed hours**, when listed half the year, means only 20% of calendar hours. The scenarios intentionally keep this distinction visible.

## PGX results

[GPUwerk's published terms](https://gpuwerk.com/rent-out-your-spark/requirements/) yield USD 0.79 × 70% = **USD 0.553 per eligible paid node-hour**, equivalent to EUR 0.509443 at the frozen FX. Two single-node rentals therefore earn EUR 1.018885 per hour when both are paid. The model assumes 40 W idle and 150 W active **per PGX**, pending actual wall-meter readings.

| Paid calendar utilization | Annual host income | Annual electricity | Annual contribution | Purchase recovered | Simple payback |
|---|---:|---:|---:|---:|---:|
| 10% | EUR 892.54 | EUR 267.52 | EUR 625.02 | 5.7% | 17.44 years |
| 25% | EUR 2,231.36 | EUR 354.07 | EUR 1,877.29 | 17.2% | 5.81 years |
| 40% | EUR 3,570.17 | EUR 440.62 | EUR 3,129.55 | 28.7% | 3.48 years |
| 50% | EUR 4,462.72 | EUR 498.32 | EUR 3,964.40 | 36.4% | 2.75 years |
| 75% | EUR 6,694.08 | EUR 642.57 | EUR 6,051.50 | 55.5% | 1.80 years |
| 100% | EUR 8,925.44 | EUR 786.82 | EUR 8,138.61 | 74.7% | 1.34 years |

At these assumptions, recovering one quarter, one third or one half of PGX capital in a year requires **35.15%, 46.03% or 67.80%** paid calendar utilization. Full one-year recovery is impossible at this rate: it requires 133.08% utilization. A 100% row is a mathematical ceiling, not a practical expectation.

For a pair cluster, **USD 1.79 × 70% is USD 1.253/hour for both machines together**. Multiplying it by two again would double-count revenue. At 40% pair utilization the annual contribution is EUR 3,604.07; at 50%, EUR 4,557.54. The higher rate is useful only if paid cluster hours exist. Published general partner utilization does not prove equal utilization for a two-node cluster.

[GPUwerk's self-reported snapshot](https://gpuwerk.com/rent-out-your-spark/stats/) gives 40% paid/listed hours in Europe for its recent measurement period. It is a useful scenario anchor, with rounding, cohort and selection limitations; it is not evidence that these machines will repeat that result for a year. Its [current agreement](https://gpuwerk.com/legal/partner-agreement/) also allows unpaid promotional/trial work and substantial reversals for interrupted rentals.

## Electricity and sensitivity

The idle PGX pair costs **EUR 209.82/year** if kept online continuously; at the assumed full active load it costs **EUR 786.82/year**, or EUR 65.57/month. The corresponding Mac range at 30/200 W is EUR 78.68–524.55/year. These values exclude monitor, extra networking, UPS losses and cooling that have not been measured.

At 40% PGX paid utilization, raising active power from 150 to 200 or 240 W per device reduces annual contribution from EUR 3,129.55 to EUR 3,024.64 or EUR 2,940.72. Ten percentage points of unpaid active time reduce it to EUR 3,071.85. A 20% rate reduction cuts it to EUR 2,415.52; a 20% electricity tariff increase cuts it to EUR 3,041.43. Thus, within these cases, realized price and demand move the result more than electricity does.

The 240 W PGX and 385 W Mac sensitivity values are stress inputs, not measured typical consumption. Reducing availability to 50% while preserving 40% paid/listed utilization produces 20% paid/calendar utilization and EUR 1,564.78 PGX contribution. This assumes the machines are **powered off at zero watts during unavailable hours**. If they instead run the owner's jobs, add that personal-use electricity; the lower figure is not the household's total power bill.

## Mac: test the needed rate before assuming income

At 50% paid calendar utilization, 30/200 W costs EUR 301.62/year. The following **hypothetical rates after marketplace share** demonstrate sensitivity; none is a verified M5 Ultra earning rate.

| Hypothetical EUR/paid-hour | Annual contribution | Net-price recovery | Gross-price recovery |
|---|---:|---:|---:|
| 0.10 | EUR 136.38 | 1.3% | 1.1% |
| 0.25 | EUR 793.38 | 7.3% | 6.2% |
| 0.50 | EUR 1,888.38 | 17.4% | 14.7% |
| 0.75 | EUR 2,983.38 | 27.5% | 23.1% |
| 1.00 | EUR 4,078.38 | 37.7% | 31.6% |

To recover **25% of net Mac capital** at 50% paid utilization requires **EUR 0.687073 per paid hour** realized before electricity; recovering **50% requires EUR 1.305283**. Using gross purchase capital raises those thresholds to EUR 0.804533 and EUR 1.540203. Payout charges and reversals would increase required advertised host rates. Token networks should be measured by converted, withdrawable money after conversion costs—not by displayed token rewards.

The mixed-fleet examples in the generated report impose a Mac rate of EUR 0.25 or 0.75 and equal 50% paid utilization across all assets. Their annual contributions are EUR 4,757.78 or EUR 6,947.78. They are conditional sums, not a forecast of the household's income.

## Reproduce and interpret

Run from this directory:

```sh
python model/calculate.py --self-test
python model/calculate.py --write
```

[RESULTS.md](model/RESULTS.md) and four CSVs contain the full grids, capital targets and sensitivities. [scenario_config.json](model/scenario_config.json) exposes the scenario design and zero-default payout/reversal adjustments. Baseline active time equals paid time; additional unpaid load is controlled in the sensitivity configuration. [calculate.py](model/calculate.py) also accepts independent active/paid fractions in its calculation function, uses standard Python and Decimal arithmetic, and derives report labels from the configured values. Output rounding does not reproduce any provider's invoice rules.

The legacy EUR 0.48/PGX-hour case is retained for comparison with the earlier conversation: at 50%, its exact annual contribution is **EUR 3,706.47864**. Revised results mainly reflect corrected FX and explicit arithmetic. Contributions exclude income taxes as requested, along with resale, depreciation as an accounting expense, repairs, labor and extra connectivity at baseline. Simple payback assumes constant conditions over future years; it is not an investment return forecast or a reason to ignore hardware ageing.
