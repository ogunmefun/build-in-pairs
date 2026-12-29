[All projects](../README.md) / 06

# Release Lens · Catch an API break before release

A software agency updates a product catalog. The endpoint still exists, but a new required query parameter means an older client can no longer send a valid request.

## Build the first demo

Compare [two OpenAPI documents](../samples/README.md#release-lens) with a local command-line tool. Match operations by path and method, then parameters by location and name. Emit a JSON report and a Markdown summary showing the old request, the offending field and a corrected example.

- **Partner A** owns parsing, supported-rule checks and stable source paths. Reject unsupported inputs explicitly and never fetch remote references.
- **Partner B** owns the CLI, example requests, exit codes and a read-only CI demonstration with synthetic files.

Start with inline OpenAPI 3.0.3 operation-level query parameters. Suggested exits are 0 for no detected break within scope, 1 for a confirmed break and 2 for incomplete analysis. Document precedence for mixed outcomes. Avoid promises of full compatibility.

## Prove it

Catch the required region addition, allow optional sort and ignore field order. Turn an optional field into a required one. Test malformed documents, external references and an unsupported path-level parameter. A skipped check must be visible. Compare the result with an existing diff tool before adding another rule.

## Test a sale

Offer an agency a **$150 one-repository compatibility check setup** including a tailored report and team walkthrough. If an existing tool solves the problem, offer integration help or choose another project. Building a second generic diff engine is a poor business bet.

**Portfolio artifact** · A sample pull request showing a failing check, a change that makes region optional and a passing rerun against the original baseline.
