[All projects](../README.md) · [Team schedule](../START_HERE.md) · [CSV task board](../boards/01-marginwatch.csv)

# MarginWatch · Catch a quiet price increase

> **Rating 5.8/10** · Money 5 · Real use 5 · Finishable 8 · Success 5 · Edge 5 · Résumé 7
>
> Easy to explain and simple to finish. Lives or dies on whether suppliers export clean files. [Compare all 14](../SCORECARD.md)

A restaurant owner sees a case price fall from $60 to $58. The supplier also shrank the case from 20 litres to 16. **Each litre now costs 20.83% more.** At 80 litres a month, that’s $50 in extra spending if usage stays constant.

## Build the first demo

Load [two invoices](../samples/README.md#marginwatch) in a local browser. Show the biggest unit-price increase first. Expand the row to reveal the source lines, conversion and calculation. Let the owner change estimated monthly usage and print a one-page summary with assumptions visible.

Start with USD and four units. Leave OCR and accounting integrations out. A mismatch should prompt review before anyone acts on it.

## Prove it

Meet all six [fixture expectations](../samples/README.md#marginwatch). Shuffle both files and confirm the same comparisons with updated line numbers. Add a duplicate and make sure it cannot silently replace a price. Time a volunteer comparing ten fictional items manually and with the app. Report errors alongside time.

## Four-person build plan

CSV import, used locally → validated case quantities → supplier-scoped comparison → printable spending report. Preserve file and line references throughout.

Keep the same owner letter throughout. Each package includes tests, documentation and a teammate review. Run the customer experiment alongside development, starting in week one.

### Weeks 1–2 · Working demo

- [ ] **1-A1 · Imports** — Read the two sample CSVs and identify bad rows.
- [ ] **1-B1 · Pricing engine** — Calculate the six sample outcomes using decimal arithmetic.
- [ ] **1-C1 · Buyer workspace** — Build a sortable comparison with expandable source rows.
- [ ] **1-D1 · Reporting and privacy** — Calculate the $50 monthly example from editable usage.

### Weeks 3–5 · Core engineering

- [ ] **1-A2 · Imports** — Map two different supplier column layouts with saved local presets.
- [ ] **1-B2 · Pricing engine** — Add pack counts and unit conversions with explicit dimensional checks.
- [ ] **1-C2 · Buyer workspace** — Create a mapping preview and a queue for unresolved items.
- [ ] **1-D2 · Reporting and privacy** — Produce a printable cost waterfall with excluded items identified.

### Weeks 6–8 · Integration and field trials

- [ ] **1-A3 · Imports** — Reject duplicate keys and ambiguous decimal formats with row-level diagnostics.
- [ ] **1-B3 · Pricing engine** — Build a three-period price history that separates package and price changes.
- [ ] **1-C3 · Buyer workspace** — Support keyboard review, undo and narrow screens.
- [ ] **1-D3 · Reporting and privacy** — Add a redacted share view and clear-session control.

### Weeks 9–12 · Release and paid pilot

- [ ] **1-A4 · Imports** — Replay ten messy exports and document each accepted or rejected row.
- [ ] **1-B4 · Pricing engine** — Prove equivalent quantities compare equally and zero or unknown amounts never imply savings.
- [ ] **1-C4 · Buyer workspace** — Observe three unaided comparisons and fix the largest source of errors.
- [ ] **1-D4 · Reporting and privacy** — Check local data removal and verify the printed totals against a hand audit.

## Getting the first customers

**Who to approach** · Independent restaurant owners who receive spreadsheet exports from the same supplier every week. Ask a bookkeeper who serves kitchens for an introduction.

**Public launch** · Publish a sample-only calculator titled “Which case is cheaper?” Let visitors guess before revealing the unit price. Share a 30-second screen recording in a local food-business group with permission. Invite a restaurant bookkeeper to host a comparison clinic.

**First message** · “Could you spot the price increase when a $60 case drops to $58? I can show you the calculation in two minutes. Can your supplier export quantities and prices?”

**First paid delivery** · $49 for a guided comparison of two exports from one supplier, up to 50 matched items and a printable discrepancy report. Run on the buyer’s device. Cap staff time at 60 minutes.

**Next sale** · Test $39 per location per month for self-service comparisons and one monthly check-in. Ten locations would bill $390/month. If every export needs manual remapping, sell setup separately or stop.

**Decision rule** · Try five demos with export-ready kitchens. Continue if two buy the first comparison and one requests another after the next delivery. Track confirmed changes separately from estimated savings.

All prices are USD experiments. The examples show gross billings before costs and team time. No sales are assumed.

**Portfolio artifact** · A side-by-side arithmetic audit and a test showing that switching unit representations preserves cost.

[Launch checklist](../LAUNCH.md) · [Portfolio guide](../PORTFOLIO.md)
