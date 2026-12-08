# Tools per language

Defaults for a new project. In an existing project, use what it already has. Before adding a tool, check its
current version and licence; npm packages must be at least 7 days old.

| Language | Format | Lint and types | Tests | Coverage | Mutation | Dependency audit | Lockfile |
|---|---|---|---|---|---|---|---|
| Python | `ruff format` | `ruff check`, `mypy --strict` | `pytest`, `hypothesis` | `pytest-cov` | `mutmut` | `pip-audit` | `uv.lock` |
| JS / TS | `prettier` | `eslint`, `tsc --noEmit` | `vitest` (or `jest`), Testing Library, `playwright` | `vitest --coverage` | `stryker` | `pnpm audit` / `npm audit` | `pnpm-lock.yaml` |
| C# / .NET | `dotnet format` | analyzers, warnings as errors | `xunit`, `Testcontainers` | `coverlet` | `dotnet-stryker` | `dotnet list package --vulnerable` | `packages.lock.json` |
| Java / Kotlin | `spotless` | `errorprone` / `detekt` | `JUnit 5`, `Testcontainers` | `jacoco` | `pitest` | OWASP `dependency-check` | Gradle lockfile |
| Go | `gofmt` | `go vet`, `golangci-lint` | `go test -race` | `go test -cover` | `gremlins` | `govulncheck` | `go.sum` |
| Rust | `cargo fmt` | `cargo clippy -D warnings` | `cargo test`, `proptest` | `cargo llvm-cov` | `cargo mutants` | `cargo audit` | `Cargo.lock` |
| PHP | `php-cs-fixer` | `phpstan` (max level) | `phpunit` / `pest` | `phpunit --coverage` | `infection` | `composer audit` | `composer.lock` |
| Dart / Flutter | `dart format` | `dart analyze` | `flutter test` | `--coverage` | (none mature) | `dart pub outdated` | `pubspec.lock` |

Every language also gets: secret scan (`gitleaks`), a dependency or image scan (`trivy`), static analysis
(`semgrep`), and the docs link checker.

## Same ideas, local words

| Idea | Python | JS / TS | C# | Java | Go | Rust |
|---|---|---|---|---|---|---|
| A unit of code to measure | package | workspace package | assembly | module | package | crate |
| Cancel long work | `asyncio` cancellation | `AbortSignal` | `CancellationToken` | `Future.cancel` | `context.Context` | dropping a future |
| Fixed clock in tests | inject a clock function | `vi.useFakeTimers` | `TimeProvider` | `Clock` | inject a `func() time.Time` | inject a clock trait |
| Real database in tests | `testcontainers` | `testcontainers` | `Testcontainers` | `Testcontainers` | `testcontainers-go` | `testcontainers` |

## CI starters

`templates/ci/<language>.yml` holds a GitHub Actions workflow for Python, Node, .NET, Java (Gradle), Go and Rust,
with actions pinned by commit SHA. `init_project.py --lang <language>` copies it to `.github/workflows/ci.yml`.
Then add the job names to `tools/ci/merge_guard.json` as required checks.
