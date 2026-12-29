# Starter data and expected results

All examples here are fictional. Use these as shared acceptance checks, then have each partner write a fresh case the other hasn’t seen. These are expected outputs for future applications.

## MarginWatch

Compare [before](marginwatch/before.csv) with [after](marginwatch/after.csv). Lines start at 1 including the header. The percentage is 100 × (new unit price / old unit price − 1). Round only the final display.

| Supplier | Item | Lines before → after | Expected result |
|---|---|---|---|
| North | OIL-01 | 2 → 2 | increase · $3.000/L → $3.625/L · +20.83% |
| North | RICE-02 | 3 → 3 | unchanged · $4/kg |
| South | OIL-01 | 4 → 4 | decrease · $5/L → $4.50/L · −10% |
| North | SAUCE-03 | 5 → 5 | needs_review · volume versus mass |
| North | SALT-04 | 6 → absent | missing |
| South | TEA-05 | absent → 6 | new |

## BidShield

Compare [original](bidshield/original.txt) and [amendment](bidshield/amendment.txt). Page 1 moves the deadline seven days at the same time. Page 2 adds signed acknowledgment. The insurance requirement merely moves. Ignore document headers.

## Second Chance

In [the notices](second-chance/notices.csv), only E20 explicitly references E17. E21 can enter a review queue. O19 has no confirmed no-bid predecessor. Never infer zero bids from an unknown outcome.

## QueueLab

Replay [the arrivals](queuelab/arrivals.csv) in file order. Assign each job to the earliest available server, breaking ties by lower server ID. Start at the later of arrival and availability. Time starts at minute zero.

| Servers | Waits A–D in minutes | Mean wait | Last finish |
|---|---|---|---|
| 1 | 0, 3, 5, 5 | 3.25 | 10 |
| 2 | 0, 0, 2, 0 | 0.50 | 6 |

## Repair Atlas

Search [the manuals](repair-atlas/manuals.md). Iris 20 E7 returns Calendar on page 4. Iris 20S E7 returns Labels on page 9. E7 alone requires a model. Iris 20 E8 has no matching entry.

## Release Lens

Compare [before](release-lens/before.json) and [after](release-lens/after.json). GET /items now requires the region query parameter. Sort is optional and lang is unchanged. An old request with only lang fails the new declared requirements. Reversing the comparison must never report a newly required region.

[Back to the projects](../README.md)
