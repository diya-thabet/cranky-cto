# CI, quality, security, git

## CI jobs to aim for

tooling (workflow lint, tests of the CI scripts), build with warnings as errors, format check, tests and coverage
gate, architecture rules, frontend (frozen install, lint, type check, tests, build, bundle budget), local stack with
end-to-end tests, security (secret scan, dependency scan, static analysis), tenant isolation, authorization,
API breaking-change diff, docs links, nightly (fresh advisories, suite twice for flakiness, mutation tests).

Pin third-party actions by commit SHA, least-privilege permissions, cancel superseded runs. Starters per language
are in `templates/ci/` (see [languages.md](languages.md)).

## Code health

Free for public repositories: SonarCloud (duplication on new code at most 3%) and CodeScene. Read their findings on
every pull request and at session start; fix them in the same pull request. CodeScene's new-code rules that bite:
at most 4 function parameters (a cancellation token or context counts), at most 4 positional constructor values,
cyclomatic complexity under 9 (each `??` counts), no condition with two or more logical operators. Never exclude product code to pass.

## Git

- Short branches from main: `feat/...`, `fix/...`, `docs/...`. Never commit straight to main.
- Conventional Commits with story IDs. No AI attribution.
- Never force-push or rewrite published history. For stacked branches after a squash merge, merge main into them.
- Look before destroying: `git status`, and never discard changes or stashes that are not yours.
- Pull request body from a file (`gh pr create --body-file`), using the template.

## Merging

On GitHub, only through `python tools/ci/merge_guard.py <pr>`, which waits for the required checks, refuses any red one, and
refuses sensitive paths without `--owner-approved`. Configure both lists in `tools/ci/merge_guard.json` as soon as CI
exists. Pass `--owner-approved` only when the owner approved in this project. Switch off the branch before merging
it. Retarget a stacked pull request to main before merging its base. Delete merged and abandoned branches you made.

Without GitHub, the same rules apply by hand or with the platform's own feature:
- **GitLab:** turn on "Pipelines must succeed" and protected branches (free), then
  `glab mr merge <id> --squash --remove-source-branch --when-pipeline-succeeds`. Check the changed files against the
  sensitive list yourself before asking.
- **Bitbucket or others:** read the pipeline status, refuse if anything is red or running, list sensitive files, then
  merge with squash and delete the branch.

## Security baseline (OWASP ASVS L2)

Authorization on every endpoint, deny by default. Tenant isolation in the database as well as the code. Validate
input at the edge, parameterised SQL only. Platform crypto only. No secrets or personal data in logs. Lockfiles
committed; new npm packages at least 7 days old; check licences before adding a dependency and verify its current
version. Fake secrets in tests must look obviously fake, or the history scan fails. Threat-note any change to auth,
tenancy, sync, uploads, public endpoints or billing.
