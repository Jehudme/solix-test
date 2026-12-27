# Changelog

All notable changes to `solix-test` are documented in this file.

## [0.1.1] - 2026-12-26

### Changed
- Marked `solix` dependency as `visibility: private` and restricted internal runner `List<...>` fields/helpers to package-private so downstream projects never inherit `solix-test`'s `solix` version pin.

## [0.1.0] - 2026-12-26

### Added
- JUnit 5-inspired annotations: `@Test`, `@TestSuite`, `@DisplayName`, `@Disabled`, `@Tag` (repeatable), `@BeforeAll`, `@AfterAll`, `@BeforeEach`, `@AfterEach`, `@ExpectThrows<T : Exception>`, and `@Order`.
- `Assert` helpers for primitive/string/reference equality, float approximate equality, booleans, null checks, array equality, and `fail`.
- `solix-cli`-backed runner CLI supporting `--filter`, `--suite`, `--tag`, `--exclude-tag`, `--fail-fast`, `--list`, `--format`, `--report`, `--no-color`, `--help`, and `--version`.
- Reflection-based test discovery and lifecycle execution via `@EntryPoint(priority = 100)`.
- Console, JSON, and JUnit XML reporters.
- Two-tier bootstrap verification (standalone `TestRunner` + external consumer E2E fixtures).
