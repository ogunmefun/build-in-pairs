[All projects](../README.md) / 03

# Second Chance · Find tenders that come back

> **Rating 4.8/10** · Money 3 · Real use 4 · Finishable 6 · Success 3 · Edge 6 · Résumé 7
>
> Unusual idea on public records. There may be too few reissued bids to sell. [Compare all 13](../SCORECARD.md)

A regional supplier missed a paving bid. The agency received no offers and advertised the work again under a new number. Can the supplier find the second opportunity even when the title changes?

## Build the first demo

Import [five fictional notices](../samples/README.md#second-chance). Link explicitly referenced prior notices within the same agency. Put similar titles in a separate review queue. Let someone inspect the evidence and export a shortlist. Display publication dates and current status.

Restrict the first real pilot to one agency and one trade using permitted public records. Manually confirm open status before sharing. No automated bidding or claims about odds of winning.

## Prove it

Only E20 gets a confirmed link. Rename E20 and keep its reference. Remove that reference and require review. Reimport the file without creating duplicate leads. Measure confirmed-link precision and how many suggestions a reviewer must inspect per useful lead.

## Four-person build plan

Agency-scoped notices → source-linked candidate pairs → human verification → opt-in digest. Keep research suggestions out of confirmed alerts.

[Downloadable task board](../boards/03-second-chance.csv) · [Team schedule](../START_HERE.md) · [Launch playbook](../LAUNCH.md)

Keep the same owner letter throughout. Each package includes tests, documentation and a partner review. Run the customer experiment alongside development, starting in week one.

### Weeks 1–2 · Working demo

- [ ] **3-A1 · Source ingestion** — Import the five notices with stable agency and notice keys.
- [ ] **3-B1 · Record matching** — Resolve exact prior IDs within each agency.
- [ ] **3-C1 · Analyst console** — Display the E17 and E20 evidence side by side.
- [ ] **3-D1 · Distribution** — Generate one source-linked sample digest.

### Weeks 3–5 · Core engineering

- [ ] **3-A2 · Source ingestion** — Add one permitted feed or manual CSV adapter with publication history.
- [ ] **3-B2 · Record matching** — Rank unlinked candidates by title, trade and dates.
- [ ] **3-C2 · Analyst console** — Add approve, reject and defer with evidence notes.
- [ ] **3-D2 · Distribution** — Implement trade filters, deduplication and an empty-week report.

### Weeks 6–8 · Integration and field trials

- [ ] **3-A3 · Source ingestion** — Detect changed status, missing fields and stale sources on repeated imports.
- [ ] **3-B3 · Record matching** — Explain each suggestion and separate unknown outcomes from no bids.
- [ ] **3-C3 · Analyst console** — Reopen reviewed links after source changes and flag closed deadlines.
- [ ] **3-D3 · Distribution** — Preview an opt-in delivery list with unsubscribe suppression and a send log.

### Weeks 9–12 · Release and paid pilot

- [ ] **3-A4 · Source ingestion** — Rebuild the catalogue from snapshots without duplicates.
- [ ] **3-B4 · Record matching** — Measure precision and missed reissues on a hand-labelled time split.
- [ ] **3-C4 · Analyst console** — Test wrong-agency collisions and time ten verification decisions.
- [ ] **3-D4 · Distribution** — Dry-run four weekly digests and prove stale or withdrawn leads stay out.

## Getting the first customers

**Who to approach** · One trade in one region where small suppliers already bid. Start by asking three contractors which agencies they actually monitor.

**Public launch** · Publish a free historical timeline of a verified reissue and a sample weekly bulletin. Put a signup link beside it. Ask a trade newsletter to feature one example and share one dated public-source breakdown per week. Keep current paid alerts free of speculative matches.

**First message** · “Which rebids did you hear about too late last quarter? We’re testing a weekly shortlist for one trade. Would you rate two sample editions for relevance?”

**First paid delivery** · $25 for four weekly editions for one trade, including source links, current status and verification dates. Disclose empty-week handling before taking payment.

**Next sale** · Twenty subscribers would bill $500 per four-week cycle. At four total research hours per issue, that is $31.25 per research hour before sales, support and costs. Share research across subscribers.

**Decision rule** · Inspect eight prior weeks before building delivery. Require four useful reissues in that window and three prepaid readers after two samples. If supply is too sparse, stop the subscription and test one-off research instead.

All prices are USD experiments. The examples show gross billings before costs and team time. No sales are assumed.

**Portfolio artifact** · A traceable record-linking graph with an interactive threshold showing the cost of false matches.
