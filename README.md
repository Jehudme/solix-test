# solix-test

JUnit 5-inspired testing framework for Solix (`package solix_test;`). Powered by Solix's attribute system, `@EntryPoint(priority = 100)`, runtime reflection builtins, and [`solix-cli`](https://github.com/Jehudme/solix-cli) for runner CLI option parsing.

## Install via `manifest.yaml`

Add `solix_test` to your project's `test` profile (leave `entrypoint` unset or keep `main` at default priority `0` so `solix_test`'s `@EntryPoint(priority = 100)` runs automatically):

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
        version: "4.0.1"
        profile: release
        visibility: public
        github: "Jehudme/solix-standart"
      solix_test:
        version: "0.1.0"
        profile: release
        github: "Jehudme/solix-test"
```

## Quick Example

```solix
package my_app.tests;

import solix_test.*;

@TestSuite("Arithmetic")
public class MathTests {
    @BeforeAll
    public static void setup_all() {
        // runs once before all tests in MathTests
    }

    @Test
    @Tag("fast")
    @DisplayName("adds two integers")
    public static void test_add() {
        Assert::eq(2 + 2, 4);
    }

    @Test
    @ExpectThrows<NullPointerException>
    public static void test_throws_npe() {
        throw new NullPointerException("boom");
    }

    @Test
    @Disabled("waiting on feature")
    public static void test_pending() {
        Assert::fail("should be skipped");
    }
}
```

## CLI Flags (via `solix-cli`)

| Flag | Description |
| :--- | :--- |
| `--filter <text>` | Run tests whose method name or `@DisplayName` contains `<text>` |
| `--suite <name>` | Run tests in matching `@TestSuite` / class name |
| `--tag <tag>` | Include tests with matching `@Tag` (repeatable) |
| `--exclude-tag <tag>` | Exclude tests with matching `@Tag` (repeatable) |
| `--fail-fast` | Stop execution after the first failure |
| `--list` | Print discovered tests without executing them |
| `--format <console\|json\|junit>` | Output format (default: `console`) |
| `--report <path>` | Write JSON or JUnit XML report to file |
| `--no-color` | Disable ANSI colors in console output |
| `--help` / `--version` | Show usage or version information |

## Development & Self-Testing

`solix-test` verifies itself with a two-tier bootstrap strategy:

```bash
# Tier 1: standalone bootstrap harness (does not rely on @Test discovery)
solix test

# Tier 2: external consumer fixture projects (asserts exit codes 0/1, diffs, filters, JSON/JUnit)
python3 scripts/run_e2e.py
```

See [RELEASE.md](RELEASE.md) for releasing new versions.
