from enum import IntEnum

TOTAL_WEEKDAYS = 7


class WeekDay(IntEnum):
    """Enum for week days."""

    SUNDAY = 0
    MONDAY = 1
    TUESDAY = 2
    WEDNESDAY = 3
    THURSDAY = 4
    FRIDAY = 5
    SATURDAY = 6

    def __str__(self) -> str:
        """Return the week day as a string."""
        return self.name.title()

    def get_next(self) -> WeekDay:
        """Return the next week day."""
        if self == WeekDay.SATURDAY:
            return WeekDay.SUNDAY
        return WeekDay(int(self) + 1)

    def get_previous(self) -> WeekDay:
        """Return the previous week day."""
        if self == WeekDay.SUNDAY:
            return WeekDay.SATURDAY
        return WeekDay(int(self) - 1)
