from copy import deepcopy
from typing import Any

_LATEST_RESUME: dict[str, Any] | None = None


def remember_resume(resume: dict[str, Any]) -> None:
    global _LATEST_RESUME
    _LATEST_RESUME = deepcopy(resume)


def get_latest_resume() -> dict[str, Any] | None:
    if _LATEST_RESUME is None:
        return None
    return deepcopy(_LATEST_RESUME)
