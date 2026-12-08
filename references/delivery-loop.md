# Delivery loop

## Phases, sub-phases, slices

- A **phase** has a plan with stories and test cases. It is cut into **sub-phases**, and a sub-phase into **slices**.
- A slice is one pull request: about 400 changed lines without generated code, shippable on its own (server, then
  client, then portal is a common split).
- Write the slice plan as a table (slice, what, tests) and the "done when" and "owner inputs" sections.

## Session start

1. Read the hand-off, then the guidelines, then only the docs the task needs.
2. `git status`, recent log, open pull requests, red checks. A red main branch comes first.
3. Find the story and its acceptance criteria. Check settled decisions and known mistakes before designing.

## For each slice

```
read the code and its callers -> plan -> failing test -> smallest implementation -> run suites
-> mutation check on the important rule -> docs -> own-diff review -> PR -> CI green -> merge -> next
```

- Add each new test where CI will discover it, and confirm in the CI run that it executed.
- While CI runs, start the next slice on a stacked branch instead of waiting.
- Own-diff review: correctness at the boundaries, another tenant or user, concurrency and double submit, offline,
  retries and re-runs, masked fields in every output, how we would know it broke.

## Docs in the same pull request

Tracker (what was built and which tests prove it), hand-off (state, decisions, traps, next), ADR "As built",
guidelines if a command changed, then the link checker.

## Session end

Update the hand-off with the template in it. Tell the owner: what changed, what was verified and how, what was not,
and **what is next**. Keep a list of what only the owner can do (accounts, purchases, devices, reviews, approvals)
in `still_wanted_from_team.md`, and defer that work rather than blocking on it.

## Deciding alone or asking

Decide when the work is inside an agreed story, reversible and conventional; record the choice. Ask when it changes
product behaviour, costs money, is destructive, publishes something, or breaks a settled decision. Always give a
recommendation with the question. If the owner's idea looks wrong, say so once with the reason, then respect their call.
