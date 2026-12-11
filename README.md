# Smart Supermarket Simulation System

An AnyLogic model of one 12-hour supermarket day: customers arrive, shop in five sections,
wait in a shared checkout queue, pay at one of up to eight cashiers and leave.

Built and tested with **AnyLogic 8.9.10 Personal Learning Edition** on Windows 11,
using the Process Modeling Library.

![Store view](screenshots/01_store_view.png)

## Objectives

- Model customer flow from entrance to exit.
- Measure waiting time, queue length, cashier utilization, time in store and throughput.
- Compare staffing levels under different demand levels.

## How to run

1. In AnyLogic choose **File > Open** and select `SmartSupermarketSimulation.alp`.
2. Click the arrow next to the green **Run** button and pick an experiment.
   AnyLogic reorders this list by last use, so read the name before clicking.

| Experiment | What it does |
|---|---|
| `Simulation` | Animated 12-hour day with controls and dashboard. Starts immediately. |
| `ScenarioComparison` | 6 scenarios x 10 seeds. Press **Run** (bottom left). Writes `Scenario_Results.csv`. |
| `ValidationTests` | 8 test runs and 10 checks. Press **Run**. Writes `Validation_Report.txt` and `Validation_Results.csv`. |

If Windows Firewall asks about OpenJDK on the first run, the model does not need network
access; it ran correctly here after pressing **Cancel**.

### Controls

| Control | Range | Default | Takes effect |
|---|---|---|---|
| Cashiers | 1 to 8 | 3 | At once. A closing cashier first finishes the current customer. |
| Arrivals per hour | 1 to 120 | 30 (one every 2 min) | After the next already scheduled arrival |
| Average shopping time (min) | 1 to 40 | 12 | Customers who arrive afterwards |
| Average checkout time (min) | 1 to 10 | 3 | Checkouts that start afterwards |
| Speed (simulated min per second) | 1 to 60 | 4 | At once |
| Start / Pause / Reset | | | Reset restarts the day with the default values |

Sliders keep every input inside its valid range. The buttons at the top switch between
**Store view**, **Dashboard** and **Process logic**. AnyLogic's own bar at the bottom also
offers fast-forward to the end of the day.

### Changing parameters outside the sliders

- Select `Main` and edit `numCashiers`, `arrivalRatePerHour`, `avgShoppingMinutes`,
  `avgCheckoutMinutes`, `avgItems` or `randomSeed`.
- The run length is the stop time in the properties of each experiment (720 minutes).
- For lasting changes edit `tools/generate_model.py` or `src/*.java`, then regenerate.

> **The `.alp` file is generated.** `python tools/generate_model.py` overwrites it, so
> edits made inside AnyLogic are lost on the next regeneration.

## Process flow

```
source -> shopping -> checkoutQueue -> checkoutService -> releaseCashier -> leaving -> exit
(Source)  (Delay)     (Seize)          (Delay)            (Release)         (Delay)    (Sink)
                         |
                    cashiers (ResourcePool)
```

![Process logic](screenshots/04_process_logic.png)

## Agents and classes

**Main** holds the flowchart, the resource pool, the animation, the dashboard and the parameters.

**Customer** is one shopper.

| Attribute | Meaning |
|---|---|
| `customerId` | Unique number in arrival order |
| `arrivalTime` | Time of entry |
| `shoppingTime` | Time spent shopping |
| `waitingTime` | Checkout start minus queue entry |
| `checkoutTime` | Service duration at the cashier |
| `totalTimeInStore` | Exit time minus arrival time |
| `numberOfItems` | Basket size |
| `shoppingCategory` | First section visited, which also sets the figure's colour |
| `state` | Created, Shopping, Waiting, Checkout, Leaving, Exited |

**Java classes** (no AnyLogic dependency, so they can be unit tested):

- `StoreStats` calculates every KPI.
- `DemandGenerator` draws the random customer behaviour from seeded streams.
- `Scenario` defines the compared scenarios.

## Distributions and assumptions

| Quantity | Distribution |
|---|---|
| Time between arrivals | Exponential (Poisson arrivals) |
| Shopping time | mean x Triangular(0.4, 0.9, 1.7) |
| Number of items | 1 + Poisson(mean - 1), mean 8 |
| Sections visited | 1, 2 or 3 with equal probability, chosen at random from 5 |
| Checkout time | mean x Triangular(0.6, 1.0, 1.4) x (0.5 + 0.5 x items / 8) x cashier factor |

- Cashier factors for C1 to C8: 0.90, 1.00, 1.10, 0.95, 1.05, 1.00, 0.92, 1.08.
- One shared first-come, first-served queue with no limit; nobody gives up.
- A customer goes to the lowest-numbered free cashier, so C1 is the busiest.
- The store starts empty. Customers still inside at 12:00 are counted as unserved.
- Walking to the exit takes 0.5 minutes and is included in time in store.
- Each seed produces the same customers whatever the number of cashiers.

