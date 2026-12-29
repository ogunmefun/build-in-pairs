# Your first two weeks

[Choose a different project](README.md) if you have stronger access to a different customer. This plan uses MarginWatch. The goal is a small working application and evidence of individual contributions.

## First meeting · 30 minutes

- Each partner names one person who could evaluate the demo, one skill they want to practice and the time they can commit.
- Pick one project. Agree on ownership, credit, expenses and how you would divide revenue before taking money.
- Create a separate code repository. Give both contributors their own commits and pull requests.
- Open the tickets below using [the issue template](.github/ISSUE_TEMPLATE/feature.md). Agree on the shared data contract before splitting up.

## Shared example

Use [the earlier invoice](samples/marginwatch/before.csv) and [the later invoice](samples/marginwatch/after.csv). Both use USD. A row gives the **total volume or mass in one case**, plus the price of that case. Treat the item ID as stable only within a supplier.

The first contract both partners should agree on is this comparison record. Decimal strings avoid premature rounding.

```json
{
  "supplier": "North",
  "sku": "OIL-01",
  "status": "increase",
  "basis": "L",
  "before": "3.000",
  "after": "3.625",
  "percent": "20.83",
  "sourceRows": [2, 2]
}
```

Row numbers include the header as row 1. Required statuses are increase, decrease, unchanged, new, missing and needs_review. Records without a valid comparison must have null prices or percent where unknown.

## Sprint board

| Days | Partner A | Partner B | Shared acceptance |
|---|---|---|---|
| 1–2 | Write the CSV reader and column validation | Build a comparison table using the example record | Both agree on statuses, precision and line numbers |
| 3–4 | Normalize grams and kilograms, litres and millilitres | Build file selection, validation messages and source details | Both sample files load locally |
| 5–6 | Join by supplier and SKU, flag duplicate keys | Add keyboard-accessible filtering, sorting and review flags | An unmatched product never appears as a saving |
| 7 | Review B’s interface and keyboard flow | Review A’s arithmetic and error handling | Run the [six published examples](samples/README.md) together |
| 8–9 | Add a test suite with unfamiliar units and malformed rows | Create a printable summary and a narrow-screen layout | No confidential data leaves the device |
| 10–11 | Try a clean install on another machine | Lead a five-minute usability session | Record errors, completion time and confusion |
| 12–14 | Fix the most serious defect and write a design note | Record the demo and write the customer experiment | Tag a version, publish limitations and decide whether to continue |

Swap roles if that better fits your goals. Each partner should own at least one user-facing behavior and one automated check.

## What to ask a potential buyer

1. “When did you last discover a supplier price increase? How did you find it?”
2. “Could you show us how you compare two fictional invoices using your current process?”
3. “Which result would you double-check before acting on it?”
4. “Would you try this next week with a redacted example on your own device?”

Do not ask for confidential files. Record whether someone **uses it again** and whether they accept a specific paid pilot. A compliment alone is weak evidence.

## Stop or continue

If the tool gets the arithmetic wrong, fix that first. If users distrust a correct result, improve the evidence display. If nobody returns after two rounds, revisit the customer and problem before adding features.
