"""Unit tests for the backup summary helper."""

from __future__ import annotations

import unittest

from app import format_backup_run


class TestBackupSummary(unittest.TestCase):
    def test_formats_binary_size_and_duration(self) -> None:
        summary = format_backup_run(
            job_name="nightly-postgres-dump",
            bytes_copied=1_610_612_736,
            duration_seconds=185,
        )
        self.assertEqual(summary["job"], "nightly-postgres-dump")
        self.assertEqual(summary["size_human"], "1.5 GiB")
        self.assertEqual(summary["duration_human"], "3 minutes and 5 seconds")

    def test_handles_zero_byte_incremental_backup(self) -> None:
        summary = format_backup_run(
            job_name="hourly-wal-archive",
            bytes_copied=0,
            duration_seconds=0,
        )
        self.assertEqual(summary["size_human"], "0 Bytes")
        self.assertEqual(summary["duration_human"], "0 seconds")

    def test_rejects_blank_job_name(self) -> None:
        with self.assertRaises(ValueError):
            format_backup_run(job_name="   ", bytes_copied=1024, duration_seconds=5)

    def test_rejects_negative_metrics(self) -> None:
        with self.assertRaises(ValueError):
            format_backup_run(job_name="db-snap", bytes_copied=-1, duration_seconds=5)
        with self.assertRaises(ValueError):
            format_backup_run(job_name="db-snap", bytes_copied=1024, duration_seconds=-5)


if __name__ == "__main__":
    unittest.main()
