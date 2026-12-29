"""Find duplicate keys in the hub's hand-edited JSON files.

Python's json module, like most JSON parsers, silently keeps the last value
when an object repeats a key, so a copy-pasted entry can overwrite another
without any error (see https://github.com/crowdsecurity/hub/issues/1464).
"""

import json
from collections.abc import Iterable
from pathlib import Path
from typing import Any

DEFAULT_GLOBS = ("taxonomy/*.json", "blockers/*.json")


def check_text(text: str) -> list[str]:
    """Return one message per problem found in a JSON document, or an empty list."""
    duplicates: list[str] = []

    def keep_pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        obj: dict[str, Any] = {}
        for key, value in pairs:
            if key in obj:
                duplicates.append(key)
            obj[key] = value
        return obj

    try:
        json.loads(text, object_pairs_hook=keep_pairs)
    except json.JSONDecodeError as e:
        return [f"invalid JSON: {e}"]
    return [f"duplicate key {key!r}" for key in duplicates]


def default_paths(root: Path) -> list[Path]:
    return sorted(p for pattern in DEFAULT_GLOBS for p in root.glob(pattern))


def check_files(paths: Iterable[Path]) -> int:
    """Print the problems found in each file and return how many there were."""
    problems = 0
    for path in paths:
        for message in check_text(path.read_text()):
            print(f"{path}: {message}")
            problems += 1
    return problems
