[All projects](README.md) · [Starter data](samples/README.md)

# What we tested

Last full pass: **December 29, 2026**. This covers the guide, its sample data and the practice shops. The 14 products don't exist yet. Building one is your job.

## Run the checks yourself

Click **Code**, then **Download ZIP** on the main page, unzip it and open a terminal in that folder. You need Python 3 and nothing else.

```
python tools/check_guide.py
```

If `python` isn't found, try `python3` on a Mac or `py` on Windows. Expect **18 of 18 checks passed**. The script never goes online.

## Results

| What we checked | How | Result |
|---|---|---|
| Links between pages and headings | Script | All work |
| Task boards against project briefs | Script | All 14 match, with 16 tasks each and nobody reviewing their own work |
| Ratings | Script | Every average is right and matches the scorecard and README |
| Sample answers | Script reworks the calculations and rules for 9 projects | All match the published answers |
| Practice shops | Real browser at phone width, using the keyboard to send | All four shops behaved as described |
| Practice shop pages | axe-core 4.14.1 | No problems found on the menu, form or inbox |
| Clinic sample page | axe-core 4.14.1 | Found exactly the three planted problems a tool should catch |
| The checking script itself | Broke six things on purpose, such as a price, a link and a rating | Caught all six |
| Outside links and key facts | Reopened 33 of the outside pages, including prices, tax, visa and hosting rules | Facts still matched, and one brief was updated |
| New research on income, AI tools and Maryland rules | Opened each page before citing it | Income claims are labeled as self-reported. Reddit could not be opened, so it isn't used |

Four samples need a person or your own code to judge: Repair Atlas, Scam Pause, Show Me Again and Story Keeper. For those, the script only checks that the sample data is complete. Easy Site Check needs axe-core and a person.

## What we fixed in this pass

- **Automation Studio** was the only project with no starter data, first demo or test. It has all three now.
- **The practice shops** showed the inbox as raw code and had no way back. They now have readable pages, links and a clear message if the shop is already running.
- **Three projects** had no competing tool listed. Automation Studio, QueueLab and Repair Atlas now do.
- **Story Keeper** left out that its main competitor can already record stories by phone.
- **Small leftovers** from the earlier two-person edition were corrected, and older briefs now use the same top links as the new ones.
- **Three gaps in the plan** were filled: [what has worked for others](WHAT_WORKS.md), [a weekly outreach routine](LOCAL_CUSTOMERS.md#how-outreach-works-with-four-people) and [equal shares for four people](TEAM_MONEY.md).
- **Automation Studio's** claim about fast money was toned down after we found a founder who struggled to sell plain websites.
- **The Bowie Senior Center** entry now has a phone number.

## What nobody has tested

- No business owner, reader or older adult has been interviewed. Prices and ratings are informed guesses.
- The Claude and Codex steps match the official guides, but nobody has clicked through them on a brand-new account.
- No lawyer or accountant has read the equal-shares page or the one-page agreement.
- Nobody phoned the Bowie and Towson groups. Confirm dates, prices and guest rules before you go.
- The practice shops ran on Linux with Python 3.11, 3.12 and 3.13. Windows and Mac should work but were not tried.
- The legal, tax and visa notes are a checklist, not advice.

Found something wrong? Open an issue with the page, what you expected and what you saw.
