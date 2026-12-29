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

## Event Management

Process [the scans](event-desk/scans.csv) in order against [the passes](event-desk/passes.csv).

| Scan | Pass | Expected result |
|---|---|---|
| 1 | P-7Q2K | admitted |
| 2 | P-7Q2K | refused · already used at 18:00:05 |
| 3 | P-3X8R | refused · cancelled |
| 4 | P-9M4T | admitted |
| 5 | P-9M4T | refused · already used |
| 6 | P-0000 | refused · unknown pass |

Two guests are admitted and P-5H6W never arrives. Scans 4 and 5 share a timestamp, so if they run in parallel either door may win, but only one.

## Sports League

[Six fixtures](league-desk/fixtures.csv) form a four-team round robin with one-hour slots. G1 and G2 are final when the South field closes. [The open slots](league-desk/open-slots.csv) are all that remain.

- G1 and G2 keep their results. G3 stays at 10:00 and G5 at 11:00, both on North.
- G4 and G6 move to North at 12:00 and 13:00, in either order.
- Without the 13:00 slot, exactly one of G4 and G6 is reported as unplaced.

With three points for a win and one for a draw, the standings after G1 and G2 are Ash 3, Cedar and Dogwood tied on 1, and Birch 0. Show the tie as a tie.

## Local Intelligence

Review [the menu observations](local-intelligence/menus.csv) as of March 5, 2030. Treat anything older than 60 days as stale.

| Café | Expected result |
|---|---|
| Alder | comparable · $3.00 per 100 g |
| Basil | comparable · $2.80 per 100 g |
| Clove | needs_review · portion unknown |
| Dune | not comparable · price includes a drink and side |
| Elm | stale · observed 124 days earlier |

Basil has the higher menu price but the lower price by weight. Do not publish an average from two rows.

[Back to the projects](../README.md)
