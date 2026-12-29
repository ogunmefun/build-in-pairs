[All projects](../README.md) / 02

# BidShield · See what changed before submitting a bid

> **Rating 5.3/10** · Money 5 · Real use 5 · Finishable 5 · Success 4 · Edge 5 · Résumé 8
>
> A painful problem, but messy PDFs are hard and one missed form is costly. [Compare all 14](../SCORECARD.md)

A contractor has already assembled a bid when an amendment arrives. Can the team spot a moved deadline and a newly required signature without rereading unchanged pages?

## Build the first demo

Start with [page-tagged text](../samples/README.md#bidshield). Display a timeline and clickable evidence for each change. Add local text-based PDF extraction after the comparison works. Show extraction failures prominently and keep the original documents accessible.

Support one amendment at a time. Leave scans, legal interpretation and submission automation out. An unreadable page prevents an all-clear result.

## Prove it

Flag both substantive changes, ignore reordered insurance wording and preserve the timezone. Change a single digit in a deadline and test an empty extraction. Build a labelled set of document pairs and report missed changes, false alarms and unreadable pages separately.

## Four-person build plan

Page-indexed extracts → aligned sections → evidence-backed changes → reviewer decisions. Keep the original page coordinates available at every stage.

[Downloadable task board](../boards/02-bidshield.csv) · [Team schedule](../START_HERE.md) · [Launch playbook](../LAUNCH.md)

Keep the same owner letter throughout. Each package includes tests, documentation and a partner review. Run the customer experiment alongside development, starting in week one.

### Weeks 1–2 · Working demo

- [ ] **2-A1 · PDF ingestion** — Parse the sample page markers with stable source IDs.
- [ ] **2-B1 · Comparison engine** — Detect the date change and new signature requirement.
- [ ] **2-C1 · Evidence viewer** — Link each flag to both versions.
- [ ] **2-D1 · Review workflow** — Generate a checklist with pending and confirmed states.

### Weeks 3–5 · Core engineering

- [ ] **2-A2 · PDF ingestion** — Extract selectable text from local PDFs and preserve page positions.
- [ ] **2-B2 · Comparison engine** — Align renumbered and moved paragraphs without dropping changed numbers.
- [ ] **2-C2 · Evidence viewer** — Build synchronized page navigation and highlighted source snippets.
- [ ] **2-D2 · Review workflow** — Bind decisions to the exact document pair and invalidate stale confirmations.

### Weeks 6–8 · Integration and field trials

- [ ] **2-A3 · PDF ingestion** — Detect blank pages, repeated headers and unsupported scans.
- [ ] **2-B3 · Comparison engine** — Handle additions, removals and ambiguous timestamps as separate cases.
- [ ] **2-C3 · Evidence viewer** — Add filters for deadlines, forms and unresolved changes with keyboard shortcuts.
- [ ] **2-D3 · Review workflow** — Export a versioned audit report listing every unprocessed page.

### Weeks 9–12 · Release and paid pilot

- [ ] **2-A4 · PDF ingestion** — Publish an extraction scorecard for 20 authorized pairs including failures.
- [ ] **2-B4 · Comparison engine** — Measure missed obligations and false flags on unseen labelled pairs.
- [ ] **2-C4 · Evidence viewer** — Time an estimator finding three changes without coaching.
- [ ] **2-D4 · Review workflow** — Test swapped versions and interrupted review without issuing a false all-clear.

## Getting the first customers

**Who to approach** · Estimators at small electrical or paving contractors who respond to public invitations regularly. Ask a local bid consultant to introduce one team.

**Public launch** · Publish an annotated walkthrough of a closed solicitation using links to the original documents. Pair it with a fictional amendment challenge and a downloadable checklist. Offer a live demo at a contractor association meeting and share the replay on LinkedIn.

**First message** · “Can you find both changes in this amendment in under a minute? I’d like to compare our checklist with your current review on a closed bid.”

**First paid delivery** · $35 for one assisted comparison of two text PDFs up to 20 pages each, with a page-linked change list and a 10-minute handoff. Decline unsupported scans. Budget 30 minutes total. State in writing that this is a second look, and that the contractor must check the original documents and stays responsible for the bid. One missed form can cost far more than $35, so do not sell this until an estimator has checked your results.

**Next sale** · Offer a prepaid $120 pack of four comparable reviews. Five packs would bill $600 once. Track minutes per pair before offering larger documents.

**Decision rule** · Run five timed comparisons with estimators. Require zero missed critical changes in the labelled pilot set before charging. Seek two paid reviews and one repeat order. Stop if buyers need legal sign-off.

All prices are USD experiments. The examples show gross billings before costs and team time. No sales are assumed.

**Portfolio artifact** · A screen recording that jumps from a detected change to the exact supporting page, plus an error analysis for reordered text.
