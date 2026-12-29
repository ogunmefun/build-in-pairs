[All projects](../README.md) · [Team schedule](../START_HERE.md) · [CSV task board](../boards/09-league-desk.csv)

# Sports League · Fix the schedule when a field closes

> **Rating 5.5/10** · Money 5 · Real use 6 · Finishable 7 · Success 5 · Edge 3 · Résumé 7
>
> A real recurring headache with a fun rainout demo. Free schedulers exist. [Compare all 14](../SCORECARD.md)

A recreational league loses a field on Saturday. Reschedule a four-team tournament without double-booking a team or erasing results.

## Build the first demo

Load [six fixtures and the open slots](../samples/README.md#sports-league). Close the South field after the first two games. Keep finished results and unaffected games where they are, move only what must move, and show the old and new times side by side.

## Prove it

Match the expected moves and standings. Then remove the 13:00 slot and confirm one game is reported as unplaced. A schedule that double-books a team or silently drops a game is a failure. Check every team for overlaps after each change.

**Why pay you?** [LeagueLobster](../SOURCES.md#tools-you-have-to-beat) says it is free with ads for leagues of up to 25 teams. The eight-team offer below has to sell your setup and rescheduling help, not the existence of a schedule. Offer to run the league's current tool if that suits the coordinator better.

## First sale

**Offer** · Test $100–500 per season. Start at $150 for one eight-team league with a fixture list, standings and two schedule revisions.

**Public launch** · Share a fictional bracket and rainout replay with intramural coordinators. Offer a live schedule clinic before registration closes.

**Opening message** · “Who fixes the spreadsheet when a field closes? Could we replay last season’s toughest reschedule?”

**Continue or stop** · Secure one season commitment from a coordinator who controls a budget. Decline unlimited last-minute scheduling support.

Prices are USD hypotheses. Start conversations in week one. Keep the first paid engagement within the agreed scope. The longer build below is shared product development that needs repeat demand.

## Four-person roadmap

### Weeks 1–2 · Demo

- [ ] **9-A1 · Scheduling** — Generate fixtures.
- [ ] **9-B1 · Results** — Record scores.
- [ ] **9-C1 · Public site** — Design a phone scoreboard.
- [ ] **9-D1 · Operations** — Import fictional teams.

### Weeks 3–5 · Core build

- [ ] **9-A2 · Scheduling** — Respect field availability.
- [ ] **9-B2 · Results** — Implement agreed tie rules.
- [ ] **9-C2 · Public site** — Filter by team.
- [ ] **9-D2 · Operations** — Separate scorer permissions.

### Weeks 6–8 · Reliability

- [ ] **9-A3 · Scheduling** — Repair a rainout.
- [ ] **9-B3 · Results** — Handle corrections.
- [ ] **9-C3 · Public site** — Show changed times.
- [ ] **9-D3 · Operations** — Add printable backups.

### Weeks 9–12 · Pilot and evidence

- [ ] **9-A4 · Scheduling** — Check every team for conflicts.
- [ ] **9-B4 · Results** — Compare standings with a hand tally.
- [ ] **9-C4 · Public site** — Run a spectator usability test.
- [ ] **9-D4 · Operations** — Rehearse tournament handoff.

**Portfolio artifact** · A before-and-after rainout replay with a conflict check and one honestly unplaced game.

Each owner should publish a reproducible test, a design decision and a measured result using fictional inputs. Keep customer data private.

[Launch checklist](../LAUNCH.md) · [Portfolio guide](../PORTFOLIO.md)
