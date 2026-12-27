from __future__ import annotations

from collections import Counter

from pathkeeper.core.diagnostics import canonicalize_entry
from pathkeeper.models import PathDiff


def compute_diff(original: list[str], updated: list[str], os_name: str) -> PathDiff:
    def occurrences(entries: list[str]) -> list[tuple[str, int]]:
        counts: Counter[str] = Counter()
        keys = []
        for item in entries:
            key = canonicalize_entry(item, os_name)
            counts[key] += 1
            keys.append((key, counts[key]))
        return keys

    before = dict(zip(occurrences(original), original, strict=True))
    after = dict(zip(occurrences(updated), updated, strict=True))
    added = [item for key, item in after.items() if key not in before]
    removed = [item for key, item in before.items() if key not in after]
    # Insertions and removals alone do not reorder the surviving entries.
    old_order = [key for key in before if key in after]
    new_order = [key for key in after if key in before]
    reordered = [after[b] for a, b in zip(old_order, new_order, strict=True) if a != b]
    return PathDiff(added=added, removed=removed, reordered=reordered)


def render_diff(diff: PathDiff) -> str:
    lines: list[str] = []
    if diff.added:
        lines.append("Added:")
        lines.extend(f"  + {entry}" for entry in diff.added)
    if diff.removed:
        lines.append("Removed:")
        lines.extend(f"  - {entry}" for entry in diff.removed)
    if diff.reordered:
        lines.append("Reordered:")
        lines.extend(f"  ~ {entry}" for entry in diff.reordered)
    return "\n".join(lines) if lines else "No changes."
