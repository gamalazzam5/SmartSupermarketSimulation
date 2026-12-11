# Simulation of Customer Flow and Checkout Staffing in a Supermarket

## Abstract

This report describes a discrete-event, agent-animated simulation of a supermarket built in
AnyLogic 8.9.10. Customers arrive at random, shop, join a shared queue and pay at one of
several cashiers. Six scenarios combining three demand levels with three or five cashiers
were each run ten times over a 12-hour day. With three cashiers the mean waiting time was
0.22 minutes at 30 arrivals per hour and 1.61 minutes at 50, but 65 minutes at 75, where
demand exceeded checkout capacity. Five cashiers held the mean wait at 0.50 minutes at 75
arrivals per hour. The results come from assumed input distributions and are not
calibrated to a real store.

## 1. Introduction

Checkout queues are a visible source of customer dissatisfaction, while idle cashiers are a
cost. The trade-off depends on random arrivals and service times, which makes simulation a
suitable tool: it allows staffing levels to be compared under identical demand without
disturbing a real store.

## 2. Problem Statement

How many cashiers does a supermarket need at different demand levels to keep waiting times
and queues short without leaving cashiers mostly idle?

## 3. Objectives

1. Model the customer path from entrance to exit.
2. Measure waiting time, queue length, utilization, time in store, throughput and the number
   of customers unfinished at closing.
3. Compare scenarios under common random numbers.
4. Verify that the model conserves customers and behaves plausibly in extreme cases.

## 4. Methodology

The process is modelled with the AnyLogic Process Modeling Library. Each customer is an
agent that is also animated on a 2D floor plan. Statistics and random sampling are written
as plain Java classes and unit tested separately from the model.

Each run is a terminating simulation of 720 minutes that starts with an empty store; no
warm-up period is removed. Each scenario was replicated ten times with seeds 42 to 51.
Every source of randomness has its own seeded stream and a customer's attributes are drawn
on arrival, so scenarios with the same demand and seed receive the same customers (common
random numbers). The runs were executed with an AnyLogic Parameter Variation experiment.

## 5. Model Design

### 5.1 Process

`Source -> Delay (shopping) -> Seize -> Delay (checkout) -> Release -> Delay (leaving) -> Sink`,
with a `ResourcePool` of cashiers. The queue is the one in front of `Seize`.

![Flowchart](screenshots/04_process_logic.png)

### 5.2 Customer agent

Each customer records an identifier, arrival time, shopping time, waiting time, checkout
time, total time in store, number of items, first section visited and current state.

### 5.3 Inputs

| Input | Value or distribution |
|---|---|
| Interarrival time | Exponential, mean 60 / rate minutes |
| Shopping time | 12 min x Triangular(0.4, 0.9, 1.7) |
| Items | 1 + Poisson(7) |
| Sections visited | 1 to 3, equally likely, from 5 |
| Checkout time | 3 min x Triangular(0.6, 1.0, 1.4) x (0.5 + 0.5 x items / 8) x cashier factor |
| Cashier factors (C1 to C8) | 0.90, 1.00, 1.10, 0.95, 1.05, 1.00, 0.92, 1.08 |

### 5.4 Assumptions

One first-come, first-served queue; no balking or abandonment; a customer takes the
lowest-numbered free cashier; cashiers take no breaks; arrival rate is constant within a
run; walking to the exit takes 0.5 minutes.

### 5.5 Measures

- Waiting time = checkout start - queue entry.
- Time in store = exit time - arrival time.
- Utilization = busy time / open time x 100.
- Throughput = completed checkouts / simulated hours.

Waiting time averages over customers who reached a cashier, and time in store over customers
who left. In overloaded scenarios both understate the experience of those still waiting.

### 5.6 Animation and dashboard

![Store view](screenshots/01_store_view.png)

![Dashboard](screenshots/02_dashboard.png)

## 6. Simulation Results

### 6.1 Verification

All 29 unit-test checks and all 10 model validation checks passed. In every validation and
scenario run, customers entered equalled customers inside plus customers exited. The 60
scenario runs had no mismatch between flowchart block counts and statistics in 43,260
checks.

| Validation case | Cashiers | Arrivals/h | Avg wait (min) | Max queue | Utilization |
|---|---|---|---|---|---|
| Zero demand | 3 | 0 | 0.00 | 0 | 0.0% |
| Very low demand | 3 | 2 | 0.00 | 0 | 2.3% |
| High demand | 3 | 90 | 112.38 | 333 | 98.1% |
| One cashier | 1 | 30 | 98.25 | 98 | 96.6% |
| Three cashiers | 3 | 30 | 0.17 | 4 | 48.0% |
| Five cashiers | 5 | 30 | 0.01 | 2 | 28.7% |

Two repeated runs with one seed gave identical results.

