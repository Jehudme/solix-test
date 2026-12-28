# User Guides

Step-by-step guides for writing, organizing, filtering, and reporting tests with `solix-test`. For exact signatures, edge cases, and caveats, see the [API Reference](../api/README.md).

1. [01. Getting Started](01_getting_started.md) — Add `solix_test` to `manifest.yaml`, write your first test suite, and run `solix test`.
2. [02. Annotations & Lifecycle](02_annotations_and_lifecycle.md) — `@TestSuite`, `@Test`, `@DisplayName`, `@Disabled`, `@ExpectThrows`, and lifecycle hooks (`@BeforeAll`, `@AfterAll`, `@BeforeEach`, `@AfterEach`).
3. [03. Assertions](03_assertions.md) — Using `Assert::*`, choosing the right overload, custom messages, floating-point tolerances, and array checks.
4. [04. Filtering, Ordering & Tags](04_filtering_ordering_and_tags.md) — Controlling execution order with `@Order` and slicing test runs with `@Tag`, `--filter`, `--suite`, and `--list`.
5. [05. CLI, Reporters & CI](05_cli_reporters_and_ci.md) — Full CLI flag reference, JSON and JUnit XML reporting, exit codes, and CI integration.
