"""Canonical Codex effort names and levels shared by the watcher and UI."""

EFFORT_RANK = {
    'none': 0, 'minimal': 1, 'low': 2, 'medium': 3, 'high': 4,
    'xhigh': 5, 'max': 6, 'ultra': 7,
}


def canonical_effort(value):
    """Normalize known levels while preserving unfamiliar values for display."""
    if not isinstance(value, str):
        return value
    token = value.strip().casefold()
    return token if token in EFFORT_RANK else value


def canonical_configuration(value):
    """Migrate a previously stored level when loading it for comparison."""
    if not isinstance(value, dict) or 'effort' not in value:
        return value
    return {**value, 'effort': canonical_effort(value['effort'])}
