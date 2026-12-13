"""Format raw backup job metrics into operator-readable status summaries."""

from __future__ import annotations

import datetime as dt
import json
from typing import Any

import humanize


def format_backup_run(
    job_name: str,
    bytes_copied: int,
    duration_seconds: int,
) -> dict[str, Any]:
    """Return a structured summary with human-readable transfer size and duration."""
    cleaned_name = job_name.strip()
    if not cleaned_name:
        raise ValueError("job_name must not be empty")
    if bytes_copied < 0:
        raise ValueError("bytes_copied must be zero or positive")
    if duration_seconds < 0:
        raise ValueError("duration_seconds must be zero or positive")

    elapsed = dt.timedelta(seconds=duration_seconds)
    return {
        "job": cleaned_name,
        "bytes_copied": bytes_copied,
        "size_human": humanize.naturalsize(bytes_copied, binary=True),
        "duration_seconds": duration_seconds,
        "duration_human": humanize.precisedelta(elapsed, minimum_unit="seconds"),
    }


def main() -> None:
    sample = format_backup_run(
        job_name="nightly-postgres-dump",
        bytes_copied=1_610_612_736,
        duration_seconds=185,
    )
    print(json.dumps(sample, indent=2))


if __name__ == "__main__":
    main()
