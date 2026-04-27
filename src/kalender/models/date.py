from datetime import date

from pydantic import BaseModel

from kalender.enums import Month, WeekDay
from kalender.enums.month import WEEK_DAY_OFFSETS
from kalender.enums.week_day import TOTAL_WEEKDAYS

LEAP_YEAR_PERIODS = (4, 100, 400)


class Date(BaseModel):
    """Model for dates."""

    year: int
    month: Month
    day: int

    def __str__(self) -> str:
        """Return the date as a string."""
        return f"{self.weekday}, {self.month} {self.day}"

    def __hash__(self) -> int:
        """Return the hash of the date."""
        return hash((self.year, self.month, self.day))

    @staticmethod
    def _get_leap_years_until(year: int) -> int:
        return year // LEAP_YEAR_PERIODS[0] - year // LEAP_YEAR_PERIODS[1] + year // LEAP_YEAR_PERIODS[2]

    @staticmethod
    def _is_leap_year(year: int) -> bool:
        if year % LEAP_YEAR_PERIODS[0] != 0:
            return False
        if year % LEAP_YEAR_PERIODS[1] != 0:
            return True
        return year % LEAP_YEAR_PERIODS[2] == 0

    @property
    def weekday(self) -> WeekDay:
        """Return the day of the week."""
        year = self.year - int(self.month < Month.MARCH)
        leap_years_until = self._get_leap_years_until(year)

        return WeekDay((year + leap_years_until + WEEK_DAY_OFFSETS[self.month] + self.day) % TOTAL_WEEKDAYS)

    @staticmethod
    def get_today() -> Date:
        """Return the current date."""
        today = date.today()
        return Date(year=today.year, month=Month(today.month), day=today.day)

    def get_next_day(self) -> Date:
        """Return the date of the next day."""
        month_days = self.month.get_days(is_leap_year=Date._is_leap_year(self.year))
        month_passed = self.day == month_days
        year_passed = month_passed and self.month == Month.DECEMBER

        year = self.year + 1 if year_passed else self.year
        month = self.month.get_next() if month_passed else self.month
        day = 1 if month_passed else self.day + 1

        return Date(year=year, month=month, day=day)

    def get_previous_day(self) -> Date:
        """Return the date of the previous day."""
        month_passed = self.day == 1
        year_passed = month_passed and self.month == Month.JANUARY

        year = self.year - 1 if year_passed else self.year
        month = self.month.get_previous() if month_passed else self.month
        day = month.get_days(is_leap_year=Date._is_leap_year(year)) if month_passed else self.day - 1

        return Date(year=year, month=month, day=day)

    def get_next_month(self) -> Date:
        """Return the date of the next month."""
        year_passed = self.month == Month.DECEMBER

        year = self.year + 1 if year_passed else self.year
        month = self.month.get_next()
        month_days = self.month.get_previous().get_days(is_leap_year=Date._is_leap_year(self.year))

        return Date(year=year, month=month, day=min(self.day, month_days))

    def get_previous_month(self) -> Date:
        """Return the date of the previous month."""
        year_passed = self.month == Month.JANUARY

        year = self.year - 1 if year_passed else self.year
        month = self.month.get_previous()
        month_days = month.get_days(is_leap_year=Date._is_leap_year(year))

        return Date(year=year, month=month, day=min(self.day, month_days))
