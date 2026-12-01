"""Keep scheduled daily runs inside DeepSeek's off-peak pricing windows."""

import argparse
from datetime import date, datetime, time, timedelta
from math import ceil
import os
from random import randrange
from time import sleep
from zoneinfo import ZoneInfo


BEIJING = ZoneInfo("Asia/Shanghai")
# 工作日统一避开 09:00–18:00，包含中午的短谷时。
DAYTIME_BLOCK_START = time(9)
DAYTIME_BLOCK_END = time(18)
SAFETY_MARGIN = timedelta(minutes=5)
PREPARATION_MARGIN = timedelta(minutes=10)
MAX_STAGGER_SECONDS = 3600
MAX_WAIT_SECONDS = 330 * 60


def is_scheduled_day(day: date) -> bool:
    if day.weekday() >= 5:
        return False

    from chinese_calendar import is_holiday

    try:
        return not is_holiday(day)
    except NotImplementedError:
        # 日历未覆盖日期时跳过，避免在未识别的法定节假日自动运行。
        return False


def off_peak_window(now: datetime, required: timedelta) -> tuple[datetime, datetime] | None:
    """Return the next permitted start today and its cutoff, if there is one."""
    candidate = now.astimezone(BEIJING)
    today = candidate.date()
    if not is_scheduled_day(today):
        return None
    morning_cutoff = datetime.combine(today, DAYTIME_BLOCK_START, BEIJING)
    if candidate + required <= morning_cutoff:
        return candidate, morning_cutoff

    start = max(candidate, datetime.combine(today, DAYTIME_BLOCK_END, BEIJING))
    tomorrow = today + timedelta(days=1)
    cutoff_time = DAYTIME_BLOCK_START if is_scheduled_day(tomorrow) else time.min
    cutoff = datetime.combine(tomorrow, cutoff_time, BEIJING)
    if start + required <= cutoff:
        return start, cutoff
    return None


def wait_for_off_peak(required: timedelta) -> str:
    stagger = True
    remaining = MAX_WAIT_SECONDS
    while True:
        now = datetime.now(BEIJING)
        window = off_peak_window(now, required)
        if window is None:
            print(f"::notice::No usable scheduled window remains on {now:%Y-%m-%d} Beijing time.")
            return "skipped"
        start, cutoff = window
        delay = ceil((start - now).total_seconds())
        if delay:
            if not remaining:
                return "waiting"
            delay = min(delay, remaining)
            print(f"Waiting {delay}s for an off-peak window at {start:%Y-%m-%d %H:%M %Z}.", flush=True)
        elif stagger:
            available = (cutoff - now - required - PREPARATION_MARGIN).total_seconds()
            delay = min(randrange(MAX_STAGGER_SECONDS), max(0, int(available)))
            if delay:
                print(f"Waiting {delay}s to stagger scheduled fork runs.", flush=True)
        if not delay:
            return "ready"
        stagger = False
        sleep(delay)
        remaining -= delay


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("wait", "check"))
    parser.add_argument("pipeline_minutes", type=int)
    args = parser.parse_args()
    required = timedelta(minutes=args.pipeline_minutes) + SAFETY_MARGIN
    if args.mode == "wait":
        status = wait_for_off_peak(required)
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
            print(f"status={status}", file=output)
        return 0

    now = datetime.now(BEIJING)
    window = off_peak_window(now, required)
    if window is None:
        print(f"::notice::No usable scheduled window remains on {now:%Y-%m-%d} Beijing time.")
        return 1
    start, _ = window
    if start != now:
        print(
            f"::notice::Scheduled pipeline skipped at {now:%H:%M %Z}. "
            f"The next usable off-peak window starts at {start:%Y-%m-%d %H:%M %Z}."
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
