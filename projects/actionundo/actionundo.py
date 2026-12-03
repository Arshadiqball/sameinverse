"""actionundo — step backward through stored inverse actions."""
from __future__ import annotations


def log_action(log: list[dict], action: str, inverse: str) -> None:
    if not action.strip() or not inverse.strip():
        raise ValueError("action and inverse required")
    log.append({"action": action.strip(), "inverse": inverse.strip()})


def undo(log: list[dict]) -> str:
    if not log:
        raise IndexError("nothing to undo")
    return log.pop()["inverse"]
