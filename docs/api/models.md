# Data Models

> **Source:** `src/models.slx`

## `TestStatus`

```solix
public enum TestStatus {
    Passed = 0,
    Failed = 1,
    Skipped = 2
}
```

## `TestOptions`

Configuration populated by `TestCliParser::parse`.

| Field | Type | Default |
| :--- | :--- | :--- |
| `filter_text` | `string` | `""` |
| `suite_filter` | `string` | `""` |
| `include_tags` | `List<string>` (package-private) | empty |
| `exclude_tags` | `List<string>` (package-private) | empty |
| `fail_fast` | `bool` | `false` |
| `list_only` | `bool` | `false` |
| `format` | `string` | `"console"` |
| `report_path` | `string` | `""` |
| `no_color` | `bool` | `false` |
| `show_help` | `bool` | `false` |
| `show_version` | `bool` | `false` |
| `help_or_version_text` | `string` | `""` |
| `valid` | `bool` | `true` |
| `error_message` | `string` | `""` |

## `TestMethodDescriptor`

Represents a single discovered `@Test` method.

| Field | Type | Default |
| :--- | :--- | :--- |
| `func_id` | `int64` | `-1L` |
| `owner_class_id` | `int64` | `-1L` |
| `full_name` | `string` | `""` |
| `short_name` | `string` | `""` |
| `display_name` | `string` | `""` |
| `suite_name` | `string` | `""` |
| `disabled` | `bool` | `false` |
| `disabled_reason` | `string` | `""` |
| `order_value` | `int32` | `0` |
| `expects_throw` | `bool` | `false` |
| `expected_exception` | `string` | `""` |
| `tags` | `List<string>` (package-private) | empty |

## `TestSuiteGroup`

Groups tests and lifecycle hook IDs by owner class (`class_id == -1L` for top-level free functions under `"default"`).

- Constructor: `public TestSuiteGroup(int64 owner_id, string group_name)`
- Public fields: `class_id`, `suite_name`, `display_name`, `disabled`, `disabled_reason`
- Package-private lists: `before_all_ids`, `after_all_ids`, `before_each_ids`, `after_each_ids`, `tests`

## `TestCaseResult`

Outcome record for a single test (or synthetic `@AfterAll` failure).

```solix
public TestCaseResult(
    string parent_suite,
    string method_name,
    string shown_name,
    TestStatus outcome,
    int64 elapsed_ms,
    string message
)
```

Fields: `suite_name`, `test_name`, `display_name`, `status`, `duration_ms`, `failure_message`.

## `TestRunSummary`

Aggregates results across all executed suites.

- Public fields: `passed` (`int32`), `failed` (`int32`), `skipped` (`int32`), `total_duration_ms` (`int64`)
- Package-private field: `results` (`List<TestCaseResult>`)
- Methods:
  - `public void record(TestCaseResult case_result)` — appends to `results` and increments the matching counter.
  - `public int32 total()` — returns `passed + failed + skipped`.
