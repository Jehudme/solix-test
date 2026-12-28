# 04. Filtering, Ordering & Tags

As suites grow, use `@Order`, `@Tag`, and CLI filters to focus on the subset you care about.

## Ordering Tests Inside a Suite

Use `@Order(value = N)` on `@Test` methods (default is `0`). Tests within each suite run in ascending `order_value` order; ties break lexicographically by `short_name`:

```solix
@TestSuite("Ordered Pipeline")
public class PipelineTests {
    @Test
    @Order(value = 1)
    public static void test_step_one() {
        Assert::is_true(true);
    }

    @Test
    @Order(value = 2)
    public static void test_step_two() {
        Assert::is_true(true);
    }
}
```

> [!NOTE]
> `@Order` only orders tests **within a single suite class**. Suite discovery order depends on runtime reflection iteration order.

## Tagging Suites and Tests

`@Tag` is repeatable and works on both classes and methods. Tags placed on a class are inherited by every `@Test` method inside it (duplicates are removed automatically):

```solix
@TestSuite("Storage")
@Tag("io")
public class StorageTests {
    @Test
    @Tag("fast")
    @Tag("smoke")
    public static void test_path_join() {
        Assert::is_true(true);
    }

    @Test
    @Tag("slow")
    public static void test_large_file() {
        Assert::is_true(true);
    }
}
```

## Slicing Runs from the CLI

```bash
# Preview matching tests without running them
solix test -- --list

# Filter by substring (matches full name, short name, or @DisplayName)
solix test -- --filter path_join

# Filter by suite display name (or class name)
solix test -- --suite Storage

# Include any test carrying at least one listed tag (OR semantics)
solix test -- --tag fast --tag smoke

# Exclude tests carrying any listed tag (takes precedence over --tag)
solix test -- --tag io --exclude-tag slow
```

> [!TIP]
> Suites that end up with **zero matching tests** after filtering are excluded entirely — their `@BeforeAll` and `@AfterAll` hooks will not run.
