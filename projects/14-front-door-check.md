[All projects](../README.md) · [Team schedule](../START_HERE.md) · [CSV task board](../boards/14-front-door-check.csv)

# Front Door Check · Can a new customer actually reach you?

> **Rating 8.0/10** · Money 8 · Real use 8 · Finishable 9 · Success 8 · Edge 6 · Résumé 9
>
> Owners lose customers without knowing it, and you can prove it in two minutes. Form-testing tools exist, but few owners will set one up. [Compare all 7](../SCORECARD.md)

A customer fills in a shop's contact form and sees “Thanks! We'll be in touch.” The message never arrives. The owner thinks it was a slow week. The customer thinks the owner is rude. Test the ways a customer reaches a business, on a schedule, and tell the owner in plain English when one stops working.

## Check this first

In a [2024 vendor study of 225 businesses](../SOURCES.md#evidence-worth-looking-at), almost 5% of contact forms were broken and 42% of inquiries got no response at all. That second number is the bigger opportunity.

Tools already exist. [CheckView](../SOURCES.md#tools-you-have-to-beat) tests WordPress forms, and Checkly runs browser checks for developers. Your gap to test is **the owner who will never set those up**, plus the part a form tester leaves out: did a person ever answer? Use an existing runner if it saves time. The customer is paying for the answer, not your code.

## Build the first demo

Run [the practice shops](../samples/README.md#front-door-check) on your own computer. Submit one labeled test message to each, then look in the inbox. The first shop works. The second says thanks and loses the message. Show both side by side with one sentence each: “Customers can reach you” and “Customers think they reached you, but nothing arrived.”

## Prove it

Match all four practice shops. Then replay the check history: one failed run sends no alert, two in a row send exactly one, and a recovery sends one all-clear. An automatic reply must not count as a person answering. Run the check 100 times against the working shop and report every false alarm.

## Getting the first customers

**Who to approach** · Businesses where one missed inquiry costs real money: roofers, dentists, wedding photographers, movers and music teachers. **Find them online** with Google Maps and the [ad libraries](../FIND_ONLINE.md#ten-ways-to-find-people), since a business paying for clicks has the most to lose. Message owners somebody on the team knows first.

**Public launch** · Record the two practice shops side by side. Both say thanks, and only one tells the truth. Post the clip on LinkedIn, Instagram and local business groups that allow it. Offer local owners a free two-minute look at what anyone can see: opening hours, a phone number that works when tapped and links that open.

**First message** · “When did you last send yourself a message through your own website? With your OK, we'll send one labeled test and tell you whether it arrived. It takes two minutes.”

**First paid delivery** · $120 to check the contact form, booking link, phone number and opening hours, fix the listing details the owner can change on the spot, and set up a weekly check. Cap the work at four staff hours.

**Next sale** · Test $40 a month for weekly checks, one alert contact and a one-page monthly report, capped at 30 minutes per customer. Ten customers would bill $400 a month for about five hours of work. Quote larger repairs separately, using the [first-client plan](../FIRST_CLIENT.md).

**Realistic first year** · See [what this could earn, and what each person puts in](../REALISTIC_NUMBERS.md).

**Decision rule** · Ask 15 owners for permission to run one test. Continue if three buy the first check and two are still paying in the third month. Stop if your false alarms outnumber real problems, because owners will ignore you by week two.

All prices are USD experiments, before costs and team time. No sales are assumed.

**A useful extra** · Add an [AI answer check](../WHAT_WORKS.md#the-new-service-wed-add-an-ai-answer-check) to the first visit. Ask Google Maps and ChatGPT five customer questions, then compare the answers with facts the owner confirmed. Test $40 for the check and a list of fixes. Never promise that an AI answer will change.

## Rules you don't bend

- Test only a business that agreed in writing. A fake inquiry wastes someone's morning.
- Label every message as a test and agree on how often you send one.
- Never pay, never leave a booking in place and never try to get around a CAPTCHA. Ask the owner for a test route, or report that part as not checked.
- Don't collect real customer messages. Match your own test ID and ignore everything else.

## Four-track roadmap

Owner's written permission → labeled test inquiry → arrival check → human-reply check → one plain message. The software never guesses why something broke.

### Weeks 1–2 · Demo

- [ ] **14-A1 · Browser checks** — Submit a labeled test to all four practice shops.
- [ ] **14-B1 · Arrival and replies** — Match each test message to the inbox by its unique ID.
- [ ] **14-C1 · Alerts and history** — Save each result with its time and evidence.
- [ ] **14-D1 · Owner report and sales** — Write the two-sentence result an owner would understand.

### Weeks 3–5 · Core build

- [ ] **14-A2 · Browser checks** — Describe a new form with settings instead of new code.
- [ ] **14-B2 · Arrival and replies** — Tell automatic replies apart from human ones.
- [ ] **14-C2 · Alerts and history** — Send one alert after two failures in a row.
- [ ] **14-D2 · Owner report and sales** — Draft the permission form and the monthly report.

### Weeks 6–8 · Reliability

- [ ] **14-A3 · Browser checks** — Handle slow pages, changed buttons and blocked tests as unknown.
- [ ] **14-B3 · Arrival and replies** — Report unanswered inquiries without hiding them in an average.
- [ ] **14-C3 · Alerts and history** — Send one recovery message and never repeat an alert.
- [ ] **14-D3 · Owner report and sales** — Run a supervised check for one owner who agreed.

### Weeks 9–12 · Pilot and evidence

- [ ] **14-A4 · Browser checks** — Measure false alarms over 100 runs.
- [ ] **14-B4 · Arrival and replies** — Compare results with an owner's own inbox.
- [ ] **14-C4 · Alerts and history** — Recover after the checker itself has been offline.
- [ ] **14-D4 · Owner report and sales** — Deliver one paid check and time every step.

**Portfolio artifact** · A 30-second recording of the shop that lies, beside the test that caught it and your false-alarm count.

[Launch checklist](../LAUNCH.md) · [Portfolio guide](../PORTFOLIO.md)
