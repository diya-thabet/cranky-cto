# Testing

**No code is done until it is tested, passes locally and runs in CI.**

## What each change needs

| Change | Tests |
|---|---|
| Business rule or formula | unit tests, boundaries, property tests, hand-computed worked example |
| Command or query | unit with fakes for ports, plus integration on the real database |
| API endpoint | success, validation error, not allowed, not found, out of scope; tenant isolation; contract updated |
| Database change | integration on the real engine in a container; migration proof |
| Permission or masking | allowed and denied; masked field absent from every output (API, export, PDF, notification) |
| UI component | behaviour and accessibility (axe), with a role that sees the buttons |
| Offline feature | offline create, reload, reconnect, synced exactly once; old local database upgraded |
| Rule shared by two languages | one shared vector file read by both test suites |
| Signature or audit log | tampered payload, wrong key, broken chain |
| Bug fix | a test that fails before the fix |
| New endpoint or tool category | the cross-cutting suites that enumerate endpoints (isolation, authorization): run them locally |

## Make tests honest

- Derive them from the acceptance criteria, not from the code. Never recompute the production formula in the test.
- Each test must be able to fail: break the rule once and watch it. Only trust a mutation result after a successful
  build, otherwise the old binary ran.
- Thresholds are tested just below, at and just above.
- Inject the clock and seeds. No sleeps; await conditions. A flaky test is a bug.
- Concurrency: force the dangerous interleaving with a fake; parallel requests rarely collide by themselves.
- Idempotency: replay the same input explicitly and expect nothing new.
- Never skip, delete or loosen a test to get green.
- Tag tests with their test-case and story IDs.

## Targets (set them per project, then only raise them)

Pyramid about 70% unit, 20% integration, 10% end to end. Coverage gate per production package or module (90%) and
in total (95%), generated code excluded. Mutation testing nightly on the money, math and trust code.

## Running

Run suites one at a time on a small machine; leave the full end-to-end run to CI. Gate a commit on the test
command's exit code, not on the last line of a pipe.
