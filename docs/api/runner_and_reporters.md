# Runner & Reporters

> **Sources:** `src/runner.slx`, `src/reporters/console.slx`, `src/reporters/json.slx`, `src/reporters/junit_xml.slx`

## `SolixTestRunner`

### Entrypoint

```solix
@EntryPoint(priority = 100)
public static int32 run(string[] args)
```

Because priority is `100`, `SolixTestRunner::run` automatically takes precedence over a user's `main` function (default priority `0`) when `solix_test` is included in a profile.

### Return Codes

- `0` — `--help`, `--version`, `--list`, or run with `summary.failed == 0` (including zero matched tests).
- `1` — `summary.failed > 0` (includes test failures, `@BeforeAll`, `@AfterEach`, and `@AfterAll` errors).
- `2` — invalid CLI arguments (`!options.valid`).

### Output & Report Files

- `options.format == "console"` (default): prints suites, per-test lines via `ConsoleReporter`, and summary to stdout.
- `options.format == "json"`: prints `JsonReporter::render(summary)` to stdout.
- `options.format == "junit"`: prints `JUnitXmlReporter::render(summary)` to stdout.
- If `options.report_path.length > 0`: writes `JUnitXmlReporter::render(summary)` when `format == "junit"`, and `JsonReporter::render(summary)` for both `"json"` and `"console"`.

## `ConsoleReporter`

| Signature | Behavior |
| :--- | :--- |
| `public static void print_suite_header(string suite_name)` | Prints `"Suite: " + suite_name`. |
| `public static void print_case_result(TestCaseResult result, bool no_color)` | Prints `[PASS]`, `[FAIL]`, or `[SKIP]` (ANSI-colored when `!no_color`), optional failure/skip message on the next line. Colored `[SKIP]` omits `(0 ms)`. |
| `public static void print_summary(TestRunSummary summary)` | Prints blank line followed by `Summary: <p> passed, <f> failed, <s> skipped (<t> total, <ms> ms)`. |

## `JsonReporter`

- `public static string render(TestRunSummary summary)` — renders formatted JSON with top-level keys `passed`, `failed`, `skipped`, `total`, `duration_ms`, and `results[]` (`suite`, `name`, `display_name`, `status`, `duration_ms`, `message`). Escapes `"`, `\`, `\n`, `\r`, and `\t`.

## `JUnitXmlReporter`

- `public static string render(TestRunSummary summary)` — renders UTF-8 JUnit XML `<testsuite name="solix-test" tests="..." failures="..." skipped="...">` with `<testcase classname="..." name="...">` entries containing `<skipped message="..." />` or `<failure message="..." />` as needed. Escapes `&`, `<`, `>`, `"`, and `'`.
