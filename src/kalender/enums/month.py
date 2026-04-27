from enum import IntEnum

TOTAL_MONTHS = 12


class Month(IntEnum):
    """Enum for months."""

    JANUARY = 1
    FEBRUARY = 2
    MARCH = 3
    APRIL = 4
    MAY = 5
    JUNE = 6
    JULY = 7
    AUGUST = 8
    SEPTEMBER = 9
    OCTOBER = 10
    NOVEMBER = 11
    DECEMBER = 12

    def __str__(self) -> str:
        """Return the month as a string."""
        return self.name.title()

    def get_next(self) -> Month:
        """Return the next month."""
        if self == Month.DECEMBER:
            return Month.JANUARY
        return Month(int(self) + 1)

    def get_previous(self) -> Month:
        """Return the previous month."""
        if self == Month.JANUARY:
            return Month.DECEMBER
        return Month(int(self) - 1)

    def get_days(self, is_leap_year: bool = False) -> int:
        """Return the number of days in the month."""
        if self == Month.FEBRUARY:
            return 28 + int(is_leap_year)
        if self in (Month.JANUARY, Month.MARCH, Month.MAY, Month.JULY, Month.AUGUST, Month.OCTOBER, Month.DECEMBER):
            return 31
        return 30


WEEK_DAY_OFFSETS = {
    Month.JANUARY: 0,
    Month.FEBRUARY: 3,
    Month.MARCH: 2,
    Month.APRIL: 5,
    Month.MAY: 0,
    Month.JUNE: 3,
    Month.JULY: 5,
    Month.AUGUST: 1,
    Month.SEPTEMBER: 4,
    Month.OCTOBER: 6,
    Month.NOVEMBER: 2,
    Month.DECEMBER: 4,
}
