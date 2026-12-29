[All projects](../README.md) · [Team schedule](../START_HERE.md) · [CSV task board](../boards/05-repair-atlas.csv)

# Repair Atlas · Search the right manual offline

> **Rating 6.2/10** · Money 5 · Real use 6 · Finishable 7 · Success 5 · Edge 6 · Résumé 8
>
> A strong balance of useful, buildable and impressive, and the closest to a searchable document library. [Compare all 14](../SCORECARD.md)

Two nearly identical devices display E7. One needs its calendar view restored, the other needs its labels restored. A confident answer from the wrong manual would waste time.

## Build the first demo

Index [three fictional entries](../samples/README.md#repair-atlas) locally. Filter by exact model and code before ranking text. Show the matching passage and page. Ask for the model when it’s missing. Demonstrate a lookup with the network disconnected.

Start with harmless display settings and original or licensed material. Keep private manuals local. Exclude hazardous repairs, generated procedures and unsupported substitutions.

## Prove it

Check the four published queries. Add a stale manual revision, a mistyped model and a valid code for another model. Measure correct top results, wrong-model results and unanswered queries separately. Record index size and cold search latency on a named device.

## Four-person build plan

Authorized manual pages → versioned offline index → model-scoped lookup → verified source view. Distribute a small fictional pack for the public demo.

Keep the same owner letter throughout. Each package includes tests, documentation and a teammate review. Run the customer experiment alongside development, starting in week one.

### Weeks 1–2 · Working demo

- [ ] **5-A1 · Content tooling** — Parse model, page and code from the sample manual.
- [ ] **5-B1 · Search engine** — Implement exact model and code filtering.
- [ ] **5-C1 · Field interface** — Build a mobile lookup with visible model and page.
- [ ] **5-D1 · Offline delivery** — Bundle the fictional manual for local use.

### Weeks 3–5 · Core engineering

- [ ] **5-A2 · Content tooling** — Build a local pack compiler with revision IDs and permission records.
- [ ] **5-B2 · Search engine** — Add ranked keyword lookup within the selected model only.
- [ ] **5-C2 · Field interface** — Add a quick model switch, large controls and an offline status view.
- [ ] **5-D2 · Offline delivery** — Implement a storage budget and version check before installing updates.

### Weeks 6–8 · Integration and field trials

- [ ] **5-A3 · Content tooling** — Flag conflicting codes and incomplete metadata before publishing a pack.
- [ ] **5-B3 · Search engine** — Handle ambiguous suffixes, stale editions and absent codes explicitly.
- [ ] **5-C3 · Field interface** — Implement local source navigation and an accessible ambiguity prompt.
- [ ] **5-D3 · Offline delivery** — Stage replacements atomically and keep the last authorized version on interruption.

### Weeks 9–12 · Release and paid pilot

- [ ] **5-A4 · Content tooling** — Rebuild two revisions and confirm source page references survive.
- [ ] **5-B4 · Search engine** — Measure wrong-model hits and unanswered queries across 50 labelled searches.
- [ ] **5-C4 · Field interface** — Observe five timed lookups in airplane mode with a cold start.
- [ ] **5-D4 · Offline delivery** — Test interrupted installation, pack removal and offline restart for stale data.

## Getting the first customers

**Who to approach** · Repair shops or training labs with permission to use internal material and recurring lookup problems. Begin with harmless interface documentation.

**Public launch** · Release a fictional offline pack and record a phone switching to airplane mode before a lookup. Give a training instructor a QR link to the demo and offer a timed lookup challenge at a repair meetup. Publish only aggregate timings with permission.

**First message** · “Do similar model numbers slow down your trainees? Try these two E7 lookups offline. If that helps, which documents do you have permission to index?”

**First paid delivery** · $99 to install one authorized collection of up to 30 clean pages on one device, verify five queries and train one operator. Limit setup to two staff hours.

**Next sale** · Offer $49 per small revision pack with a change log and verification. Six setups plus four updates would bill $790 once. Quote cleanup separately for unstructured material.

**Decision rule** · Ask three shops to try five searches each. Require zero wrong-model answers and an offline restart before selling. Seek one paid install and a scheduled update. Stop if permission or revision control is unclear.

All prices are USD experiments. The examples show gross billings before costs and team time. No sales are assumed.

**Portfolio artifact** · An offline demo showing correct retrieval, an ambiguity prompt and a deliberate refusal to substitute another model.

[Launch checklist](../LAUNCH.md) · [Portfolio guide](../PORTFOLIO.md)
