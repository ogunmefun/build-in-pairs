# Research and source boundaries

[All projects](README.md)

These references help evaluate the ideas. None establishes willingness to pay. The example files in this repository are original fictional inputs.

## Evidence worth looking at

- **MarginWatch** · [Restaurant365’s item price change analysis](https://docs.restaurant365.com/doc/docs/item-price-change-analysis) is a competitive reference. Ask whether smaller kitchens need a standalone comparison before building a full purchasing platform.
- **Second Chance** · [Gallup’s historical bid advertisement](https://www.gallupnm.gov/DocumentCenter/View/4260/Advertisement-2028-Gallup-Sun?bidId=#page=1) identifies an earlier solicitation that received no bids. This illustrates why a changed bid number matters. Count relevant reissues locally before betting on a subscription.
- **BidShield** · [Gallup’s Amendment No. 1](https://gallupnm.gov/DocumentCenter/View/4271/Amendment-No-1-Formal-Bid-2028?bidId=#page=1) illustrates a deadline change and acknowledgment requirement. See also [FAR 52.214-3](https://www.acquisition.gov/far/52.214-3) for a federal example. Read the applicable solicitation itself before interpreting any requirement.

## Tools you have to beat

Checked December 29, 2026 from vendor pages unless noted. Prices and plans change, so open each link before you pitch. A free alternative does not kill an idea. It means the buyer is paying for setup, judgment or your time.

| Project | Existing option | What it means for your offer |
|---|---|---|
| Release Lens | [oasdiff](https://github.com/oasdiff/oasdiff) is open source and has a GitHub Action. We ran version 1.46.0 on [our sample files](samples/README.md#release-lens) and it flagged the new required region parameter with exit code 1. | The first demo is already solved for free. Sell setup and migration help. |
| Rental Portal | [Innago](https://innago.com/turbotenant-alternatives/) describes itself as 100% free for landlords, with maintenance included. | A monthly fee for tickets alone is a hard sell. |
| Sports League | [LeagueLobster](https://intercom.help/leaguelobster/general-information/pricing) says leagues of up to 25 teams are free with ads. | Sell the setup and rainout work, using whichever tool the league prefers. |
| Event Management | [Eventbrite](https://www.eventbrite.ca/fees) charges nothing for free events and lists mobile check-in as a feature. | Find a reason the club can't use it, or sell door staffing and rehearsal. |
| Job Applications | [Huntr](https://api.huntr.co/pricing) has a free plan that tracks up to 100 jobs. | Local-only privacy is the difference to test. |
| MarginWatch | [MarginEdge](https://www.marginedge.com/pricing) includes price alerts and lists $350 per location per month. | There may be room below it for kitchens that only need price checks. |

## Engineering references

| Project | Starting point | Question to investigate |
|---|---|---|
| BidShield | [Mozilla PDF.js](https://mozilla.github.io/pdf.js/) | Can text be traced back to the correct page after extraction? |
| QueueLab | [SimPy resource examples](https://simpy.readthedocs.io/en/latest/topical_guides/resources.html) | Does a hand-written scheduler match a reference model for simultaneous arrivals? |
| Repair Atlas | [Pagefind indexing guide](https://pagefind.app/docs/running-pagefind/) | Can a local index fit the target device and preserve exact model filtering? |
| Release Lens | [OpenAPI 3.0.3](https://spec.openapis.org/oas/v3.0.3.html) and [oasdiff](https://github.com/oasdiff/oasdiff) | Which cases already have good tooling, and what would a team still pay to simplify? |

## Safe demonstrations

Use the included sample files for public demos. Link to source documents where appropriate. Verify permission before collecting, indexing, publishing or redistributing documents. Keep real invoices, private API specifications and restricted manuals out of public repositories. Avoid automatic network requests when processing private files.
