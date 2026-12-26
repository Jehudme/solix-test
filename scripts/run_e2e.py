#!/usr/bin/env python3
"""Tier 2 end-to-end test runner for solix-test consumer fixture projects."""

from pathlib import Path
import json
import os
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

REPO_ROOT = Path(__file__).resolve().parent.parent
FIXTURES_DIR = REPO_ROOT / "fixtures"
GLOBAL_PKG_DIR = Path.home() / ".solix" / "packages"


def build_fixture(name: str, pkg_dir: Path) -> None:
    fixture_dir = FIXTURES_DIR / name
    build_cmd = ["solix", "build", str(fixture_dir), "--profile", "test", "--pkg-dir", str(pkg_dir)]
    build_proc = subprocess.run(build_cmd, text=True, capture_output=True)
    if build_proc.returncode != 0:
        raise AssertionError(
            f"Fixture '{name}' failed to build:\nSTDOUT:\n{build_proc.stdout}\nSTDERR:\n{build_proc.stderr}"
        )


def sync_built_solix_test(pkg_dir: Path) -> None:
    built_pkg = REPO_ROOT / "build" / "release" / "solix_test.slxp"
    if not built_pkg.is_file():
        raise AssertionError(f"Expected built package at {built_pkg}")
    target_dir = pkg_dir / "solix_test-release@0.1.0"
    target_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(built_pkg, target_dir / "solix_test.slxp")


def prepare_pkg_dir(temp_root: Path) -> Path:
    pkg_dir = temp_root / "packages"
    pkg_dir.mkdir(parents=True, exist_ok=True)
    if GLOBAL_PKG_DIR.is_dir():
        for entry in GLOBAL_PKG_DIR.iterdir():
            if entry.name.startswith("solix_test-"):
                continue
            dest = pkg_dir / entry.name
            if not dest.exists():
                os.symlink(entry, dest)
    return pkg_dir


def run_fixture(name: str, pkg_dir: Path, extra_args: list[str] | None = None) -> subprocess.CompletedProcess[str]:
    fixture_dir = FIXTURES_DIR / name
    run_cmd = ["solix", "run", str(fixture_dir), "--profile", "test", "--pkg-dir", str(pkg_dir)]
    if extra_args:
        run_cmd.append("--")
        run_cmd.extend(extra_args)
    return subprocess.run(run_cmd, text=True, capture_output=True)


def main() -> int:
    with tempfile.TemporaryDirectory(prefix="solix_test_e2e_") as temp_dir_name:
        pkg_dir = prepare_pkg_dir(Path(temp_dir_name))

        build_fixture("pass_suite", pkg_dir)
        sync_built_solix_test(pkg_dir)

        # 1. pass_suite: exit 0, lifecycle hooks run in order, @ExpectThrows, @Disabled, @Tag, @Order.
        pass_proc = run_fixture("pass_suite", pkg_dir, ["--no-color"])
        if pass_proc.returncode != 0:
            print(f"FAIL pass_suite exit={pass_proc.returncode}\nSTDOUT:\n{pass_proc.stdout}\nSTDERR:\n{pass_proc.stderr}")
            return 1
        assert "Summary: 3 passed, 0 failed, 1 skipped (4 total" in pass_proc.stdout, pass_proc.stdout
        assert "HOOK:before_all" in pass_proc.stdout, pass_proc.stdout
        assert "HOOK:before_each" in pass_proc.stdout, pass_proc.stdout
        assert "HOOK:after_each" in pass_proc.stdout, pass_proc.stdout
        assert "HOOK:after_all" in pass_proc.stdout, pass_proc.stdout
        print("[PASS] pass_suite")

        # 2. pass_suite --tag fast --format json
        json_proc = run_fixture("pass_suite", pkg_dir, ["--tag", "fast", "--format", "json"])
        if json_proc.returncode != 0:
            print(f"FAIL pass_suite json exit={json_proc.returncode}\n{json_proc.stdout}\n{json_proc.stderr}")
            return 1
        json_start = json_proc.stdout.find("{")
        payload = json.loads(json_proc.stdout[json_start:])
        assert payload["passed"] == 1 and payload["failed"] == 0, payload
        print("[PASS] pass_suite (--tag fast --format json)")

        # 3. pass_suite --format junit
        junit_proc = run_fixture("pass_suite", pkg_dir, ["--format", "junit"])
        if junit_proc.returncode != 0:
            print(f"FAIL pass_suite junit exit={junit_proc.returncode}\n{junit_proc.stdout}\n{junit_proc.stderr}")
            return 1
        xml_start = junit_proc.stdout.find("<?xml")
        root = ET.fromstring(junit_proc.stdout[xml_start:])
        assert root.attrib["tests"] == "4" and root.attrib["failures"] == "0" and root.attrib["skipped"] == "1", root.attrib
        print("[PASS] pass_suite (--format junit)")

        # 4. pass_suite --list
        list_proc = run_fixture("pass_suite", pkg_dir, ["--list", "--filter", "add"])
        if list_proc.returncode != 0:
            print(f"FAIL pass_suite list exit={list_proc.returncode}\n{list_proc.stdout}\n{list_proc.stderr}")
            return 1
        assert "adds two integers" in list_proc.stdout, list_proc.stdout
        print("[PASS] pass_suite (--list --filter add)")

        # 5. empty filter: exits 0 with warning
        empty_proc = run_fixture("pass_suite", pkg_dir, ["--filter", "does_not_exist_xyz"])
        if empty_proc.returncode != 0:
            print(f"FAIL empty filter exit={empty_proc.returncode}\n{empty_proc.stdout}\n{empty_proc.stderr}")
            return 1
        assert "No matching tests found" in empty_proc.stdout, empty_proc.stdout
        print("[PASS] empty filter")

        build_fixture("fail_suite", pkg_dir)
        sync_built_solix_test(pkg_dir)

        # 6. fail_suite: must exit 1 and report failure details
        fail_proc = run_fixture("fail_suite", pkg_dir, ["--no-color"])
        if fail_proc.returncode != 1:
            print(f"FAIL fail_suite expected exit 1, got {fail_proc.returncode}\nSTDOUT:\n{fail_proc.stdout}\nSTDERR:\n{fail_proc.stderr}")
            return 1
        assert "Summary: 0 passed, 2 failed, 0 skipped (2 total" in fail_proc.stdout, fail_proc.stdout
        assert "expected 5, got 4" in fail_proc.stdout, fail_proc.stdout
        assert "Expected exception" in fail_proc.stdout, fail_proc.stdout
        print("[PASS] fail_suite")

        # 7. fail_suite --fail-fast: stops after first failure
        ff_proc = run_fixture("fail_suite", pkg_dir, ["--no-color", "--fail-fast"])
        if ff_proc.returncode != 1:
            print(f"FAIL fail_suite --fail-fast expected exit 1, got {ff_proc.returncode}\n{ff_proc.stdout}\n{ff_proc.stderr}")
            return 1
        assert "Summary: 0 passed, 1 failed, 0 skipped (1 total" in ff_proc.stdout, ff_proc.stdout
        print("[PASS] fail_suite (--fail-fast)")

    print("All Tier 2 E2E fixtures PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