## KPI definitions

| KPI | Definition |
|---|---|
| Total Entered | Customers who arrived |
| Currently Inside | Entered minus exited |
| Completed Checkout | Customers whose cashier service finished |
| Total Served (left store) | Customers who reached the exit |
| Average / maximum waiting time | Over customers who started checkout |
| Average shopping time | Over customers who finished shopping |
| Average time in store | Over customers who exited |
| Maximum queue length | Largest queue that lasted longer than zero time |
| Average queue length | Time-weighted |
| Cashier utilization | Busy time / open time x 100 |
| Throughput | Completed checkouts per simulated hour |

All averages are 0 when there is nothing to average.

![Dashboard](screenshots/02_dashboard.png)

## Scenarios

Means of 10 runs (seeds 42 to 51). Per-run rows are in `Scenario_Results.csv`.

| Scenario | Cashiers | Arrivals/h | Served | Avg wait (min) | Max queue | Utilization | Time in store (min) | Unserved at end |
|---|---|---|---|---|---|---|---|---|
| S1 Normal Day | 3 | 30 | 349.2 | 0.22 | 4.0 | 47.2% | 15.59 | 5.6 |
| S2 Peak Hours | 3 | 50 | 574.6 | 1.61 | 9.8 | 79.1% | 17.04 | 16.5 |
| S3 More Cashiers | 5 | 30 | 349.2 | 0.01 | 1.6 | 28.3% | 15.37 | 5.6 |
| S4 High Demand | 3 | 75 | 708.5 | 65.00 | 164.2 | 97.9% | 80.18 | 179.5 |
| S5 Peak + 5 Cashiers | 5 | 50 | 576.8 | 0.09 | 4.5 | 47.4% | 15.52 | 14.5 |
| S6 High Demand + 5 Cashiers | 5 | 75 | 869.4 | 0.50 | 9.4 | 72.0% | 15.96 | 18.8 |

## Testing results

**Unit tests** (29 of 29 passed):

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\tests\run-tests.ps1
```

**`ValidationTests` experiment** (10 of 10 checks passed):

| Test | Cashiers | Arrivals/h | Entered | Completed | Avg wait | Max queue | Utilization |
|---|---|---|---|---|---|---|---|
| Zero demand | 3 | 0 | 0 | 0 | 0.00 | 0 | 0.0% |
| Very low demand | 3 | 2 | 18 | 18 | 0.00 | 0 | 2.3% |
| High demand | 3 | 90 | 1062 | 707 | 112.38 | 333 | 98.1% |
| One cashier | 1 | 30 | 360 | 255 | 98.25 | 98 | 96.6% |
| Three cashiers | 3 | 30 | 360 | 351 | 0.17 | 4 | 48.0% |
| Five cashiers | 5 | 30 | 360 | 351 | 0.01 | 2 | 28.7% |
| Two repeats of three cashiers | 3 | 30 | 360 | 351 | 0.17 | 4 | 48.0% |

The 60 scenario runs recorded 0 consistency errors in 43,260 checks. Each check compares
the flowchart's own block counts with the statistics.

**Manual checks in the running model:** Start, Pause, Reset (during a run and after it
finished), the cashier, arrival, shopping, checkout and speed sliders, and the three views.

## Project files

| Path | Content |
|---|---|
| `SmartSupermarketSimulation.alp` | The AnyLogic project |
| `src/` | Java classes embedded in the model |
| `tests/` | Unit tests and their runner |
| `tools/` | Model generator (needs Python 3) |
| `screenshots/` | Store view, dashboard, flowchart, experiments |
| `Academic_Report.md` | Written report |
| `Scenario_Results.csv` | Scenario outputs |
| `Validation_Report.txt`, `Validation_Results.csv` | Validation outputs |

There are no external image or media assets; all graphics are drawn inside the model.

## Limitations and future work

- One shared queue; separate per-cashier queues are not modelled.
- Customers move in straight lines, with no aisle paths or collision avoidance, and figures can overlap.
- The queue drawing has 108 places; longer queues are still counted correctly.
- Arrival rate is constant unless changed by hand; there is no hourly demand profile.
- Section choice affects the animation only, not shopping time or basket size.
- Distributions and their parameters are assumptions, not fitted to real store data.
- The sliders cannot set zero arrivals; use the parameter or `ValidationTests`.
- Only 3 and 5 cashiers are compared across all demand levels; 4 is worth testing.

Possible extensions: time-of-day demand, balking and abandonment, express lanes,
self-checkout, staff cost against waiting cost, and an optimization experiment.
