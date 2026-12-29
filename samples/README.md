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

## QueueLab

Replay [the arrivals](queuelab/arrivals.csv) in file order. Assign each job to the earliest available server, breaking ties by lower server ID. Start at the later of arrival and availability. Time starts at minute zero.

| Servers | Waits A–D in minutes | Mean wait | Last finish |
|---|---|---|---|
| 1 | 0, 3, 5, 5 | 3.25 | 10 |
| 2 | 0, 0, 2, 0 | 0.50 | 6 |

## Repair Atlas

Search [the manuals](repair-atlas/manuals.md). Iris 20 E7 returns Calendar on page 4. Iris 20S E7 returns Labels on page 9. E7 alone requires a model. Iris 20 E8 has no matching entry.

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

## Scam Pause

Check [the messages](scam-pause/messages.csv). None are real, and the web address cannot be registered.

| Message | Expected warning signs |
|---|---|
| M1 | time pressure · unexpected payment · unfamiliar link |
| M2 | claims to be family on a new number · gift cards · asks for secrecy |
| M3 | none listed · still show the three safety steps and never say “safe” |
| M4 | asks for a sign-in code |
| M5 | none listed · this advice mentions a code but does not ask for one |

## Story Keeper

Use [the clips](story-keeper/clips.csv). C1, C2, C4 and C5 may appear with their recording times. C3 must never leave the private working copy. C4 keeps the word “unclear” visible.

Born in 1948 and moved at six means the move was in 1954 or 1955, but C5 says 1952. Add one question for Rosa. Don't pick a year for her.

## Show Me Again

Use [the steps](show-me-again/steps.csv).

| App version | Expected result |
|---|---|
| 5 | prints three pages, one step on each |
| 6 | not ready · step 3 has no instruction |
| 7 | no guide for this version · do not offer version 5 instead |

## Big Print Calendar

Check [the activities](big-print-calendar/activities.csv). Publishing stays blocked until all three problems are settled.

| Rows | Expected result |
|---|---|
| A1 and A2 | room clash · Garden Room on Monday, 10:30 to 10:45 |
| A3 and A6 | leader clash · Lee on Tuesday, 14:30 to 15:00 |
| A5 | time problem · ends before it starts |
| A4 | shown as cancelled |
| A7 | no problem |

## Easy Site Check

Review [the clinic page](easy-site-check/clinic.html). We ran axe-core 4.14.1 on it in Chromium.

| Problem | Found by |
|---|---|
| Opening hours in pale gray, contrast about 2.8 to 1 against a 4.5 to 1 minimum | tool |
| Picture with no text description | tool |
| Page blocks zooming | tool |
| Link that only says “click here” | person |
| Parking details in 11-pixel type | person |
| Phone box whose only label disappears as you type | person |

The address line passes at about 7 to 1 and must not be flagged. A clean tool result would not have meant a usable page.

## Front Door Check

Start [the practice shops](front-door-check/practice_shop.py) with `python samples/front-door-check/practice_shop.py`, then open http://127.0.0.1:8014/. It needs only Python, runs on your computer alone and never sends real email. We checked all four results with a real browser.

| Shop | What the customer sees | What reaches the inbox | Result for the owner |
|---|---|---|---|
| works | Thanks | 1 message | reachable |
| lost | Thanks | nothing | **broken, and nobody would know** |
| error | Something went wrong | nothing | broken |
| twice | Thanks | 2 messages | reachable, with a duplicate to fix |

Replay [the check history](front-door-check/runs.csv). Alert after two missing results in a row. Expect one alert at run 5 and one recovery message at run 7. Run 2 is a single blip and sends nothing.

Read [the reply log](front-door-check/replies.csv) as of May 10, 2030 at 09:00 UTC. A person answered two of four inquiries, after 40 minutes and 24 hours. Q3 has waited 66 hours. Q4 got only an automatic reply, so it still counts as unanswered. Say “2 of 4 answered”. An average reply time alone would hide the two that nobody answered.

[Back to the projects](../README.md)
