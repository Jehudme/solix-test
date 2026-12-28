# `solix-test` Documentation

`solix-test` (`package solix_test;`) is a JUnit 5-inspired testing framework for Solix. It discovers annotated `@Test` methods at runtime via reflection, runs suite and per-test lifecycle hooks, provides typed assertions, and parses CLI flags through `solix-cli`.

## Start Here

- **User Guides:** [01. Getting Started](guide/01_getting_started.md) → [02. Annotations & Lifecycle](guide/02_annotations_and_lifecycle.md) → [03. Assertions](guide/03_assertions.md) → [04. Filtering, Ordering & Tags](guide/04_filtering_ordering_and_tags.md) → [05. CLI, Reporters & CI](guide/05_cli_reporters_and_ci.md)
- **API Reference:** [API Overview](api/README.md) · [Annotations](api/annotations.md) · [Assert](api/assert.md) · [Models](api/models.md) · [CLI Parser](api/cli.md) · [Discovery & Filters](api/discovery_and_filters.md) · [Runner & Reporters](api/runner_and_reporters.md)

## Quick Facts

| Item | Value |
| :--- | :--- |
| Package | `solix_test` |
| Manifest Version | `0.1.2` |
| Runner Entrypoint | `SolixTestRunner::run(string[] args)` (`@EntryPoint(priority = 100)`) |
| Discovery Mechanism | Runtime reflection (`__solix_reflect_*`) |
| Output Formats | `console` (default), `json`, `junit` |
| Exit Codes | `0` pass / help / version / list · `1` test or hook failure · `2` invalid CLI args |

> [!NOTE]
> `manifest.yaml` declares version `"0.1.2"`, while `SolixTestInfo::VERSION` in `src/lib.slx` is currently `"0.1.0"`. `--version` prints `SolixTestInfo::VERSION`.
