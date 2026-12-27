"""populate subcommand tests."""

from __future__ import annotations


def test_populate_dry_run(runner, pathx: str) -> None:
    result = runner(
        ["--var", "PATHX", "populate", "--dry-run"],
        env_extra={"PATHX": pathx},
        timeout=60,
    )
    assert result.returncode == 0


def test_populate_list_catalog(runner, pathx: str) -> None:
    result = runner(
        ["--var", "PATHX", "populate", "--list-catalog"],
        env_extra={"PATHX": pathx},
    )
    assert result.returncode == 0
    combined = result.stdout + result.stderr
    assert combined.strip() != ""


def test_populate_all_dry_run(runner, pathx: str) -> None:
    result = runner(
        ["--var", "PATHX", "populate", "--all", "--dry-run"],
        env_extra={"PATHX": pathx},
        timeout=60,
    )
    assert result.returncode == 0


def test_populate_interactive_skip_all(runner, pathx: str) -> None:
    """Skip every category interactively — should exit 0 with nothing added."""
    result = runner(
        ["--var", "PATHX", "populate"],
        env_extra={"PATHX": pathx},
        # Keep sending 's' to skip every category prompt, then one extra to be safe.
        input_text="s\ns\ns\ns\ns\ns\ns\ns\ns\ns\n",
        timeout=60,
    )
    assert result.returncode == 0
