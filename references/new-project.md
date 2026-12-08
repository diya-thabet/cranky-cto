# Starting a project

## 1. Understand and decide

1. Read whatever the owner gave (spec, notes, existing code).
2. Ask only what cannot be inferred. Typical open points: who pays and how (subscription, on-premise), languages,
   offline needs, target devices, hosting budget, the owner's machine limits.
3. Think commercially: billing, plans and onboarding belong in the first phase, not the last.

## 2. Scaffold

```bash
python ~/.claude/skills/cranky-cto/scripts/init_project.py <project-folder> --name "<Project>" --lang <python|node|dotnet|java|go|rust>
```

It never overwrites an existing file. It creates:

```
CLAUDE.md                     entry point: read order and core rules
docs/README.md                map of the docs and "where do I find"
docs/00-llm/                  llm_guidelines.md, llm_hands_off.md (project memory)
docs/01-product/ ... 08-user-help/, docs/adr/
docs/07-management/still_wanted_from_team.md    everything waiting on the owner
tools/ci/merge_guard.py, merge_guard.json       the only way to merge
tools/docs/check_links.py                       must report 0 broken links
.github/pull_request_template.md
.github/workflows/ci.yml      starter CI for the language (with --lang)
```

Then fill the `<...>` placeholders. Do not leave them.

## 3. Documents to write before code

| Document | Content |
|---|---|
| `01-product/` | vision, personas, business model and pricing |
| `02-architecture/` | stack with reasons, module boundaries, non-functional requirements, API standards, security |
| `03-domain/` | business rules and formulas with worked examples, glossary |
| `04-phases/phase-NN-<slug>/plan.md` | user stories, acceptance criteria, test cases with IDs |
| `04-phases/.../sub-phases.md` | small sub-phases the owner can start one by one |
| `05-quality/` | testing strategy, cross-cutting acceptance criteria, UI rules |

One topic per file, kebab-case names, split past about 600 lines. Each file starts with front matter
(`title`, `area`, `tags`, `source`, `status`, `last_updated`).

IDs make work traceable: stories `US-P<n>-<AREA>-<nn>`, test cases `TC-P<n>-<AREA>-<nnn>`, decisions `D<n>` or ADR numbers.

## 4. Architecture defaults

- A modular monolith: each module has domain, application, infrastructure, API and contracts layers (packages,
  projects, crates or folders, as the language does it). Modules talk only
  through Contracts or events. An architecture test enforces it, and a template script creates new modules.
- Write down the product invariants (the few rules whose breach is a severity-1 bug) in the guidelines.
- An ADR for every significant or hard-to-reverse choice: context, options, decision, consequences. Add an
  "As built" part when the code differs or adds detail.

## 5. First sub-phase is the skeleton

Repository, build, one test per layer, CI running them, lint and format checks, secret scanning, a local stack the
owner can run, demo data. Features come after the pipeline is green.
