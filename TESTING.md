[All projects](README.md) · [Starter data](samples/README.md)

# What we tested

Last full pass: **December 29, 2026**. This covers the guide, its sample data and the two practice sites. The 7 products don't exist yet. Building one is your job.

## Run the checks yourself

Click **Code**, then **Download ZIP** on the main page, unzip it and open a terminal in that folder. You need Python 3 and nothing else.

```
python tools/check_guide.py
```

If `python` isn't found, try `python3` on a Mac or `py` on Windows. Expect **14 of 14 checks passed**. The script never goes online.

## Results

| What we checked | How | Result |
|---|---|---|
| Links between pages and headings | Script | All work |
| Task boards against project briefs | Script | All 7 match, with 16 tasks each and nobody reviewing their own work |
| Ratings | Script | Every average is right and matches the scorecard and README |
| Sample answers | Script reworks the calculations and rules for all 7 projects and the first client job | All match the published answers |
| Practice shops | Real browser at phone width, using the keyboard to send | All four shops behaved as described |
| App Rescue practice app | Real browser at phone width, using the keyboard | All four planted problems show in the broken version and none in the fixed one |
| Practice app pages | axe-core 4.14.1 | No problems found on the menu or result pages |
| Practice shop pages | axe-core 4.14.1 | No problems found on the menu, form or inbox |
| Clinic sample page (unchanged since that test) | axe-core 4.14.1 | Found exactly the three planted problems a tool should catch |
| The checking script itself | Broke six things on purpose, such as a date, a link and a rating | Caught all six |
| Outside links and key facts | Reopened 33 of the outside pages, including prices, tax, visa and hosting rules | Facts still matched, and one brief was updated |
| New research on income, AI tools and Maryland rules | Opened each page before citing it | Income claims are labeled as self-reported. Reddit could not be opened, so it isn't used |

Paper Ramp's clinic page needs axe-core and a person. For its documents, the script only checks the sorting rule.

## What changed in this pass

- **The bar is now 8.0.** Ten projects came out and three joined. The [scorecard](SCORECARD.md#what-we-cut-and-why) says why.
- **Every example** that used a removed project now uses one that's still here.
- **The first $500 client plan** stands on its own, with its own practice data.
- **The checking script** gained tests for the new projects and lost the ones for removed projects, which is why it went from 18 checks to 14.

## What nobody has tested

- No business owner, reader or older adult has been interviewed. Prices and ratings are informed guesses.
- Nobody has read the county's own copy of the Board Ready rule. We found summaries only.
- No lawyer or accountant has read the equal-shares page or the one-page agreement.
- Nobody phoned the Bowie and Towson groups. Confirm dates, prices and guest rules before you go.
- The practice shops and the practice app ran on Linux with Python 3.11, 3.12 and 3.13. Windows and Mac should work but were not tried.
- The legal, tax and visa notes are a checklist, not advice.

Found something wrong? Open an issue with the page, what you expected and what you saw.
