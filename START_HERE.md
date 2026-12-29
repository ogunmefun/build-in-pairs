# One team, twelve weeks, one product

[Choose a project](README.md) · [Launch plan](LAUNCH.md) · [Working agreement](CONTRIBUTING.md)

For a small client job, use [the first-client plan](FIRST_CLIENT.md) before committing to a semester. Every project has [starter data with expected results](samples/README.md) and its own CSV task board.

## First meeting · 45 minutes

This is planned for seven people. Read [who does what](TEAM_ROLES.md) before you go.

1. **10 minutes** · Each member names one potential user, a skill they want to practice and their weekly availability. Pick the idea with the best combination of buyer access and technical interest.
2. **10 minutes** · Pick [a seat for each person](TEAM_ROLES.md#pick-your-seat), then give tracks A, B, C and D one owner each. The other three test, make content and keep things organized. Fill in the [one-page team agreement](TEAM_MONEY.md#the-one-page-agreement) for money, hours and what happens if someone leaves.
3. **15 minutes** · Create a separate code repository. Download that project's CSV board, open it in a spreadsheet and copy the first four rows, one per track, into [issues](.github/ISSUE_TEMPLATE/feature.md). The board lists owners and rotating reviewers. Split each package into smaller pull requests.
4. **10 minutes** · Run through the fictional example by hand. Agree on the data passed between tracks, how missing information appears and one result that must never happen. Book the first demo.

## Weekly rhythm

Each person budgets 4–5 hours building, 1 hour reviewing and testing, and 1–2 hours interviewing, demonstrating or supporting users. Rotate who leads the public demo. Keep a visible list of dependencies and integrate every week.

| Week | Team deliverable | Evidence to collect |
|---|---|---|
| 1 | Shared contract and one prototype per track | Twelve possible contacts and an example each owner can reproduce |
| 2 | One path across all four components | A recorded demo, five interview attempts with outcomes and a go or stop decision |
| 3 | Additional inputs and explicit error states | A fresh case written by another member for each track |
| 4 | Integrated workflow with visible evidence | One unaided user session and the biggest source of confusion |
| 5 | Public sample page and proposed price | A phone check, a clean installation and first reactions to the offer |
| 6 | Harder edge cases and a recovery path | A direct outreach round and a failure log |
| 7 | Performance and accessibility work | A community demo and before/after measurements on the same device |
| 8 | Pilot-ready build | A privacy check, agreed acceptance criteria and written offers |
| 9 | First supervised pilot or documented rejection | Actual delivery hours, defects and buyer objections |
| 10 | Corrections and repeatable onboarding | A second person reproduces the setup independently |
| 11 | Tagged release and public demonstration | Reproducible results, public example and support instructions |
| 12 | Repeat sale attempt and retrospective | Net receipts, hours, a portfolio entry for each person and a continue, change or stop decision |

Do not charge for work that fails the project's quality checks. If you finish early, compare against the customer's current process on unfamiliar examples and improve the weakest measured result.

## Example handoff · Front Door Check

A sends a labeled test, B checks whether it arrived, C keeps the history and D writes the message to the owner. C and D can use the record below while A and B build their parts. Other teams should write a similar example from [their sample data](samples/README.md).

Run [the practice shops](samples/README.md#front-door-check) and test the one called `lost`. This is the first record every track owner should agree on.

```json
{
  "testId": "TEST-0042",
  "shop": "lost",
  "sentAt": "2030-05-10T09:00:00Z",
  "customerSaw": "thanks",
  "copiesReceived": 0,
  "status": "missing",
  "ownerMessage": "Customers see a thank-you, but nothing reached your inbox."
}
```

Allowed statuses are arrived, duplicate, missing, error and unknown. If the test was blocked, use unknown and leave `copiesReceived` empty. Never turn “we couldn't check” into “it's broken.”

## First customer meeting · Front Door Check example

1. “When did you last send yourself a message through your own website?”
2. “Could you show me what happens when a new customer writes to you?”
3. “How would you find out if those messages stopped arriving?”
4. “Would you approve one labeled test next week?”

Do not ask for confidential files. Record whether someone **uses it again** and whether they accept a specific paid pilot. A compliment alone is weak evidence.

## Stop or continue

If the tool gets the answer wrong, fix that first. If users distrust a correct result, improve the evidence display. If nobody returns after two rounds, revisit the customer and problem before adding features.
