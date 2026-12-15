"""Shared package-version comparison helpers."""

import os

from packaging.version import InvalidVersion, Version


def update_check_disabled() -> bool:
    """Return True when NOTEBOOKLM_NO_UPDATE_CHECK opts out of PyPI version lookups."""
    value = os.environ.get("NOTEBOOKLM_NO_UPDATE_CHECK", "").strip().lower()
    return value not in ("", "0", "false", "no", "off")


def is_newer_version(current: str, latest: str) -> bool:
    """Return whether latest is newer than current under PEP 440."""
    try:
        return Version(latest) > Version(current)
    except InvalidVersion:
        return False