As a plausibility check, 30 arrivals per hour with a 3-minute mean service gives an offered
load of 1.5 cashiers, or about 50% utilization of three. The simulated mean was 47.2%,
close to this estimate, which ignores the empty start, work unfinished at closing and the
different cashier speeds.

### 6.2 Scenario means

| Scenario | Cashiers / arrivals per h | Served | Avg wait (min) | Max wait (min) | Avg queue | Max queue | Utilization | Time in store (min) | Unserved at end | Throughput/h |
|---|---|---|---|---|---|---|---|---|---|---|
| S1 Normal Day | 3 / 30 | 349.2 | 0.22 | 3.62 | 0.11 | 4.0 | 47.2% | 15.59 | 5.6 | 29.1 |
| S2 Peak Hours | 3 / 50 | 574.6 | 1.61 | 9.05 | 1.30 | 9.8 | 79.1% | 17.04 | 16.5 | 47.9 |
| S3 More Cashiers | 5 / 30 | 349.2 | 0.01 | 0.65 | 0.00 | 1.6 | 28.3% | 15.37 | 5.6 | 29.1 |
| S4 High Demand | 3 / 75 | 708.5 | 65.00 | 130.59 | 78.54 | 164.2 | 97.9% | 80.18 | 179.5 | 59.0 |
| S5 Peak + 5 Cashiers | 5 / 50 | 576.8 | 0.09 | 2.58 | 0.08 | 4.5 | 47.4% | 15.52 | 14.5 | 48.1 |
| S6 High Demand + 5 Cashiers | 5 / 75 | 869.4 | 0.50 | 5.30 | 0.60 | 9.4 | 72.0% | 15.96 | 18.8 | 72.5 |

"Served" is completed checkouts. "Max wait" and "Max queue" are means of the ten per-run
maxima. "Unserved at end" is everyone still inside at closing, including shoppers.

### 6.3 Variation between runs

Mean and 95% confidence half-width (t distribution, 9 degrees of freedom):

| Scenario | Avg wait (min) | Max queue | Utilization (%) | Served |
|---|---|---|---|---|
| S1 | 0.22 ± 0.08 | 4.0 ± 1.2 | 47.2 ± 1.5 | 349 ± 10 |
| S2 | 1.61 ± 0.32 | 9.8 ± 2.0 | 79.1 ± 1.8 | 575 ± 13 |
| S3 | 0.01 ± 0.00 | 1.6 ± 0.8 | 28.3 ± 0.9 | 349 ± 10 |
| S4 | 65.00 ± 6.42 | 164.2 ± 20.2 | 97.9 ± 0.3 | 709 ± 4 |
| S5 | 0.09 ± 0.03 | 4.5 ± 1.0 | 47.4 ± 1.1 | 577 ± 13 |
| S6 | 0.50 ± 0.07 | 9.4 ± 1.5 | 72.0 ± 1.7 | 869 ± 21 |

## 7. Scenario Comparison

![Scenario comparison](screenshots/05_scenario_comparison.png)

**Normal demand (S1, S3).** Going from three to five cashiers cut the mean wait from 0.22 to
0.01 minutes and served the same number of customers. Utilization fell from 47% to 28%. The
saving of about 13 seconds per customer is unlikely to justify two extra cashiers, so S1 is
the more efficient choice.

**Peak demand (S2, S5).** Three cashiers coped: the mean wait was 1.6 minutes, although the
longest wait averaged 9 minutes. Five cashiers reduced these to 0.09 and 2.6 minutes at
47% utilization. The choice depends on the service target.

**High demand (S4, S6).** Three cashiers can complete only about 60 checkouts per hour at a
3-minute mean, below the 75 arrivals. The queue therefore grew through the day: mean wait 65
minutes, mean maximum queue 164 and 180 customers still inside at closing. Five cashiers
reduced the mean wait to 0.50 minutes and served 161 more customers.

**Which is best.** S3 has the shortest waits, but only because it combines low demand with
extra staff. No single scenario is best across different demand levels. Among those tested,
the sensible policy is three cashiers at about 30 arrivals per hour and five at about 75.
At about 50 per hour, three suffice if a 9-minute longest wait is acceptable. Four cashiers
were not tested.

## 8. Conclusion

The model reproduces the expected behaviour of a multi-server queue within a full customer
journey. Waiting is negligible while utilization is moderate, rises noticeably near 80% and
becomes unmanageable when demand exceeds capacity. Staffing should follow demand: extra
cashiers add little on a normal day but are essential at high demand. These conclusions hold
for the assumed inputs; field data would be needed before applying the numbers to a store.

## 9. Future Work

- Fit arrival, shopping and service distributions to observed data.
- Add a time-of-day arrival profile and shift schedules.
- Test four cashiers and optimize staffing against staff and waiting costs.
- Model balking, abandonment, express lanes, self-checkout and per-cashier queues.
- Add walking paths and pedestrian interaction.
