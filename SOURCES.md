# Research and source boundaries

[All projects](README.md)

These references help evaluate the ideas. None establishes willingness to pay. The example files in this repository are original fictional inputs.

## Evidence worth looking at

- **MarginWatch** · [Restaurant365’s item price change analysis](https://docs.restaurant365.com/doc/docs/item-price-change-analysis) is a competitive reference. Ask whether smaller kitchens need a standalone comparison before building a full purchasing platform.
- **Front Door Check** · Leadferno tested 225 businesses in home, professional and medical services, as [reported by Near Media in June 2024](https://www.nearmedia.co/ep-163-new-research-smb-web-lead-generation-failures-how-to-fix/). Almost 5% of forms failed to deliver the message and 42% of inquiries got no response. Leadferno sells lead-handling software, so treat the numbers as a reason to test locally, not as proof.
- **Older adults and technology** · [AARP's 2026 trends report](https://www.aarp.org/pri/topics/technology/internet-media-devices/2026-technology-trends-older-adults/) says three in five adults aged 50 and over feel technology is not designed with their age in mind, and that 90% owned a smartphone in 2025. It is a survey, not proof that anyone will buy from you.
- **Scam Pause** · Americans aged 60 and over reported more than $7.7 billion in losses in 2025, according to FBI figures [reported by Bitdefender](https://www.bitdefender.com/en-us/blog/hotforsecurity/older-adults-lost-billions-to-scammers-2026), which sells security software. Many losses are never reported, and a checker alone won't fix that.

Income stories, new tools and the team-money rules have their sources beside each claim in [what has worked](WHAT_WORKS.md) and [equal shares](TEAM_MONEY.md).

## Where the borrowed ideas came from

We took the idea, not the code, text, design or name. Check these yourself before quoting any number to a customer.

- **Ballpark** · A [2026 review of Roofle](https://makerstack.co/reviews/roofle-review/) lists its instant roof-quote product at $350 a month plus a $2,000 setup fee. Separately, [an article from a company selling to roofers](https://revin.ai/blog/roofing-instant-quote-first-call) says 78% of homeowners in a 2025 Roofing Contractor survey were more likely to call a contractor who shows pricing online. We have not seen the original survey.
- **Town Passport** · [Proxi's case study](https://www.proxi.co/blog/forks-for-a-day-guthrie-bookshop-case-study) reports that 722 people signed up, 468 checked in and 4,424 check-ins were logged across 23 shops in Guthrie. That was a themed event with a large turnout, and Proxi sells the software. [Foley Main Street](https://www.driftscape.com/case-studies-2025/how-foley-main-street-turned-existing-downtown-programs-into-over-200-verified-check-ins) reported about 240 check-ins across 40 merchants, which may be a more realistic start.
- **The Local Five** · [Starter Story's page on Naptown Scoop](https://www.starterstory.com/businesses/naptown-scoop/revenue) estimates about $200,000 in 2023, three years after it began. The page says its figures come from automated research and may contain mistakes. Most newsletters earn far less.

## Tools you have to beat

Checked December 29, 2026 from vendor pages unless noted. Prices and plans change, so open each link before you pitch. A free alternative does not kill an idea. It means the buyer is paying for setup, judgment or your time.

| Project | Existing option | What it means for your offer |
|---|---|---|
| Sports League | [LeagueLobster](https://intercom.help/leaguelobster/general-information/pricing) says leagues of up to 25 teams are free with ads. | Sell the setup and rainout work, using whichever tool the league prefers. |
| Ballpark | [Calconic](https://www.calconic.com/pricing) has a free calculator plan with 500 views a month, and paid plans from $6 a month. | Sell the pricing interview, the test on past jobs and the setup. |
| Town Passport | [Proxi](https://proxi.co/pricing), Driftscape and [Bandwango](https://www.bandwango.com/industry/downtown-districts) sell digital passports. | Sell a flat price, paper cards and people on the street that day. |
| The Local Five | Social media groups and town calendars are free. [beehiiv](https://www.beehiiv.com/blog/beehiiv-pricing-2026) sends newsletters free for up to 2,500 subscribers. | Use a free sender. The value is choosing, checking and showing up every week. |
| Front Door Check | [CheckView](https://wordpress.org/plugins/checkview/) tests WordPress forms on a schedule, and [Checkly](https://checklyhq.com/pricing.md) includes 1,000 browser checks a month in its free plan. | Sell setup, plain answers and the human-reply check to owners who would never configure these. |
| Show Me Again | [Senior Planet](https://www.aarp.org/advocacy/senior-planet-technology-hotline/) runs a free technology hotline for older adults. | Cover one organization's own app, which a general helpline may not know. |
| Easy Site Check | [axe-core](https://github.com/dequelabs/axe-core) is open source, and its makers say it finds 57% of accessibility issues on average. | Sell the human review, the testing with older users and the plain explanation. |
| Story Keeper | [Storyworth](https://welcome.storyworth.com/storyworth-pricing) starts at $69 for a year of prompts and a printed book. | Sell the in-person conversation and a quick finish. |
| Big Print Calendar | [Golden Carers](https://www.goldencarers.com/activity-redirect/4857) offers a free printable activity calendar. | Sell the conflict check and one entry for print, web and messages. |
| Scam Pause | [Bitdefender Scamio](https://www.bitdefender.com/en-us/consumer/scamio) is a free checker that needs an account. | Keep your checker free and charge venues for the workshop. |
| Automation Studio | [Square](https://squareup.com/us/en/online-store/plans) has a free website builder, and [Square Appointments](https://squareup.com/us/en/appointments/pricing) has a free plan with a booking site. Payment fees apply. | Sell the finished job and the handoff. Use the free tool if it suits the owner. |
| QueueLab | [7shifts](https://www.capterra.com/p/123038/7shifts-Restaurant-Scheduling/pricing/) lists sales forecasting and labor budgeting from $39.99 a month, according to Capterra. | Don't sell scheduling. Sell one clear answer about one rush. |
| Repair Atlas | [Google's notebook tool](https://support.google.com/notebooklm/answer/16269187), known as NotebookLM, answers questions about files you upload. | Sell lookups that work offline, match the exact model and refuse to guess. |
| MarginWatch | [MarginEdge](https://www.marginedge.com/pricing) includes price alerts and lists $350 per location per month. | There may be room below it for kitchens that only need price checks. |

## Engineering references

| Project | Starting point | Question to investigate |
|---|---|---|
| QueueLab | [SimPy resource examples](https://simpy.readthedocs.io/en/latest/topical_guides/resources.html) | Does a hand-written scheduler match a reference model for simultaneous arrivals? |
| Easy Site Check | [W3C guidance on older users](https://www.w3.org/WAI/older-users/developing/) | Which needs can a tool check, and which need a person? |
| Repair Atlas | [Pagefind indexing guide](https://pagefind.app/docs/running-pagefind/) | Can a local index fit the target device and preserve exact model filtering? |

## Safe demonstrations

Use the included sample files for public demos. Link to source documents where appropriate. Verify permission before collecting, indexing, publishing or redistributing documents. Keep real invoices, recordings of real people and restricted manuals out of public repositories. Avoid automatic network requests when processing private files.
