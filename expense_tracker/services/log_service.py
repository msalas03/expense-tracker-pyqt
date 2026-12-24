from __future__ import annotations

import sys


def _log_err(context: str, err: Exception) -> None:
    """Best-effort stderr logging; never raises."""
    try:
        print(f"[ExpenseTrackerGUI] {context}: {err}", file=sys.stderr)
    except OSError:
        pass