# Build in Pairs

**Six software projects for two developers.** Pick one, ship a working demo, and find out whether a real customer would pay for it.

Each brief gives you a technical problem to solve, a small example with a known answer, work for two contributors, and a way to demonstrate what you built. This repository is a collection of project briefs and starter data. The applications are yours to build.

## Pick a project

| Project | What you’ll show in a demo | Engineering focus | First potential buyer |
|---|---|---|---|
| [01 · MarginWatch](projects/01-marginwatch.md) | A cheaper case of oil that costs **20.83% more per litre** | Data pipelines, unit conversions, financial arithmetic | Independent restaurant |
| [02 · BidShield](projects/02-bidshield.md) | A bid deadline moves and a new form becomes mandatory | PDF parsing, version comparison, evidence tracking | Small contractor |
| [03 · Second Chance](projects/03-second-chance.md) | A failed public tender returns under a different ID | Entity resolution, search, data provenance | Regional supplier |
| [04 · QueueLab](projects/04-queuelab.md) | Replay a lunch rush with one extra staff member | Discrete-event simulation, interactive visualization | Café or service counter |
| [05 · Repair Atlas](projects/05-repair-atlas.md) | The same fault code means different things on two machines | Offline search, ranking, information retrieval | Equipment repair shop |
| [06 · Release Lens](projects/06-release-lens.md) | A harmless-looking API update breaks a client | Developer tools, schema analysis, CI integration | Software agency |

**Our first pick is MarginWatch.** Two people can build the first version independently from the same CSV files, then demonstrate a result a buyer can verify with a calculator. Start with [the two-week plan](START_HERE.md).

If both of you want backend experience, try Release Lens. If you want a visual demo for interviews, pick QueueLab. If you already know a contractor, ask them to walk you through a past bid before choosing between BidShield and Second Chance.

## What to ship

1. A quick start that works from a clean checkout with fictional data.
2. A 60–90 second demo showing the problem, the result and one case where the software refuses to guess.
3. Automated tests for both the happy path and plausible errors. Publish the denominator and the failures.
4. One short decision record per person explaining a trade-off and a rejected alternative.
5. A customer experiment with an honest outcome. A refusal can save weeks of work.

[Working together](CONTRIBUTING.md) · [Portfolio and résumé guide](PORTFOLIO.md) · [Sources and data boundaries](SOURCES.md) · [Starter examples](samples/README.md)

## Keep the first version affordable

Every brief has a local path using an existing computer, open tools and small fixtures. Start without paid APIs, cloud infrastructure, account systems or customer uploads. The prices in the briefs are **offers to test**, with no assumed sales or market validation. Verify tool licences, hosting terms and source permissions before distributing a product.

Use a separate repository for the project you choose. Keep this guide as a reference and your implementation history easy to review.
