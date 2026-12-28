# `solix-test` API Reference

Complete, source-verified API reference for `package solix_test;`.

> [!NOTE]
> `manifest.yaml` declares package version `"0.1.2"`, while `src/lib.slx` defines `SolixTestInfo::VERSION = "0.1.0"`.

## Module Index

| Page | Source File(s) | Key Symbols | Summary |
| :--- | :--- | :--- | :--- |
| [Annotations](annotations.md) | `src/annotations.slx` | `Test`, `TestSuite`, `DisplayName`, `Disabled`, `Tag`, `BeforeAll`, `AfterAll`, `BeforeEach`, `AfterEach`, `ExpectThrows<T>`, `Order` | Runtime-retained test and lifecycle attributes. |
| [Assert](assert.md) | `src/assert.slx` | `Assert` | Typed equality, boolean, null, floating-point, and array assertions. |
| [Models](models.md) | `src/models.slx` | `TestStatus`, `TestOptions`, `TestMethodDescriptor`, `TestSuiteGroup`, `TestCaseResult`, `TestRunSummary` | Configuration, discovery, and result data models. |
| [CLI Parser](cli.md) | `src/cli.slx` | `TestCliParser` | Parses CLI arguments via `solix-cli` into `TestOptions`. |
| [Discovery & Filters](discovery_and_filters.md) | `src/discovery.slx`, `src/filters.slx` | `TestDiscovery`, `TestFilters` | Reflection-based suite discovery, sorting, and filtering helpers. |
| [Runner & Reporters](runner_and_reporters.md) | `src/runner.slx`, `src/reporters/*.slx` | `SolixTestRunner`, `ConsoleReporter`, `JsonReporter`, `JUnitXmlReporter` | `@EntryPoint(priority = 100)` execution engine and output formatters. |

## Package Info (`src/lib.slx`)

```solix
public class SolixTestInfo {
    public static string NAME = "solix_test";
    public static string VERSION = "0.1.0";
}
```
