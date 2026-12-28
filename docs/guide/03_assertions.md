# 03. Assertions

All assertions live on `solix_test::Assert` as static methods. On failure, they throw `AssertionError`, which `SolixTestRunner` records as a failed test.

## Common Patterns

```solix
package my_app.tests;

import solix_test.*;

@TestSuite("Assertions Example")
public class AssertionTests {
    @Test
    public static void test_core_assertions() {
        Assert::is_true(10 > 2);
        Assert::is_false(10 < 2, "10 should not be less than 2");

        Assert::eq(42, 42);
        Assert::eq(100L, 100L);
        Assert::eq(true, true);
        Assert::eq('a', 'a');
        Assert::eq("solix", "solix");

        Assert::neq(1, 2);
        Assert::neq(1L, 2L);
        Assert::neq("alpha", "beta");

        Assert::approx_eq(3.14159, 3.1416, 0.001);

        int32[] expected_nums = [1, 2, 3];
        Assert::array_eq([1, 2, 3], expected_nums);

        string[] expected_words = ["a", "b"];
        Assert::array_eq(["a", "b"], expected_words);
    }

    @Test
    public static void test_null_checks() {
        Exception missing = null;
        Assert::is_null(missing);
        Assert::is_not_null(new AssertionError("present"));
    }

    @Test
    public static void test_explicit_fail() {
        bool ready = true;
        if (!ready) {
            Assert::fail("precondition was not met");
        }
    }
}
```

## Tips & Gotchas

- **Custom messages:** Every assertion method has an overload with a trailing `string message`.
- **`Assert::is_null` / `is_not_null`:** These overloads accept `Exception` specifically (not arbitrary object types). For general nullable objects, use `Assert::is_true(obj == null)` or `Assert::is_true(obj != null)`.
- **Floating-point comparisons:** Always prefer `Assert::approx_eq(actual, expected, epsilon)` over exact equality.
- **Arrays:** `Assert::array_eq` checks null mismatch first, then length, then reports the exact failing index. Only `int32[]` and `string[]` overloads are built in.
- **Argument order:** All `eq` / `neq` / `approx_eq` / `array_eq` methods take `(actual, expected)` — putting your computed value first produces accurate `"expected X, got Y"` messages.
