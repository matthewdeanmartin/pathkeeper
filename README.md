# pathkeeper

[Product page](https://matthewdeanmartin.github.io/pathkeeper/)

`pathkeeper` is a typed Python CLI for backing up, inspecting, diagnosing, restoring, and repairing the PATH environment
variable. When a bad installer, shell tweak, or system tool mangles PATH, pathkeeper gives you a reliable way to
recover.

![Pathkeeper Doctor reporting one duplicate PATH entry and one missing directory alongside the suggested repairs](https://raw.githubusercontent.com/matthewdeanmartin/pathkeeper/main/docs/images/path-doctor.png)

## Installation

```bash
pipx install pathkeeper
```

Or any other global installation method.

### Run from a git clone, without installing

This needs only Python and tkinter: no pip, no virtual environment and no access to PyPI.

```bash
git clone https://github.com/matthewdeanmartin/pathkeeper.git
cd pathkeeper
python -m pathkeeper gui
```

No git? Use **Code > Download ZIP** on GitHub, unzip it, and run the last command in that folder.

`pipx` and `pip` also install packages for tidier tables and help. A clone works without them.

## Quick start

```bash
# Interactive menu
pathkeeper

# GUI
pathkeeper gui
```

## Scenarios

### Diagnose your PATH

```bash
# Checklist view — shows every check with PASS / FAIL / WARN
pathkeeper doctor

# Same, with plain-language explanation for each finding
pathkeeper doctor --explain

# Full entry listing with status markers
pathkeeper inspect

# Show only invalid (missing / not-a-directory) entries
pathkeeper inspect --only-invalid

# Show only duplicate entries
pathkeeper inspect --only-dupes

# JSON output (machine-readable)
pathkeeper doctor --json
pathkeeper inspect --json
```

### Back up and restore

```bash
# Create a backup (skips if content is unchanged)
pathkeeper backup

# Always create a backup, even if nothing changed
pathkeeper backup --force

# Attach a note
pathkeeper backup --note "before installing toolchain"

# Preview what would be backed up
pathkeeper backup --dry-run

# List recent backups
pathkeeper backups list

# Check recent activity, historical coverage, and suspicious files
pathkeeper backups health

# Inspect a specific backup
pathkeeper backups show          # pick interactively
pathkeeper backups show 2        # backup #2 from the list

# Compare a backup against the live PATH
pathkeeper diff-current          # latest backup vs current
pathkeeper diff-current 2        # backup #2 vs current
pathkeeper diff-current 2025-03-05   # timestamp prefix vs current

# Compare two backups against each other
pathkeeper diff 1 2

# Restore a backup
pathkeeper restore 2025-03-05T14-30-00 --dry-run  # preview
pathkeeper restore 2025-03-05T14-30-00             # apply
pathkeeper restore 2 --scope user                  # user PATH only
```

**Backup health.** `pathkeeper backups health` reports the latest successful check
and automatic check, including runs that skipped an unchanged snapshot. Tracking
begins with the first backup check after upgrading. Coverage shows the oldest
and newest readable snapshots in UTC. Gaps can mean PATH stayed unchanged.
The command exits with status 1 if there are no readable snapshots, a file
cannot be read, a snapshot is empty, or a Windows PATH has no system entries.
Review warnings before restoring. The report never moves or deletes files.

**Separate histories.** Set `PATHKEEPER_HOME` to override the default
`~/.pathkeeper` data directory. Each alternate variable has its own history.
For example, use `pathkeeper --var PATHX backups list` after
`pathkeeper --var PATHX backup`. Older snapshots lack a variable label and
are treated as PATH backups. If you used `--var` with older versions, review
your history for test data before restoring. Move confirmed test files outside
the backups directory. Use the full filename to pin a restore to a particular
snapshot if new automatic backups may change the numbering.

### Clean up PATH

```bash
# Remove duplicates and invalid entries (preview first)
pathkeeper dedupe --dry-run
pathkeeper dedupe

# Remove duplicates only (keep invalid entries)
pathkeeper dedupe --no-remove-invalid

# Repair likely truncated entries (setx damage, etc.)
pathkeeper repair-truncated --dry-run
pathkeeper repair-truncated

# Windows: shorten PATH itself by moving tail segments into helper variables
pathkeeper split-long --dry-run
pathkeeper split-long --force
pathkeeper split-long --var-prefix DEV_PATHS
```

### Discover and add tools

```bash
# Preview what would be added
pathkeeper populate --dry-run

# Interactive selection by category
pathkeeper populate

# Add everything found
pathkeeper populate --all

# Add only a specific category
pathkeeper populate --category python

# Show the tool catalog
pathkeeper populate --list-catalog
```

### Inspect shadows and runtime additions

```bash
# Show executables that shadow each other across PATH directories
pathkeeper shadow

# Show PATH entries injected at runtime (not from registry / rc files)
pathkeeper runtime-entries
```

### Find an executable

```bash
# Find an executable anywhere on the computer (fancy 'which')
pathkeeper locate python

# Find all occurrences
pathkeeper locate python --all

# Windows: search a specific drive
pathkeeper locate python --drive D:\
```

### Edit PATH directly

```bash
# Interactive staged editor
pathkeeper edit

# Add / remove / move entries non-interactively
pathkeeper edit --add "/usr/local/newbin" --dry-run
pathkeeper edit --add "/usr/local/newbin" --force
pathkeeper edit --remove "/usr/local/oldbin"
pathkeeper edit --move "/usr/local/bin" --position 1
```

### Automate backups

```bash
# Install a scheduled backup task (Task Scheduler / launchd / systemd)
pathkeeper schedule install
pathkeeper schedule install --trigger logon   # Windows per-user logon task
pathkeeper schedule status
pathkeeper schedule remove

# Or inject a backup command into your shell startup file
pathkeeper shell-startup
pathkeeper shell-startup --shell bash --dry-run
pathkeeper shell-startup --remove
```

### Verify your installation

```bash
# Run pathkeeper's own health checks (useful when reporting bugs)
pathkeeper selfcheck
```

______________________________________________________________________

## What it checks

`pathkeeper doctor` runs a checklist that includes:

- Duplicate entries
- Missing / invalid directories
- Files in PATH (not directories)
- Empty entries (stray separators)
- Missing separators (glued paths like `/usr/local/bin/usr/bin`)
- Unresolvable variables (`%FOO%` / `$FOO` that are not defined)
- PATH length (Windows: setx 2047-char limit, registry 32767-char limit)
- setx truncation sentinel (PATH exactly 1023 or 1024 chars — classic damage sign)

______________________________________________________________________

## Project Links

- [GitHub](https://github.com/matthewdeanmartin/pathkeeper)
- [PyPI](https://pypi.org/project/pathkeeper/)
- [Documentation](https://pathkeeper.readthedocs.io/en/latest/)
- [Bug Tracker](https://github.com/matthewdeanmartin/pathkeeper/issues)
- [Change Log](https://github.com/matthewdeanmartin/pathkeeper/blob/main/CHANGELOG.md)
