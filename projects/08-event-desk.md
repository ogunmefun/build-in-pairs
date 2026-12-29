[All projects](../README.md) · [Team schedule](../START_HERE.md) · [CSV task board](../boards/08-event-desk.csv)

# Event Management Platform

> **Rating 5.3/10** · Money 4 · Real use 6 · Finishable 7 · Success 5 · Edge 3 · Résumé 7
>
> Clubs would use it on the night. Free ticketing apps cap the price. [Compare all 14](../SCORECARD.md)

A campus organizer needs to admit 100 guests quickly. Scan a fictional QR pass twice and show how the second scan is handled.

## Build the first demo

Load [four fictional passes and six scans](../samples/README.md#event-management). Show a large admitted or refused result with the reason, and keep a running count. Store no guest details in the QR code itself. Start with one device and one door.

## Prove it

Match all six expected results. Replay scans 4 and 5 at the same moment from two doors and confirm exactly one is admitted, whichever arrives first. Disconnect the network and confirm the console says so instead of quietly admitting people. Time 20 mock guests against a paper list.

**Why pay you?** [Eventbrite](../SOURCES.md#tools-you-have-to-beat) is free for free events and lists mobile check-in. Ask the club why it isn't using something similar. If there is no good reason, sell the rehearsal and door support instead of new software.

## First sale

**Offer** · Offer $50–200 per event. Start at $100 for one door, up to 100 passes, a rehearsal and an attendance count. The organizer retains ticket sales and refunds.

**Public launch** · Publish a mock door challenge with 20 passes. Ask a student union or club treasurer for a supervised trial at a low-stakes event with a manual backup.

**Opening message** · “How long did check-in take last time? Could we rehearse with 20 fake tickets before you commit?”

**Continue or stop** · Seek one funded booking after two rehearsals. Stop if the organizer needs multiple offline gates before duplicate entry can be controlled.

Prices are USD hypotheses. Start conversations in week one. Keep the first paid engagement within the agreed scope. The longer build below is shared product development that needs repeat demand.

## Four-person roadmap

### Weeks 1–2 · Demo

- [ ] **8-A1 · Guest experience** — Design a sample pass.
- [ ] **8-B1 · Admissions** — Issue opaque pass IDs.
- [ ] **8-C1 · Door console** — Build scan feedback.
- [ ] **8-D1 · Reporting** — Count entries.

### Weeks 3–5 · Core build

- [ ] **8-A2 · Guest experience** — Add accessible lookup.
- [ ] **8-B2 · Admissions** — Implement atomic redemption.
- [ ] **8-C2 · Door console** — Add manual fallback.
- [ ] **8-D2 · Reporting** — Separate organizer permissions.

### Weeks 6–8 · Reliability

- [ ] **8-A3 · Guest experience** — Test damaged codes.
- [ ] **8-B3 · Admissions** — Test simultaneous scans.
- [ ] **8-C3 · Door console** — Handle connection loss visibly.
- [ ] **8-D3 · Reporting** — Implement guest data removal.

### Weeks 9–12 · Pilot and evidence

- [ ] **8-A4 · Guest experience** — Measure check-in time.
- [ ] **8-B4 · Admissions** — Reconcile entries with totals.
- [ ] **8-C4 · Door console** — Run a volunteer rehearsal.
- [ ] **8-D4 · Reporting** — Verify a private attendance report.

**Portfolio artifact** · A two-phone recording of one pass scanned at both doors, with a single admission and a count that reconciles.

Each owner should publish a reproducible test, a design decision and a measured result using fictional inputs. Keep customer data private.

[Launch checklist](../LAUNCH.md) · [Portfolio guide](../PORTFOLIO.md)
