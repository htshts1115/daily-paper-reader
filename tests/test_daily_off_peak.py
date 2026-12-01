from datetime import date, datetime, timedelta, timezone
import unittest
from unittest.mock import patch

from scripts import daily_off_peak


BEIJING = daily_off_peak.BEIJING
REQUIRED = timedelta(minutes=105)


class DailyOffPeakTest(unittest.TestCase):
    @patch.object(daily_off_peak, "is_scheduled_day", return_value=True)
    def test_defers_delayed_run_until_evening(self, _):
        now = datetime(2026, 12, 1, 9, 26, tzinfo=timezone.utc)
        start, _ = daily_off_peak.off_peak_window(now, REQUIRED)
        self.assertEqual(start, datetime(2026, 12, 1, 18, tzinfo=BEIJING))

    @patch.object(daily_off_peak, "is_scheduled_day", return_value=True)
    def test_requires_time_for_the_whole_pipeline_before_peak(self, _):
        cases = (
            ((7, 15, 0), (7, 15)),
            ((7, 15, 1), (18, 0)),
            ((9, 0, 0), (18, 0)),
            ((12, 0, 0), (18, 0)),
            ((13, 59, 59), (18, 0)),
            ((14, 0, 0), (18, 0)),
            ((18, 0, 0), (18, 0)),
        )
        for trigger, expected in cases:
            with self.subTest(trigger=trigger):
                now = datetime(2026, 12, 1, *trigger, tzinfo=BEIJING)
                start, _ = daily_off_peak.off_peak_window(now, REQUIRED)
                self.assertEqual(start, datetime(2026, 12, 1, *expected, tzinfo=BEIJING))

    @patch.object(daily_off_peak, "is_scheduled_day", side_effect=lambda day: day == date(2026, 12, 4))
    def test_weekend_is_skipped_and_friday_stops_before_midnight(self, _):
        friday = datetime(2026, 12, 4, 18, tzinfo=BEIJING)
        self.assertEqual(daily_off_peak.off_peak_window(friday, REQUIRED), (friday, friday + timedelta(hours=6)))
        self.assertIsNone(daily_off_peak.off_peak_window(friday.replace(hour=23), REQUIRED))
        self.assertIsNone(daily_off_peak.off_peak_window(friday + timedelta(days=1), REQUIRED))

    @patch.object(daily_off_peak, "is_scheduled_day", return_value=True)
    def test_morning_delay_can_wait_across_two_jobs(self, _):
        now = datetime(2026, 12, 1, 7, 30, tzinfo=BEIJING)

        class Clock(datetime):
            @classmethod
            def now(cls, tz=None):
                return now.astimezone(tz)

        def advance(seconds):
            nonlocal now
            now += timedelta(seconds=seconds)

        with patch.object(daily_off_peak, "datetime", Clock), patch.object(daily_off_peak, "sleep", advance):
            self.assertEqual(daily_off_peak.wait_for_off_peak(REQUIRED), "waiting")
            self.assertEqual(now, datetime(2026, 12, 1, 13, tzinfo=BEIJING))
            self.assertEqual(daily_off_peak.wait_for_off_peak(REQUIRED), "ready")
            self.assertEqual(now, datetime(2026, 12, 1, 18, tzinfo=BEIJING))
