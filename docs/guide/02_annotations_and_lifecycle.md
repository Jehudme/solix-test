# 02. Annotations & Lifecycle

`solix-test` defines all test metadata as runtime-retained Solix attributes in `package solix_test;`.

## Suite & Test Attributes

```solix
package my_app.tests;

import solix_test.*;

@TestSuite("User Service")
@Tag("unit")
public class UserServiceTests {
    @BeforeAll
    public static void setup_suite() {
        // Runs once before the first test in this class
    }

    @BeforeEach
    public static void setup_test() {
        // Runs before each enabled test
    }

    @AfterEach
    public static void teardown_test() {
        // Runs in finally after each enabled test
    }

    @AfterAll
    public static void teardown_suite() {
        // Runs once after the suite finishes (or aborts via --fail-fast)
    }

    @Test
    @DisplayName("rejects empty usernames")
    @ExpectThrows<IllegalArgumentException>
    public static void test_empty_username() {
        throw new IllegalArgumentException("username required");
    }

    @Test
    @Disabled("waiting for email backend")
    public static void test_send_welcome_email() {
        Assert::fail("not implemented yet");
    }
}
```

## Execution Order

For each active suite (a suite containing at least one test matching CLI filters):

1. `@BeforeAll` hooks run once.
   - If a `@BeforeAll` hook throws, **every test in that suite is recorded as `Failed`** with `"BeforeAll failed: <message>"`, and test bodies do not execute.
2. For each enabled test (sorted by `@Order`, then method name):
   - `@BeforeEach` hooks run inside `try`.
   - The `@Test` method runs inside the same `try`.
   - `@AfterEach` hooks run in `finally` even if `@BeforeEach` or the test threw.
3. `@AfterAll` hooks run once after the suite loop.
   - If an `@AfterAll` hook throws, an extra synthetic failed result named `@AfterAll` is appended to the summary.

> [!NOTE]
> Disabled tests (`@Disabled` on the class or method) skip `@BeforeEach`, the test body, and `@AfterEach`, and report `TestStatus::Skipped` with `0 ms` duration.

## Expected Exceptions (`@ExpectThrows<T>`)

Attach `@ExpectThrows<T>` to a `@Test` method (it has `@Requires<Test>`):

- **Passes** when the test throws an exception whose full type name or leaf class name matches `T`.
- **Fails** if nothing is thrown, or if a different exception type is thrown.
- Because `@BeforeEach` runs in the same `try` block as the test body, an exception thrown by `@BeforeEach` is also captured by the same `catch`.

> [!WARNING]
> If an `@AfterEach` hook throws **and** the test had `@ExpectThrows<T>`, the final `@ExpectThrows` check can overwrite `outcome`/`failure_msg` if no exception or the wrong exception was thrown. Keep `@AfterEach` cleanup code non-throwing.
