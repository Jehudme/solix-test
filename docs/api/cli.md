# `TestCliParser`

> **Source:** `src/cli.slx`

`TestCliParser` uses `solix_cli.Command`, `solix_cli.Arg`, `solix_cli.CliResult`, and `solix_cli.CommandContext` to parse runner flags.

## Methods

- `public static TestOptions parse(string[] args)` — converts `args` (safely ignoring `null`) into a `List<string>` and delegates to `parse_list`.
- `static TestOptions parse_list(List<string> tokens)` — package-private helper that defines the CLI schema and executes `root_cmd.parse_and_execute(tokens, 0, "solix-test", "", SolixTestInfo::VERSION)`.

## Defined Options

| Name | Short | Long | Type | Default / Choices |
| :--- | :--- | :--- | :--- | :--- |
| `filter` | `-f` | `--filter` | `string` (flag-only) | `""` |
| `suite` | `-s` | `--suite` | `string` (flag-only) | `""` |
| `tag` | `-t` | `--tag` | `list` (flag-only, repeatable) | `[]` |
| `exclude-tag` | — | `--exclude-tag` | `list` (flag-only, repeatable) | `[]` |
| `fail-fast` | — | `--fail-fast` | `flag` (`bool`) | `false` |
| `list` | `-l` | `--list` | `flag` (`bool`) | `false` |
| `format` | — | `--format` | `string` (flag-only) | `"console"`; choices: `["console", "json", "junit"]` |
| `report` | `-o` | `--report` | `string` (flag-only) | `""` |
| `no-color` | — | `--no-color` | `flag` (`bool`) | `false` |

> [!NOTE]
> `-h` / `--help` and `-V` / `--version` are handled automatically by `solix_cli.Command`. When triggered, `options.show_help` or `options.show_version` is set to `true` and `options.help_or_version_text` contains the formatted output.
