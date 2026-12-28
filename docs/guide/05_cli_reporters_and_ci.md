# 05. CLI, Reporters & CI

`solix-test` parses command-line flags using `solix-cli` and supports human-readable console output as well as machine-readable JSON and JUnit XML reports.

## Complete CLI Reference

| Flag | Short | Default | Description |
| :--- | :--- | :--- | :--- |
| `--filter <text>` | `-f` | `""` | Substring match against `full_name`, `short_name`, or `display_name`. |
| `--suite <name>` | `-s` | `""` | Substring match against suite display name / class name. |
| `--tag <tag>` | `-t` | `[]` | Include tests matching **any** given tag (repeatable). |
| `--exclude-tag <tag>` | — | `[]` | Exclude tests matching **any** given tag (repeatable). |
| `--fail-fast` | — | `false` | Abort remaining tests and suites after the first failure. |
| `--list` | `-l` | `false` | Print discovered matching tests without executing them. |
| `--format <fmt>` | — | `console` | Output format: `console`, `json`, or `junit`. |
| `--report <path>` | `-o` | `""` | Write report output to a file. |
| `--no-color` | — | `false` | Disable ANSI escape codes in console output. |
| `--help` | `-h` | — | Show CLI help and exit `0`. |
| `--version` | `-V` | — | Show `SolixTestInfo::VERSION` and exit `0`. |

## Exit Codes

| Code | Meaning |
| :--- | :--- |
| `0` | All executed tests passed (or `--help`, `--version`, `--list` succeeded). |
| `1` | At least one test, `@BeforeAll`, `@AfterEach`, or `@AfterAll` hook failed. |
| `2` | Invalid CLI arguments (e.g. unknown flag or invalid `--format` choice). |

## Reports in CI

```bash
# Write JUnit XML for GitHub Actions / GitLab / Jenkins
solix test -- --format junit --report build/test-results.xml

# Write JSON report while keeping console output on stdout
solix test -- --report build/test-results.json

# Disable ANSI colors for plain-text logs
solix test -- --no-color --fail-fast
```

> [!WARNING]
> When `--report <path>` is passed with `--format console` (the default) **or** `--format json`, the file is written as **JSON**. Only `--format junit` writes JUnit XML to `--report`.

> [!NOTE]
> If zero tests match your filters, `solix-test` prints `Warning: No matching tests found.` and still exits `0`. Check report `tests`/`total` counts in CI if an empty test run should fail.
