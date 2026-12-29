[All projects](../README.md) / 06

# Release Lens · Catch an API break before release

> **Rating 4.2/10** · Money 3 · Real use 3 · Finishable 7 · Success 3 · Edge 1 · Résumé 8
>
> Great engineering practice. A free tool already does the core job. [Compare all 13](../SCORECARD.md)

A software agency updates a product catalog. The endpoint still exists, but a new required query parameter means an older client can no longer send a valid request.

## Check this first

The free tool [oasdiff](https://github.com/oasdiff/oasdiff) already catches the break in our sample. Run it on both files in week one:

```
oasdiff breaking --fail-on ERR samples/release-lens/before.json samples/release-lens/after.json
```

Version 1.46.0 reports `new-required-request-parameter` and exits 1. **For paid work, use oasdiff as the engine** and sell the parts it leaves to the team: installing it, choosing rules, writing the migration note and training the maintainer. Build the custom rule engine below as engineering practice, or if you find a gap you can document.

## Build the first demo

Compare [two OpenAPI documents](../samples/README.md#release-lens) with a local command-line tool. Match operations by path and method, then parameters by location and name. Emit a JSON report and a Markdown summary showing the old request, the offending field and a corrected example.

Start with inline OpenAPI 3.0.3 operation-level query parameters. Suggested exits are 0 for no detected break within scope, 1 for a confirmed break and 2 for incomplete analysis. Document precedence for mixed outcomes. Avoid promises of full compatibility.

## Prove it

Catch the required region addition, allow optional sort and ignore field order. Turn an optional field into a required one. Test malformed documents, external references and an unsupported path-level parameter. A skipped check must be visible. Compare the result with an existing diff tool before adding another rule.

## Four-person build plan

Two local API descriptions → normalized operations → supported compatibility rules → CLI and CI reports. Never fetch external references.

[Downloadable task board](../boards/06-release-lens.csv) · [Team schedule](../START_HERE.md) · [Launch playbook](../LAUNCH.md)

Keep the same owner letter throughout. Each package includes tests, documentation and a partner review. Run the customer experiment alongside development, starting in week one.

### Weeks 1–2 · Working demo

- [ ] **6-A1 · Schema ingestion** — Read the sample documents into stable operation keys.
- [ ] **6-B1 · Rule engine** — Detect the new required region parameter.
- [ ] **6-C1 · Developer experience** — Print old and corrected requests with the field name.
- [ ] **6-D1 · CI integration** — Expose exit codes and a fixture-based smoke check.

### Weeks 3–5 · Core engineering

- [ ] **6-A2 · Schema ingestion** — Validate supported fields and retain source pointers for invalid structures.
- [ ] **6-B2 · Rule engine** — Handle optional-to-required changes, removed operations and parameter locations.
- [ ] **6-C2 · Developer experience** — Generate JSON and Markdown reports with stable source links.
- [ ] **6-D2 · CI integration** — Build a read-only sample pipeline comparing pinned base and head files.

### Weeks 6–8 · Integration and field trials

- [ ] **6-A3 · Schema ingestion** — Detect duplicate keys, unsupported references and oversized inputs.
- [ ] **6-B3 · Rule engine** — Define incomplete analysis precedence and deterministic ordering of findings.
- [ ] **6-C3 · Developer experience** — Add local explain mode, redaction and terminal-friendly navigation.
- [ ] **6-D3 · CI integration** — Handle missing baselines and untrusted inputs without exposing secrets.

### Weeks 9–12 · Release and paid pilot

- [ ] **6-A4 · Schema ingestion** — Demonstrate bounded parsing and zero network access on invalid documents.
- [ ] **6-B4 · Rule engine** — Compare 30 labelled diffs with an existing checker and explain disagreements.
- [ ] **6-C4 · Developer experience** — Test report snapshots and have another developer fix a break unaided.
- [ ] **6-D4 · CI integration** — Demonstrate failing, passing and incomplete runs from a clean checkout.

## Getting the first customers

**Who to approach** · Small agencies maintaining client APIs across several repositories. Ask an engineering lead who recently had to coordinate a breaking change.

**Public launch** · Release a runnable sample repository with a deliberately failing pull request and its fix. Publish a short engineering article comparing the checker with existing tooling. Demo it in an API community that welcomes project posts, then offer an installation session to agencies.

**First message** · “Here’s a pull request that breaks an old client with one new parameter. Would your current pipeline catch it? I can set up the same check against a sample contract in one session.”

**First paid delivery** · $150 for one repository setup, three example checks and a handoff to the maintainer. Allow three staff hours. Let the customer run private CI and retain all credentials.

**Next sale** · Offer a $450 rollout to three similar repositories including a migration report. Two rollouts would bill $900. Charge for adoption and support only where existing tools leave work to do.

**Decision rule** · Run five maintainer walkthroughs and seek one paid setup. Check whether a maintained alternative covers the rules first. If it does, integrate that tool and sell configuration help. Stop custom rule work without a documented gap.

All prices are USD experiments. The examples show gross billings before costs and team time. No sales are assumed.

**Portfolio artifact** · A sample pull request showing a failing check, a change that makes region optional and a passing rerun against the original baseline.
