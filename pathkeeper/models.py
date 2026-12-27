from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import StrEnum
from pathlib import Path


class Scope(StrEnum):
    SYSTEM = "system"
    USER = "user"
    ALL = "all"

    @classmethod
    def from_value(cls, value: str) -> Scope:
        return cls(value)


@dataclass(frozen=True)
class PathSnapshot:
    system_path: list[str]
    user_path: list[str]
    system_path_raw: str
    user_path_raw: str
    system_env_vars: dict[str, str] = field(default_factory=dict)
    user_env_vars: dict[str, str] = field(default_factory=dict)

    def entries_for_scope(self, scope: Scope) -> list[str]:
        if scope is Scope.SYSTEM:
            return list(self.system_path)
        if scope is Scope.USER:
            return list(self.user_path)
        return [*self.system_path, *self.user_path]

    def raw_for_scope(self, scope: Scope) -> str:
        if scope is Scope.SYSTEM:
            return self.system_path_raw
        if scope is Scope.USER:
            return self.user_path_raw
        if self.system_path_raw and self.user_path_raw:
            return f"{self.system_path_raw};{self.user_path_raw}"
        return self.system_path_raw or self.user_path_raw

    def with_scope_entries(
        self, scope: Scope, entries: list[str], raw: str
    ) -> PathSnapshot:
        if scope is Scope.SYSTEM:
            return PathSnapshot(
                entries,
                list(self.user_path),
                raw,
                self.user_path_raw,
                dict(self.system_env_vars),
                dict(self.user_env_vars),
            )
        if scope is Scope.USER:
            return PathSnapshot(
                list(self.system_path),
                entries,
                self.system_path_raw,
                raw,
                dict(self.system_env_vars),
                dict(self.user_env_vars),
            )
        raise ValueError("Cannot replace all scopes at once")

    def env_vars_for_scope(self, scope: Scope) -> dict[str, str]:
        if scope is Scope.SYSTEM:
            return dict(self.system_env_vars)
        if scope is Scope.USER:
            return dict(self.user_env_vars)
        combined = dict(self.system_env_vars)
        combined.update(self.user_env_vars)
        return combined

    def with_scope_env_vars(
        self, scope: Scope, env_vars: dict[str, str]
    ) -> PathSnapshot:
        if scope is Scope.SYSTEM:
            return PathSnapshot(
                list(self.system_path),
                list(self.user_path),
                self.system_path_raw,
                self.user_path_raw,
                dict(env_vars),
                dict(self.user_env_vars),
            )
        if scope is Scope.USER:
            return PathSnapshot(
                list(self.system_path),
                list(self.user_path),
                self.system_path_raw,
                self.user_path_raw,
                dict(self.system_env_vars),
                dict(env_vars),
            )
        raise ValueError("Cannot replace all scopes at once")


@dataclass(frozen=True)
class BackupRecord:
    version: int
    timestamp: datetime
    hostname: str
    os_name: str
    tag: str
    note: str
    system_path: list[str]
    user_path: list[str]
    system_path_raw: str
    user_path_raw: str
    system_env_vars: dict[str, str] = field(default_factory=dict)
    user_env_vars: dict[str, str] = field(default_factory=dict)
    source_file: Path | None = None
    variable: str = "PATH"

    def to_dict(self) -> dict[str, object]:
        return {
            "version": self.version,
            "variable": self.variable,
            "timestamp": self.timestamp.isoformat().replace("+00:00", "Z"),
            "hostname": self.hostname,
            "os": self.os_name,
            "tag": self.tag,
            "note": self.note,
            "system_path": self.system_path,
            "user_path": self.user_path,
            "system_path_raw": self.system_path_raw,
            "user_path_raw": self.user_path_raw,
            "system_env_vars": dict(self.system_env_vars),
            "user_env_vars": dict(self.user_env_vars),
        }

    @property
    def snapshot(self) -> PathSnapshot:
        return PathSnapshot(
            system_path=list(self.system_path),
            user_path=list(self.user_path),
            system_path_raw=self.system_path_raw,
            user_path_raw=self.user_path_raw,
            system_env_vars=dict(self.system_env_vars),
            user_env_vars=dict(self.user_env_vars),
        )


@dataclass(frozen=True)
class DiagnosticEntry:
    index: int
    value: str
    scope: Scope
    exists: bool
    is_dir: bool
    is_duplicate: bool
    duplicate_of: int | None
    is_empty: bool
    has_unexpanded_vars: bool
    expanded_value: str
    executables: list[str] = field(default_factory=list)
    likely_missing_separator: bool = False


@dataclass(frozen=True)
class DiagnosticSummary:
    total: int
    valid: int
    invalid: int
    duplicates: int
    empty: int
    files: int
    missing_separators: int = 0
    warnings: tuple[str, ...] = ()


@dataclass(frozen=True)
class DiagnosticReport:
    entries: list[DiagnosticEntry]
    summary: DiagnosticSummary
    os_name: str
    path_length: int


@dataclass(frozen=True)
class PathDiff:
    added: list[str]
    removed: list[str]
    reordered: list[str]


@dataclass(frozen=True)
class CleanupResult:
    original: list[str]
    cleaned: list[str]
    removed_duplicates: list[str]
    removed_invalid: list[str]
    removed_empty: list[str]


@dataclass(frozen=True)
class TruncatedPathCandidate:
    path: str
    source: str


@dataclass(frozen=True)
class TruncatedPathRepair:
    display_index: int
    scope_index: int
    scope: Scope
    value: str
    candidates: list[TruncatedPathCandidate]


@dataclass(frozen=True)
class CatalogTool:
    name: str
    category: str
    os_name: str
    patterns: list[str]
    executables: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class PopulateMatch:
    name: str
    category: str
    path: str
    found_executables: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class RuntimePathEntry:
    """A PATH entry annotated with whether it came from the persisted PATH."""

    value: str
    persisted: bool
    scope: Scope | None  # None when the entry is runtime-only


@dataclass
class EditSessionState:
    original: list[str]
    current: list[str]
    history: list[list[str]] = field(default_factory=list)
