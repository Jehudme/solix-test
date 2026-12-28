# Discovery & Filters

> **Sources:** `src/discovery.slx`, `src/filters.slx`

## `TestDiscovery`

Uses runtime reflection native builtins (`__solix_reflect_*`) to collect `@Test` methods, group them into `TestSuiteGroup` objects, attach lifecycle hooks, filter them, and sort tests within each suite.

### Method

- `static List<TestSuiteGroup> discover(TestOptions options)` (package-private)

### Behavior

1. Calls `__solix_reflect_find_methods_with_attr("Test")`.
2. Groups each method by `owner_class_id` (free functions share `"default"` with `class_id == -1L`).
3. Resolves display names, `@Disabled` state/reason, `@Order(value)`, `@ExpectThrows<T>`, and merged class + method `@Tag` lists.
4. Keeps only tests satisfying `TestFilters::matches_options(desc, options)`.
5. Collects `@BeforeAll`, `@AfterAll`, `@BeforeEach`, and `@AfterEach` hook IDs into their owner suite groups.
6. Filters out groups with `tests.size() == 0` and sorts remaining suites' tests by `order_value` ascending, then `short_name` lexicographically.

> [!NOTE]
> Empty or filtered-out suites are excluded from the returned list, so their `@BeforeAll` and `@AfterAll` hooks do not execute.

## `TestFilters`

| Signature | Behavior |
| :--- | :--- |
| `public static bool contains_substring(string haystack, string needle)` | Case-sensitive substring check. Returns `true` for `null`/empty `needle`. |
| `public static string leaf_symbol(string qualified_name)` | Returns the substring after the last `:` character, or `qualified_name` unchanged if no `:` is present. |
| `static bool has_tag(List<string> tags, string target_tag)` | Linear exact-match tag lookup (package-private). |
| `public static bool matches_exception_type(string actual_name, string expected_name)` | Returns `true` if `actual_name == expected_name` or their `leaf_symbol` values match. |
| `public static int32 compare_strings(string left, string right)` | Byte/char lexicographical comparison returning `-1`, `0`, or `1`. |
| `public static bool matches_options(TestMethodDescriptor descriptor, TestOptions options)` | Applies `suite_filter`, `filter_text`, `include_tags` (OR), and `exclude_tags` (takes precedence). |
