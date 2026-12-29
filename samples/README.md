# Starter data and expected results

All examples here are fictional. Use these as shared acceptance checks, then have each teammate write a fresh case the others haven’t seen. These are the answers your app should give.

Want proof that the numbers are right? Run `python tools/check_guide.py` from the main folder. It needs only Python and reworks the calculated answers below.

## First client

For the [$500 client plan](../FIRST_CLIENT.md), build a fictional photographer's page from [the services](first-client/services.csv). Show P1, P2 and P3. Hide P4 because it is no longer offered. Hold P5 back because it has no price, and ask the owner.

Then replay [the date requests](first-client/requests.csv) against [the unavailable dates](first-client/unavailable.csv).

| Request | Expected result |
|---|---|
| R1 | sent to the owner |
| R2 | ignored · same tap as R1, so the owner gets one request |
| R3 | not sent · that date is booked, offer another |
| R4 | not sent · that package is no longer offered |
| R5 | sent to the owner |

“Sent” means requested, not booked. The owner still confirms.

## Paper Ramp

Review [the clinic page](paper-ramp/clinic.html). We ran axe-core 4.14.1 on it in Chromium.

| Problem | Found by |
|---|---|
| Opening hours in pale gray, contrast about 2.8 to 1 against a 4.5 to 1 minimum | tool |
| Picture with no text description | tool |
| Page blocks zooming | tool |
| Link that only says “click here” | person |
| Parking details in 11-pixel type | person |
| Phone box whose only label disappears as you type | person |

The address line passes at about 7 to 1 and must not be flagged. A clean tool result would not have meant a usable page.

Then sort [the documents](paper-ramp/documents.csv). “Scan” means the page is only a picture of text.

| Document | Expected result |
|---|---|
| D1 | fix · turn the form into a page people can fill in |
| D2 | leave alone · nobody uses it now, so ask the client before moving it |
| D3 | rebuild · it's a scan, so type it again and have the client check every price |
| D4 | fix · check headings, reading order and contrast |
| D5 | ask · nobody knows if it's still used |

## App Rescue

Start [the practice app](app-rescue/practice_app.py) with `python samples/app-rescue/practice_app.py`, then open http://127.0.0.1:8015/ in your browser. It runs on your computer alone. The sign-in is pretend and the key is fake.

| Step, signed in as Ana | Broken version | Fixed version |
|---|---|---|
| Open Ana's booking | shown | shown |
| Open Ben's booking | **shown** | not found |
| Open the staff page | **shown** | staff only |
| Open a booking that doesn't exist | **error page with a key on it** | not found |
| Send request K1 twice | **2 stored** | 1 stored |

Both versions ask a visitor with no sign-in to sign in. That part works, so don't report it. The stored requests are at `/requests.json`.

## Board Ready

Today is May 10, 2030. Contracts must be on the portal and emailed within 30 days of being signed or changed. Check [the contracts](board-ready/contracts.csv).

| Contract | Expected result |
|---|---|
| V1 | done |
| V2 | **late** · the email was due May 5 |
| V3 | email due by May 28 |
| V4 | emailed in time, but missing from the portal |
| V5 | not shared · it's still a draft |
| V6 | ask a person · the date is missing |

Then try [the four visitors](board-ready/visitors.csv). A current owner gets in. A former owner and someone with no sign-in don't. For a renter, the software asks the board and never decides by itself.

## Front Door Check

Start [the practice shops](front-door-check/practice_shop.py) with `python samples/front-door-check/practice_shop.py`, then open http://127.0.0.1:8014/ in your browser. If `python` isn't found, try `python3` on a Mac or `py` on Windows. It needs only Python, runs on your computer alone and never sends real email. Your code can read the same inbox at `/inbox.json`.

| Shop | What the customer sees | What reaches the inbox | Result for the owner |
|---|---|---|---|
| works | Thanks | 1 message | reachable |
| lost | Thanks | nothing | **broken, and nobody would know** |
| error | Something went wrong | nothing | broken |
| twice | Thanks | 2 messages | reachable, with a duplicate to fix |

Replay [the check history](front-door-check/runs.csv). Alert after two missing results in a row. Expect one alert at run 5 and one recovery message at run 7. Run 2 is a single blip and sends nothing.

Read [the reply log](front-door-check/replies.csv) as of May 10, 2030 at 09:00 UTC. A person answered two of four inquiries, after 40 minutes and 24 hours. Q3 has waited 66 hours. Q4 got only an automatic reply, so it still counts as unanswered. Say “2 of 4 answered”. An average reply time alone would hide the two that nobody answered.

## Ballpark

Apply [the rules](ballpark/rules.csv) to [the past jobs](ballpark/past_jobs.csv). Add the base to size times rate, multiply if steep, then apply the $100 minimum. Take 15% either side. Round the low end down and the high end up to the next $5. The low end never goes under the minimum.

| Job | Calculated price | Range shown | Actual price | Result |
|---|---|---|---|---|
| J1 | $150 | $125–175 | $155 | inside |
| J2 | $210 | $175–245 | $235 | inside |
| J3 | $100 | $100–115 | $100 | inside |
| J4 | $216 | $180–250 | $290 | **missed** · ask the owner why |
| J5 | none | needs a visit | $700 | larger than the tested sizes |

Report “3 of 4 priced jobs were inside the range, and 1 was not priced”. Four jobs are far too few to promise accuracy.

## Town Passport

The event runs from 10:00 to 18:00. Check [the scans](town-passport/checkins.csv) against [the shop codes](town-passport/shops.csv).

| Check-in | Expected result |
|---|---|
| C1 | stamp for Fern Books |
| C2 | no second stamp · already visited |
| C3 | refused · that code belongs to a different shop |
| C4 | stamp for Mill Bakery |
| C5 | stamp for Oak Toys · P1 is finished and gets one prize entry |
| C6 | held for a person · scanned at 15:00 but received at 18:20 |
| C7 | refused · the event is over |

Each shop has one confirmed visit. P2 has no stamps yet, only one waiting for review.

## The Local Five

Build the May 9, 2030 issue from [the items](local-five/items.csv).

| Items | Expected result |
|---|---|
| I1 and I2 | one listing with both source links |
| I8 | ready |
| I5 | ready, in a separate box labeled “Sponsored” |
| I4 | held · no source |
| I6 and I7 | held · the choir and the hall give different start times |
| I3 | dropped · already happened |

The issue has two items and one sponsor. Short is fine. Making something up to reach five is not.

[Back to the projects](../README.md)
