# `Assert`

> **Source:** `src/assert.slx`

`public class Assert` provides static assertion methods that throw `AssertionError` on failure.

## Methods

### Failure & Boolean Checks

| Signature | Failure Behavior |
| :--- | :--- |
| `public static void fail(string message)` | Throws `AssertionError("Assertion failed.")` if `message` is `null` or `""`; otherwise throws `AssertionError(message)`. |
| `public static void is_true(bool condition)` | Calls `is_true(condition, "Expected condition to be true, but was false.")`. |
| `public static void is_true(bool condition, string message)` | Calls `Assert::fail(message)` when `!condition`. |
| `public static void is_false(bool condition)` | Calls `is_false(condition, "Expected condition to be false, but was true.")`. |
| `public static void is_false(bool condition, string message)` | Calls `Assert::fail(message)` when `condition`. |

### Null Checks

| Signature | Notes |
| :--- | :--- |
| `public static void is_null(Exception target)` | Fails with `"Expected value to be null."` if `target != null`. |
| `public static void is_null(Exception target, string message)` | Fails with `message` if `target != null`. |
| `public static void is_not_null(Exception target)` | Fails with `"Expected value not to be null."` if `target == null`. |
| `public static void is_not_null(Exception target, string message)` | Fails with `message` if `target == null`. |

> [!WARNING]
> `is_null` and `is_not_null` accept **`Exception`**, not a generic object type. For other reference types, use `Assert::is_true(value == null)` / `Assert::is_true(value != null)`.

### Equality & Inequality

| Signature | Default Message |
| :--- | :--- |
| `eq(int32 actual, int32 expected)` / `eq(int32, int32, string message)` | `"expected " + expected + ", got " + actual` |
| `eq(int64 actual, int64 expected)` / `eq(int64, int64, string message)` | `"expected " + expected + ", got " + actual` |
| `eq(bool actual, bool expected)` / `eq(bool, bool, string message)` | `"expected " + expected + ", got " + actual` |
| `eq(char actual, char expected)` / `eq(char, char, string message)` | `"expected '" + expected + "', got '" + actual + "'"` |
| `eq(string actual, string expected)` / `eq(string, string, string message)` | `"expected \"" + expected + "\", got \"" + actual + "\""` |
| `neq(int32 actual, int32 unexpected)` / `neq(int32, int32, string message)` | `"expected value not equal to " + unexpected` |
| `neq(int64 actual, int64 unexpected)` / `neq(int64, int64, string message)` | `"expected value not equal to " + unexpected` |
| `neq(string actual, string unexpected)` / `neq(string, string, string message)` | `"expected string not equal to \"" + unexpected + "\""` |

### Floating-Point Approximation

| Signature | Behavior |
| :--- | :--- |
| `approx_eq(float64 actual, float64 expected, float64 epsilon)` | Fails if `|actual - expected| > epsilon`. |
| `approx_eq(float64 actual, float64 expected, float64 epsilon, string message)` | Same comparison with custom failure message. |

### Array Equality

| Signature | Behavior |
| :--- | :--- |
| `array_eq(int32[] actual, int32[] expected)` / `(..., string message)` | Checks null mismatch, length mismatch, then first differing index. |
| `array_eq(string[] actual, string[] expected)` / `(..., string message)` | Checks null mismatch, length mismatch, then first differing index. |
