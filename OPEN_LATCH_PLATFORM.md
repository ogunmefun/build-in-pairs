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

Start with the [existing pilot menu](OPEN_LATCH_NUMBERS.md). It tests a $120 check, a $500 page and a $250 estimator, with optional $40 or $65 monthly service. The following alternatives are experiments for different scopes. Pick one written offer per customer and avoid billing twice for overlapping work.

| Alternative one-time offer | Price to test | Scope boundary |
|---|---:|---|
| Introductory audit | $99 | One contact path and a written finding |
| Repair and optimization | $250–750 | One agreed fault, retest and handoff |
| Complete website | $750–2,000 | Agreed pages, mobile layout, launch and booking integration |
| Custom estimator | $500–1,500 | Owner-specific rules, historical comparisons and exception handling |

| Proposed monthly tier | Per business | What would justify it |
|---|---:|---|
| Monitoring | $49 | Scheduled checks, alerts and a monthly report |
| Booking | $99 | Monitoring plus scheduling and approved follow-ups |
| Complete | $199 | Booking plus estimator maintenance, inquiry dashboard and conversion reports |

Set support limits and pass-through messaging costs in writing. Offer the higher tier only when a buyer needs the extra work and the team can deliver it.

## Subscription scenarios

| Active customers all paying $199 | Monthly gross | Annualized gross |
|---:|---:|---:|
| 5 | $995 | $11,940 |
| 15 | $2,985 | $35,820 |
| 30 | $5,970 | $71,640 |
| 50 | $9,950 | $119,400 |

These figures assume the same customers pay for 12 months. They exclude acquisition time, cancellations, hosting, support, fees, taxes and team compensation. A mixed example is more useful for planning. Ten monitoring accounts, four booking accounts and one complete account generate **$1,085/month**, compared with $2,985 if all 15 bought the highest tier. At seven equal shares that mixed total is $155 each before expenses. Use [team money](TEAM_MONEY.md) to agree on actual distributions.

## Six-month roadmap

| Month | Deliverable | Decision before expanding |
|---|---|---|
| 1 | Show the fictional broken-form demo. Interview 15 owners in one trade. Offer a paid check. | Record objections and seek one paying buyer. If nobody buys, revisit the offer. |
| 2 | Deliver a scoped repair and a booking integration where needed. | Verify receipt with the owner, measure combined staff hours and ask for a repeat check. |
| 3 | Build one estimator for one service using approved historical jobs. | Review misses with the owner and route unsupported jobs to manual pricing. |
| 4 | Combine inquiry status, estimated range and booking status in a small dashboard. | Demonstrate isolation between two fictional companies, including exports and background tasks, before adding real accounts. |
| 5 | Offer a recurring service to existing buyers. Track support minutes and cancellations. | Require a paid renewal before investing in subscription automation. |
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

With four people, A also handles G, B covers F, C covers E and D leads owner interviews. At five, assign E separately. At six, split out F. At seven, split out G. Rotate sales calls and peer reviews. A small client delivery should use only the staff it needs.

## First meeting

Choose one trade, one reachable owner and a demo date. Use the [local guide](LOCAL_CUSTOMERS.md) or [online outreach guide](FIND_ONLINE.md). Ask, “When someone requests a quote on your site, how do you know it arrived?” Show the fictional example first. Never submit a real inquiry, change a website or send reminders without the appropriate permission.

The combined platform is a proposal. The existing practice shops demonstrate the contact-form problem. No paying customers, validated prices or completed live integrations are claimed here.
