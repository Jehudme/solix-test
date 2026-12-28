# Annotations

> **Source:** `src/annotations.slx`

All annotations extend `Attribute` and use `@Retention(RetentionPolicy::RUNTIME)` so `TestDiscovery` can inspect them via runtime reflection.

## Attribute Catalog

| Attribute | Target | Meta-Attributes | Fields | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| `@Test` | `METHOD` | `@Keep`, `@Retention(RUNTIME)` | `public string name = ""` | Marks a `public static void` zero-arg method as a test case. Optional `name` overrides default display name. |
| `@TestSuite` | `CLASS` | `@Keep`, `@Retention(RUNTIME)` | `public string name = ""` | Marks a class as a test suite and optionally sets its display name. |
| `@DisplayName` | `CLASS`, `METHOD` | `@Retention(RUNTIME)` | `public string value` | Overrides the suite or test display name (takes precedence over `@Test(name = ...)` and `@TestSuite(name = ...)`). |
| `@Disabled` | `CLASS`, `METHOD` | `@Retention(RUNTIME)` | `public string reason = ""` | Skips a test (or every test in a class) and records `reason`. |
| `@Tag` | `CLASS`, `METHOD` | `@Repeatable(min = 0, max = -1)`, `@Retention(RUNTIME)` | `public string name` | Assigns a filterable tag. Class tags are inherited by every method in the class. |
| `@BeforeAll` | `METHOD` | `@Keep`, `@Retention(RUNTIME)` | — | Runs once before tests in its owner class. |
| `@AfterAll` | `METHOD` | `@Keep`, `@Retention(RUNTIME)` | — | Runs once after tests in its owner class. |
| `@BeforeEach` | `METHOD` | `@Keep`, `@Retention(RUNTIME)` | — | Runs before each enabled test in its owner class. |
| `@AfterEach` | `METHOD` | `@Keep`, `@Retention(RUNTIME)` | — | Runs in `finally` after each enabled test in its owner class. |
| `@ExpectThrows<T : Exception>` | `METHOD` | `@Requires<Test>`, `@Retention(RUNTIME)` | Type parameter `T : Exception` | Expects the test to throw an exception matching `T` (full name or leaf symbol). |
| `@Order` | `METHOD` | `@Retention(RUNTIME)` | `public int32 value = 0` | Controls intra-suite execution order (ascending, tie-broken by `short_name`). |

## Precedence Notes

- **Suite display name:** defaults to the owner class name (or `"default"` for free functions). `@TestSuite(name)` overrides it; `@DisplayName(value)` overrides `@TestSuite`.
- **Test display name:** defaults to `short_name` (leaf symbol after the last `:`). `@Test(name)` overrides it; `@DisplayName(value)` overrides `@Test(name)`.
- **`@Disabled`:** a method-level `@Disabled` overrides the class-level `disabled_reason` if both are present.
- **`@ExpectThrows<T>`:** requires `@Test` on the same method (`@Requires<Test>`). Only the first type argument `type_args[0]` is inspected.
