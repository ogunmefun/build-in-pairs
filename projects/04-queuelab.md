[All projects](../README.md) · [Team schedule](../START_HERE.md) · [CSV task board](../boards/04-queuelab.csv)

# QueueLab · Replay the lunch rush

> **Rating 5.8/10** · Money 4 · Real use 4 · Finishable 8 · Success 4 · Edge 6 · Résumé 9
>
> The demo people will remember. Most cafés may enjoy it once and not pay twice. [Compare all 14](../SCORECARD.md)

A café manager is deciding whether to add a second counter for lunch. Give them a scrubber that replays the same arrivals under two staffing plans. Each waiting order becomes a dot moving through the line.

## Build the first demo

Load [four anonymous jobs](../samples/README.md#queuelab). Display one counter beside two. Pause at minute four when multiple jobs become eligible, then step forward. Show mean wait, longest wait and completion time in an accessible table alongside the animation.

Keep arrivals and service durations fixed across scenarios. Explain that parallel counters assume independent capacity. Shared equipment can invalidate that assumption. Avoid predictions of customer retention or revenue.

## Prove it

Reproduce 3.25 and 0.50 minutes of mean wait. Test idle gaps and simultaneous arrivals. Every job must start after or at arrival and no counter may serve overlapping jobs. Benchmark 100, 1,000 and 10,000 synthetic jobs separately from animation time.

## Four-person build plan

Timestamped arrivals → deterministic event log → synchronized replays and cost estimates. Run both staffing plans on the same inputs.

Keep the same owner letter throughout. Each package includes tests, documentation and a teammate review. Run the customer experiment alongside development, starting in week one.

### Weeks 1–2 · Working demo

- [ ] **4-A1 · Observation tools** — Import the four jobs and validate elapsed times.
- [ ] **4-B1 · Simulator** — Reproduce both published wait sequences.
- [ ] **4-C1 · Visualization** — Animate one and two counters side by side.
- [ ] **4-D1 · Decision analysis** — Calculate mean wait and final finish times.

### Weeks 3–5 · Core engineering

- [ ] **4-A2 · Observation tools** — Build a phone-friendly anonymous arrival and service timer.
- [ ] **4-B2 · Simulator** — Implement variable counter opening times with explicit tie rules.
- [ ] **4-C2 · Visualization** — Add scrubbing, event stepping and synchronized queue charts.
- [ ] **4-D2 · Decision analysis** — Compare peak waits, staffing minutes and user-entered wage costs.

### Weeks 6–8 · Integration and field trials

- [ ] **4-A3 · Observation tools** — Handle idle intervals, missing stops and corrections without identifying customers.
- [ ] **4-B3 · Simulator** — Compare fixed plans across multiple observed days and check non-overlap.
- [ ] **4-C3 · Visualization** — Provide keyboard playback, reduced motion and a table with equivalent results.
- [ ] **4-D3 · Decision analysis** — Show sensitivity to slower service and warn about shared equipment assumptions.

### Weeks 9–12 · Release and paid pilot

- [ ] **4-A4 · Observation tools** — Reconcile an observed practice run against hand timings.
- [ ] **4-B4 · Simulator** — Benchmark 100 to 10,000 jobs and test simultaneous arrivals.
- [ ] **4-C4 · Visualization** — Verify that every visible state matches the event log after seeking.
- [ ] **4-D4 · Decision analysis** — Produce a printable shift comparison and reconcile costs against a worksheet.

## Getting the first customers

**Who to approach** · Café managers and campus food operators with a real decision about opening a second independent station. Obtain permission for any observations.

**Public launch** · Publish an interactive “Can you beat the lunch rush?” challenge. Let visitors choose when to open a second counter and share a synthetic scorecard. Post a split-screen clip on short-form video channels and demo it in person to campus food operators outside peak hours.

**First message** · “If you had just 30 extra staff minutes, when would you use them? We can replay one anonymous rush and compare two options without filming customers.”

**First paid delivery** · $75 for one 20-minute observation, two simulated staffing plans and a one-page walkthrough. Cap the entire engagement at 90 staff minutes including travel.

**Next sale** · Offer a $225 three-shift study with different demand patterns and a manager briefing. Four studies would bill $900. Include travel and analysis in the time log.

**Decision rule** · Try three sites and seek one paid follow-up. Compare a baseline replay with observed waits before recommending changes. If staff share a bottleneck or the manager cannot change staffing, decline the study.

All prices are USD experiments. The examples show gross billings before costs and team time. No sales are assumed.

**Portfolio artifact** · A short split-screen replay with a reproducible event trace and an explanation of the assumptions.

[Launch checklist](../LAUNCH.md) · [Portfolio guide](../PORTFOLIO.md)
