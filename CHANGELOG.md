# Changelog
All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.2.0] - 2026-12-27
### Added
- `pathkeeper backups health` reports the last successful and automatic checks, retained dates, unreadable files, empty snapshots and missing Windows system PATHs. Checks count even when PATH is unchanged.

### Fixed
- Continue tool discovery when an executable times out or emits undecodable version output.
- Honor `PATHKEEPER_HOME` and isolate `--var` histories so compatibility tests cannot fill or prune the real PATH history. Reject restores across labeled variables. Older unlabeled backups still count as PATH, so review any old test snapshots before restoring.
- Restore by list number selects the same snapshot as show and diff. Backups made in the same second are ordered by their recorded timestamps.
- Preserve Windows helper variables and their references when deduplicating in the CLI and GUI. Apply the same cross-scope cleanup shown in the GUI preview.
- Show duplicate removals in previews without reporting unrelated entries as reordered. Restore previews identify the selected file and changes to helper variables.
- `pathkeeper backups list` works from a git clone, without the `pytable-formatter` package.
- Duplicate detection treats PATH entries that differ only by quotes or trailing slashes as the same directory.

### Changed
- The homepage sets a content security policy and suppresses referrer information.
- README explains how to run from a git clone with only the standard library

## [0.1.4] - 2026-05-19
### Added
- Support `--var` flag for targeting variables other than PATH for test and dry run scenarios

## [0.1.3] - 2026-03-29
### Added
- Locate command to find commands that should be on the path but aren't

## [0.1.2] - 2026-03-25
### Added
- Split long feature for splitting up a PATH that is too long into 2 variables
- Baseline populate for rare case of losing common OS folders

### Fixed
- Windows schedule installer works without admin rights
- False report of "Unresolvable variables for SYSTEMROOT"
- Callback races in tkinter gui

## [0.1.1] - 2026-03-24
### Added
- Application created

[0.2.0]: https://github.com/matthewdeanmartin/pathkeeper/compare/v0.1.4...v0.2.0
[0.1.4]: https://github.com/matthewdeanmartin/pathkeeper/compare/v0.1.3...v0.1.4
[0.1.3]: https://github.com/matthewdeanmartin/pathkeeper/compare/v0.1.2...v0.1.3
[0.1.2]: https://github.com/matthewdeanmartin/pathkeeper/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/matthewdeanmartin/pathkeeper/releases/tag/v0.1.1
