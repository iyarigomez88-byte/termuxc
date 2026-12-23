"""Typed, read-only operations. No shell, network server or privileged access."""
from __future__ import annotations

import os
import platform
import stat
from dataclasses import dataclass
from typing import Any


class PolicyError(ValueError):
    """Rejected capability or invalid request."""


@dataclass(frozen=True)
class InventoryPolicy:
    max_entries: int = 10_000
    max_depth: int = 20

    def __post_init__(self) -> None:
        if type(self.max_entries) is not int or not 1 <= self.max_entries <= 100_000:
            raise PolicyError("max_entries must be between 1 and 100000")
        if type(self.max_depth) is not int or not 0 <= self.max_depth <= 32:
            raise PolicyError("max_depth must be between 0 and 32")


def inventory(root: str, policy: InventoryPolicy) -> dict[str, Any]:
    """Count filesystem entries under an operator-selected directory.

    Linux/Android only: descriptors and O_NOFOLLOW prevent following symlinks
    beneath the opened root. Names and file contents never enter the result.
    """
    if (not hasattr(os, "O_NOFOLLOW") or not hasattr(os, "O_DIRECTORY")
            or os.open not in os.supports_dir_fd or os.scandir not in os.supports_fd):
        raise PolicyError("this inventory backend requires Linux-compatible directory descriptors")
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | getattr(os, "O_CLOEXEC", 0)
    result: dict[str, Any] = {
        "entries": 0, "files": 0, "directories": 0, "symlinks_skipped": 0,
        "other": 0, "errors": 0, "depth_limited": 0, "boundary_skipped": 0,
        "limit_reached": False, "complete": False,
    }
    visited: set[tuple[int, int]] = set()
    root_fd = os.open(root, flags)
    try:
        device = os.fstat(root_fd).st_dev
        def scan(fd: int, depth: int) -> None:
            identity = os.fstat(fd)
            key = (identity.st_dev, identity.st_ino)
            if key in visited:
                result["boundary_skipped"] += 1
                return
            visited.add(key)
            try:
                with os.scandir(fd) as entries:
                    for entry in entries:
                        if result["entries"] >= policy.max_entries:
                            result["limit_reached"] = True
                            return
                        result["entries"] += 1
                        try:
                            info = entry.stat(follow_symlinks=False)
                            if stat.S_ISLNK(info.st_mode):
                                result["symlinks_skipped"] += 1
                            elif stat.S_ISDIR(info.st_mode):
                                result["directories"] += 1
                                if depth >= policy.max_depth:
                                    result["depth_limited"] += 1
                                    continue
                                if info.st_dev != device:
                                    result["boundary_skipped"] += 1
                                    continue
                                child_fd = os.open(entry.name, flags, dir_fd=fd)
                                try:
                                    actual = os.fstat(child_fd)
                                    if (actual.st_dev, actual.st_ino) != (info.st_dev, info.st_ino):
                                        result["boundary_skipped"] += 1
                                        continue
                                    scan(child_fd, depth + 1)
                                finally:
                                    os.close(child_fd)
                                if result["limit_reached"]:
                                    return
                            elif info.st_dev != device:
                                result["boundary_skipped"] += 1
                            elif stat.S_ISREG(info.st_mode):
                                result["files"] += 1
                            else:
                                result["other"] += 1
                        except OSError:
                            result["errors"] += 1
            except OSError:
                result["errors"] += 1
        scan(root_fd, 0)
    finally:
        os.close(root_fd)
    result["complete"] = not any(result[k] for k in (
        "limit_reached", "depth_limited", "errors", "boundary_skipped"
    ))
    result["scope"] = "reachable metadata; symlinks excluded by policy"
    return result


CATALOG = {
    "doctor": {"adapter": "local", "status": "implemented", "effect": "read_only"},
    "workspace.inventory": {"adapter": "local", "status": "implemented", "effect": "read_only"},
    "usb.inventory": {"adapter": "usb_c_bridge", "status": "planned", "effect": "read_only"},
    "git.status": {"adapter": "git", "status": "planned", "effect": "read_only"},
    "device.diagnostics": {"adapter": "termux_api", "status": "planned", "effect": "read_only"},
}


def plan(capability: str) -> dict[str, Any]:
    """Return an explicit dispatch plan, never execute it."""
    if capability not in CATALOG:
        raise PolicyError("unknown capability")
    return {"capability": capability, **CATALOG[capability],
            "executed": False, "requires_operator_selected_scope": capability != "doctor"}


def doctor() -> dict[str, Any]:
    return {"protocol": "commander/0.1", "platform": platform.system(),
            "architecture": platform.machine(),
            "termux_hint": "com.termux" in os.environ.get("PREFIX", ""),
            "network_listener": False, "arbitrary_shell": False,
            "implemented": [c for c, v in CATALOG.items() if v["status"] == "implemented"]}
