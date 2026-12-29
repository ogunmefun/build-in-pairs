# Open Latch · From missed inquiries to booked work

**Temporary working name** · [Studio Four](README.md) · [First sale](OPEN_LATCH.md) · [Pilot economics](OPEN_LATCH_NUMBERS.md)

Help small home-service businesses find out where inquiries disappear, repair the problem and give customers a useful price range and a way to book. Begin with one Maryland trade in Bowie or Towson. Landscaping is the example here. Cleaning, pressure washing and other independent contractors are alternatives if the team has better introductions.

## A landscaping customer’s journey

1. **Check.** A landscaper gives written permission to test a specific form and inbox. The form says “Thanks” but the owner cannot find the labeled inquiry. Verify delivery with the owner before diagnosing a fault. If nobody can confirm delivery, report it as unverified.
2. **Repair.** With separate approval, correct the routing, repeat the check and document the result. Skip the repair if delivery already works. [Front Door Check](projects/14-front-door-check.md) supplies the practice shops.
3. **Estimate.** A visitor selects a service and yard size. [Ballpark](projects/02-ballpark.md) applies the owner’s approved pricing rules, displays a preliminary range and explains the assumptions. Unusual terrain or missing inputs go to a human for review.
4. **Book.** The visitor requests a consultation through the business’s existing scheduler. Confirm a booking only after the scheduler accepts it. A duplicate click should produce one appointment.
5. **Follow up.** The owner sees the inquiry, estimate and next action in one place. Send reminders only with permission. Stop on cancellation or opt-out. The [website and automation service](FIRST_CLIENT.md) covers the first implementation.
6. **Monitor.** Keep test inquiries out of the sales numbers. Report confirmed deliveries, unresolved inquiries, booked consultations and completed jobs separately. Only the owner can confirm actual job revenue.

## What to charge

Use [one price list](OPEN_LATCH_NUMBERS.md#prices-and-packages) everywhere: $120 for a check, $500 for a fix, $250 for a price range, then $40 or $65 a month. Give each customer one written offer, and never bill twice for the same work.

**Bigger jobs** · Quote a larger website or a complex estimator separately, after you've timed the small version.

**Higher monthly prices** · Wait until three customers have paid to renew and the extra features exist. Then ask those three what more would be worth paying for. Don't quote a price for something you haven't built.

## What monthly income could look like

These come from our [first-year guesses](OPEN_LATCH_NUMBERS.md#a-realistic-first-year), before costs and tax.

| By month 12 | Slow | Middle | Good |
|---|---:|---:|---:|
| Monthly income for the whole team | $74 | $169 | $453 |

**A goal for later** · Fifteen customers at $65 would bring in $975 a month and take about 12.5 hours of work. That's $243.75 each for four people or $139.28 each for seven, before costs. If 40% of customers take a monthly plan, you'd need about 38 customers to get there, and more once some cancel.

## Six-month roadmap

| Month | Deliverable | Decision before expanding |
|---|---|---|
| 1 | Show the fictional broken-form demo. Interview 15 owners in one trade. Offer a paid check. | Record objections and seek one paying buyer. If nobody buys, revisit the offer. |
| 2 | Deliver a scoped repair and a booking integration where needed. | Verify receipt with the owner, measure combined staff hours and ask for a repeat check. |
| 3 | Build one estimator for one service using approved historical jobs. | Review misses with the owner and route unsupported jobs to manual pricing. |
| 4 | Offer the monthly plan to existing buyers. Do the checks and reports by hand. Track support minutes and cancellations. | Require at least one paid renewal before building any software for it. |
| 5 | If customers renewed, put inquiry status, price range and booking status in one small dashboard. If they didn't, spend the month finding out why. | Prove that two fictional companies can't see each other's data, including exports and background tasks, before adding real accounts. |
| 6 | Repeat onboarding with another business and compare delivery costs. | Expand to a second trade only if the first can be served reliably at a positive return. |

## Engineering ownership for 4–7 people

| Owner | Work | Evidence for an interview |
|---|---|---|
| A | Customer sites, mobile experience and reusable design components | Usability walkthrough and accessible booking form |
| B | Backend API, authentication and database | Tests proving each business can access only its own records |
| C | Browser checks and delivery monitoring | A safe simulation of a successful submission with an empty inbox |
| D | Pricing and estimation engine | Versioned rules and a report of misses on historical jobs |
| E | Inquiry management, scheduling and reminders | Duplicate booking and cancellation tests |
| F | Infrastructure, security and reliability | A recovery rehearsal and rollback instructions |
| G | Analytics, reporting and customer acquisition tools | A report that reconciles inquiries with confirmed bookings |

Sign-in, a database and the dashboard wait until month 5. Until then, those owners test, write rules by hand and help with sales.

With four people, A also handles G, B covers F, C covers E and D leads owner interviews. At five, assign E separately. At six, split out F. At seven, split out G. Rotate sales calls and peer reviews. A small client delivery should use only the staff it needs.

## First meeting

Choose one trade, one reachable owner and a demo date. Use the [local guide](LOCAL_CUSTOMERS.md) or [online outreach guide](FIND_ONLINE.md). Ask, “When someone requests a quote on your site, how do you know it arrived?” Show the fictional example first. Never submit a real inquiry, change a website or send reminders without the appropriate permission.

The combined platform is a proposal. The existing practice shops demonstrate the contact-form problem. No paying customers, validated prices or completed live integrations are claimed here.
