# Release Guide

`solix-test` uses GitHub Actions ([`.github/workflows/release.yml`](.github/workflows/release.yml)) to build, verify, and publish versioned `.slxp` archives whenever a `vX.Y.Z` tag is pushed.

## Pre-Release Checklist

1. Update `configuration.version` in `manifest.yaml` to match the target SemVer version (`X.Y.Z`).
2. Add release notes under `## [X.Y.Z]` in `CHANGELOG.md`.
3. Verify locally:
   ```bash
   solix build --profile release
   solix test
   python3 scripts/run_e2e.py
   ```
4. Commit with a Conventional Commit message (`chore(release): prepare vX.Y.Z`).

## Tag & Publish

```bash
git tag -a vX.Y.Z -m "solix-test vX.Y.Z"
git push origin main --tags
```

The release workflow publishes `solix_test-X.Y.Z-release.slxp` as a GitHub Release asset on `Jehudme/solix-test`.
