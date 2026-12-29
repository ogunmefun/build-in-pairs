[All projects](../README.md) · [Team schedule](../START_HERE.md) · [CSV task board](../boards/01-app-rescue.csv)

# App Rescue · Make the AI-built app safe to launch

> **Rating 8.0/10** · Money 8 · Real use 7 · Finishable 9 · Success 7 · Edge 7 · Résumé 10
>
> Almost anyone can build an app with AI now, and plenty of those apps leak. The skill is real and so is the need. Finding owners who know they need help is the hard part. [Compare all 7](../SCORECARD.md)

Someone built an app over a weekend with an AI tool. It looks great. It also lets any customer open any other customer's booking by changing one number in the address. Check the app, fix what matters and hand it back with notes the owner can understand.

## Where the idea comes from

People already sell this. The founder of [QuickLaunch says](../SOURCES.md#where-the-borrowed-ideas-came-from) fixed-price rescue work brought in more than $120,000 in 2025, mostly through word of mouth. **Our spin** is a small, fixed check for local owners and first-time founders who can't spend thousands, written in plain English, with one test for every bug we fix.

The need shows up in [scans of AI-built apps](../SOURCES.md#evidence-worth-looking-at), though the companies that publish those numbers often sell security tools. Free scanners and freelancers exist too. A scanner can miss that Ana can read Ben's booking, because the page works perfectly.

## Build the first demo

Run [the practice app](../samples/README.md#app-rescue) on your own computer. Signed in as Ana, open Ben's booking in the broken version, then try the same thing in the fixed one. That's the pitch, and it takes 20 seconds.

## Prove it

Find all four planted problems and report none in the fixed version. Write an automated test for each one that fails on the broken app and passes on the fixed app. Then ask a teammate to plant two new problems and see whether your checklist finds them. Publish what you missed.

## Getting the first customers

**Who to approach** · Local founders, clubs, nonprofits and small businesses that built their own booking page, customer portal or internal tool with AI. **Find them online** in founder groups, on LinkedIn and among people posting “I built this with AI.” Message web designers too, because some won't want to touch these apps.

**Public launch** · Post the 20-second practice app clip with the question “Can your customers see each other's bookings?” Share it on LinkedIn and in founder groups that allow it. Never show a real app.

**First message** · “Did you build this with an AI tool? With your written OK, we'll test a copy using two made-up accounts and tell you whether one customer can see another's information. Would that help before you add more users?”

**First paid delivery** · $250 for one small app: five main screens, two test accounts, saved keys, backups and repeated clicks. The owner gets a short ranked list. Cap the work at six staff hours.

**Next sale** · Quote repairs at a fixed price from $500, each with a test that proves it. Then offer $60 a month for one recheck after changes, capped at one hour.

**Decision rule** · Talk to 15 people who built something with AI. Continue if three buy the check and one buys repairs. Stop if owners won't give you a safe copy to work on.

All prices are USD experiments, before costs and team time. No sales are assumed.

## Rules you don't bend

- **Written permission first.** Test only what the owner controls and agreed to, on a copy with made-up data.
- **Never open a real customer's information.** If you see some by accident, stop, keep no copy and tell the owner the same day.
- **Know your limit.** Turn down apps that handle payments directly, health records or children's data. Send those to a professional.
- **Don't promise “secure.”** Say what you checked, what you didn't and when. This isn't a certification.
- Passwords and keys never go into chat, an AI tool or GitHub. The owner replaces any key that leaked.

## Four-track roadmap

Owner's written permission → safe copy → ranked findings → fix with a test → plain handover. Every finding shows the steps to repeat it.

### Weeks 1–2 · Demo

- [ ] **1-A1 · Screens and journeys** — Walk through both versions of the practice app.
- [ ] **1-B1 · Access and data checks** — Show that Ana can open Ben's booking in the broken version.
- [ ] **1-C1 · Repairs and tests** — Write one failing test for each planted problem.
- [ ] **1-D1 · Owner report and sales** — Write the four findings for someone who has never coded.

### Weeks 3–5 · Core build

- [ ] **1-A2 · Screens and journeys** — Turn five customer journeys into repeatable tests.
- [ ] **1-B2 · Access and data checks** — Check pages, saved files and staff areas with two test accounts.
- [ ] **1-C2 · Repairs and tests** — Fix the practice app until every test passes.
- [ ] **1-D2 · Owner report and sales** — Draft the permission form and the list of jobs to refuse.

### Weeks 6–8 · Reliability

- [ ] **1-A3 · Screens and journeys** — Test slow connections, double taps and small phones.
- [ ] **1-B3 · Access and data checks** — Look for exposed keys and missing backups.
- [ ] **1-C3 · Repairs and tests** — Prove a repair can be undone safely.
- [ ] **1-D3 · Owner report and sales** — Run a supervised check for one owner who agreed.

### Weeks 9–12 · Pilot and evidence

- [ ] **1-A4 · Screens and journeys** — Time a full check on an unfamiliar app.
- [ ] **1-B4 · Access and data checks** — Measure how many planted problems the checklist misses.
- [ ] **1-C4 · Repairs and tests** — Have another person repeat every fix from the notes.
- [ ] **1-D4 · Owner report and sales** — Deliver one paid check and record the hours.

**Portfolio artifact** · A before-and-after clip of the practice app, your checklist, the tests and an honest count of planted problems you missed.

[Launch checklist](../LAUNCH.md) · [Portfolio guide](../PORTFOLIO.md)
