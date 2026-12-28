# 01. Getting Started

This guide adds `solix-test` to a Solix project, writes a minimal test suite, and runs it.

## 1. Configure `manifest.yaml`

Add `solix_test` under your `test` profile dependencies. Leave `entrypoint` unset (or keep your application's `main` at the default priority `0`) so `SolixTestRunner::run` (`@EntryPoint(priority = 100)`) runs automatically when you execute `solix test`:

```yaml
profiles:
  test:
    optimization_level: 0
    strip_dead_code: false
    sources:
      - src
      - tests
    platforms:
      - host
    dependencies:
      solix:
        version: "4.0.2"
        profile: release
        visibility: public
        github: "Jehudme/solix-standart"
      solix_test:
        version: "0.1.2"
        profile: release
        github: "Jehudme/solix-test"
```

> [!IMPORTANT]
> Keep `strip_dead_code: false` in the `test` profile so `@Test` methods and lifecycle hooks remain present for runtime reflection discovery.

## 2. Write Your First Suite

Create `tests/math_tests.slx`:

```solix
package my_app.tests;

import solix_test.*;

@TestSuite("Arithmetic")
public class MathTests {
    @Test
    @DisplayName("adds two integers")
    public static void test_add() {
        Assert::eq(2 + 2, 4);
    }

    @Test
    public static void test_subtract() {
        Assert::eq(10 - 3, 7);
    }
}
```

> [!WARNING]
> Test methods and lifecycle hooks must be **`public static void`** with zero parameters. `SolixTestRunner` invokes them via `__solix_reflect_invoke_static(func_id)`.

## 3. Run the Suite

```bash
solix test
```

Console output groups tests under each suite:

```text
Suite: Arithmetic
  [PASS] adds two integers (0 ms)
  [PASS] test_subtract (0 ms)

Summary: 2 passed, 0 failed, 0 skipped (2 total, 0 ms)
```

## 4. Next Steps

- Learn about hooks and expected exceptions in [02. Annotations & Lifecycle](02_annotations_and_lifecycle.md).
- Explore every assertion helper in [03. Assertions](03_assertions.md).
