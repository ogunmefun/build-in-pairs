[All projects](../README.md) / 01

# MarginWatch · Catch a quiet price increase

A restaurant owner sees a case price fall from $60 to $58. The supplier also shrank the case from 20 litres to 16. **Each litre now costs 20.83% more.** At 80 litres a month, that’s $50 in extra spending if usage stays constant.

## Build the first demo

Load [two invoices](../samples/README.md#marginwatch) in a local browser. Show the biggest unit-price increase first. Expand the row to reveal the source lines, conversion and calculation. Let the owner change estimated monthly usage and print a one-page summary with assumptions visible.

- **Partner A** owns file validation, decimal arithmetic and the supplier-plus-SKU join. Quarantine duplicate keys, zero denominators and incompatible dimensions.
- **Partner B** owns the review screen, estimated spending calculator, accessible filters and local print view. Make every result traceable to both input rows.

Start with USD and four units. Leave OCR and accounting integrations out. A mismatch should prompt review before anyone acts on it.

## Prove it

Meet all six [fixture expectations](../samples/README.md#marginwatch). Shuffle both files and confirm the same comparisons with updated line numbers. Add a duplicate and make sure it cannot silently replace a price. Time a volunteer comparing ten fictional items manually and with the app. Report errors alongside time.

## Test a sale

Offer an independent kitchen a **$49 one-time supplier comparison** on its own device. Ask which flagged item they would discuss with a supplier. Test repeat demand before building subscriptions. If nobody can export usable files, investigate that workflow before adding analytics.

**Portfolio artifact** · A side-by-side arithmetic audit and a test showing that switching unit representations preserves cost.

[Open the two-week sprint](../START_HERE.md)
