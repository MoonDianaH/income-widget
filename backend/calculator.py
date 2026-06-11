"""Income calculation logic — extracted from widget.py, no tkinter dependency."""
from datetime import datetime, timedelta, date
import calendar


class IncomeCalculator:
    def __init__(self, config):
        self._config = config

    def _parse_time(self, time_str):
        try:
            h, m = map(int, time_str.split(":"))
            return h, m
        except (ValueError, AttributeError):
            return 0, 0

    def _work_seconds_per_day(self):
        sh, sm = self._parse_time(self._config["work_start"])
        eh, em = self._parse_time(self._config["work_end"])
        lsh, lsm = self._parse_time(self._config["lunch_start"])
        leh, lem = self._parse_time(self._config["lunch_end"])
        work = (eh * 3600 + em * 60) - (sh * 3600 + sm * 60)
        lunch = (leh * 3600 + lem * 60) - (lsh * 3600 + lsm * 60)
        return max(work - lunch, 0)

    def _start_day(self):
        """Effective start day: month_start_day if is_new_hire, else 1."""
        if self._config.get("is_new_hire", False):
            return self._config.get("month_start_day", 1)
        return 1

    def _count_workdays(self, start, end):
        count = 0
        d = start
        while d <= end:
            if d.weekday() < 5:
                count += 1
            d += timedelta(days=1)
        return count

    @property
    def work_days(self):
        """Total workdays in the full month."""
        now = datetime.now()
        _, last_day = calendar.monthrange(now.year, now.month)
        return self._count_workdays(
            date(now.year, now.month, 1),
            date(now.year, now.month, last_day),
        )

    @property
    def effective_work_days(self):
        """Workdays from month_start_day to end of month."""
        now = datetime.now()
        start_day = self._start_day()
        _, last_day = calendar.monthrange(now.year, now.month)
        return self._count_workdays(
            date(now.year, now.month, min(start_day, last_day)),
            date(now.year, now.month, last_day),
        )

    def daily_rate(self):
        wd = self.work_days
        if wd == 0:
            return 0.0
        return self._config["monthly_income"] / wd

    def hourly_rate(self):
        wsd = self._work_seconds_per_day()
        if wsd == 0:
            return 0.0
        return self.daily_rate() / (wsd / 3600.0)

    def today_earned(self, now=None):
        if now is None:
            now = datetime.now()
        start_day = self._start_day()
        if now.day < start_day or now.weekday() >= 5:
            return 0.0
        sh, sm = self._parse_time(self._config["work_start"])
        eh, em = self._parse_time(self._config["work_end"])
        lsh, lsm = self._parse_time(self._config["lunch_start"])
        leh, lem = self._parse_time(self._config["lunch_end"])
        work_start_sec = sh * 3600 + sm * 60
        work_end_sec = eh * 3600 + em * 60
        lunch_start_sec = lsh * 3600 + lsm * 60
        lunch_end_sec = leh * 3600 + lem * 60
        now_sec = now.hour * 3600 + now.minute * 60 + now.second
        if now_sec < work_start_sec:
            return 0.0
        if now_sec >= work_end_sec:
            return self.daily_rate()
        effective = now_sec - work_start_sec
        if now_sec > lunch_start_sec:
            overlap_start = max(work_start_sec, lunch_start_sec)
            overlap_end = min(now_sec, lunch_end_sec)
            if overlap_end > overlap_start:
                effective -= (overlap_end - overlap_start)
        wsd = self._work_seconds_per_day()
        if wsd == 0:
            return 0.0
        return (effective / wsd) * self.daily_rate()

    def month_earned(self, now=None):
        if now is None:
            now = datetime.now()
        dr = self.daily_rate()
        start_day = self._start_day()
        work_start = date(now.year, now.month, start_day)
        today = now.date()
        completed = 0
        d = work_start
        while d < today:
            if d.weekday() < 5:
                completed += 1
            d += timedelta(days=1)
        return completed * dr + self.today_earned(now)

    def month_progress_pct(self, now=None):
        if now is None:
            now = datetime.now()
        total = self.effective_work_days
        if total == 0:
            return 0.0
        earned = self.month_earned(now)
        max_earn = total * self.daily_rate()
        if max_earn == 0:
            return 0.0
        return min((earned / max_earn) * 100.0, 100.0)

    def today_progress_pct(self, now=None):
        if now is None:
            now = datetime.now()
        start_day = self._start_day()
        if now.day < start_day or now.weekday() >= 5:
            return 0.0
        sh, sm = self._parse_time(self._config["work_start"])
        work_start_sec = sh * 3600 + sm * 60
        if now.hour * 3600 + now.minute * 60 + now.second < work_start_sec:
            return 0.0
        daily = self.daily_rate()
        if daily == 0:
            return 0.0
        return (self.today_earned(now) / daily) * 100.0

    def work_time_remaining(self, now=None):
        """Wall-clock seconds until work ends (includes lunch break time)."""
        if now is None:
            now = datetime.now()
        if now.weekday() >= 5:
            return 0
        eh, em = self._parse_time(self._config["work_end"])
        work_end = eh * 3600 + em * 60
        now_sec = now.hour * 3600 + now.minute * 60 + now.second
        if now_sec >= work_end:
            return 0
        return work_end - now_sec

    def work_time_progress_pct(self, now=None):
        """Percentage of today's work time that has elapsed."""
        if now is None:
            now = datetime.now()
        if now.weekday() >= 5:
            return 0.0
        sh, sm = self._parse_time(self._config["work_start"])
        eh, em = self._parse_time(self._config["work_end"])
        lsh, lsm = self._parse_time(self._config["lunch_start"])
        leh, lem = self._parse_time(self._config["lunch_end"])
        work_start = sh * 3600 + sm * 60
        work_end = eh * 3600 + em * 60
        lunch_start = lsh * 3600 + lsm * 60
        lunch_end = leh * 3600 + lem * 60
        now_sec = now.hour * 3600 + now.minute * 60 + now.second
        total_work = work_end - work_start - (lunch_end - lunch_start)
        if total_work <= 0:
            return 0.0
        if now_sec < work_start:
            return 0.0
        if now_sec >= work_end:
            return 100.0
        elapsed = now_sec - work_start
        if now_sec > lunch_start:
            elapsed -= min(now_sec, lunch_end) - lunch_start
        return max(0.0, min((elapsed / total_work) * 100.0, 100.0))

    def month_label(self, now=None):
        if now is None:
            now = datetime.now()
        return f"{now.month}月薪资"

    def payday_label(self, now=None):
        if now is None:
            now = datetime.now()
        payday = self._config["payday"]
        if now.day <= payday:
            target = now.replace(day=payday)
        else:
            if now.month == 12:
                target = now.replace(year=now.year + 1, month=1, day=payday)
            else:
                target = now.replace(month=now.month + 1, day=payday)
        delta = (target.date() - now.date()).days
        return f"距离{payday}号发薪还有{delta}天"

    def set_config(self, config):
        self._config = config
