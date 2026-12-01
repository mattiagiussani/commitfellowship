"""Validate state edges from the CommitFellowship collaboration protocol."""


_ALLOWED_TARGETS = {
    "READY": {"IN_PROGRESS"},
    "IN_PROGRESS": {"IMPLEMENTED", "WAITING_FEEDBACK", "BLOCKED", "PAUSED"},
    "WAITING_FEEDBACK": {"IN_PROGRESS", "REVIEW", "BLOCKED"},
    "BLOCKED": {"IN_PROGRESS", "READY", "WAITING_FEEDBACK"},
    "IMPLEMENTED": {"REVIEW"},
    "REVIEW": {"REVIEWED", "CHANGES_REQUESTED", "WAITING_FEEDBACK", "PAUSED"},
    "CHANGES_REQUESTED": {"IN_PROGRESS"},
    "REVIEWED": {"DONE", "CHANGES_REQUESTED"},
}
_PAUSE_ORIGINS = {"IN_PROGRESS", "REVIEW"}


def is_allowed(current: str, target: str, previous: str | None = None) -> bool:
    """Return whether the protocol permits this edge between canonical states."""
    if current == "PAUSED":
        return target in _PAUSE_ORIGINS and target == previous

    return target in _ALLOWED_TARGETS.get(current, ())
