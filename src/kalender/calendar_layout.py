from typing import TYPE_CHECKING

from PySide6.QtWidgets import QVBoxLayout

from kalender.month_grid_layout import MonthGridLayout
from kalender.navigation_layout import NavigationLayout
from kalender.week_headers_layout import WeekHeadersLayout

if TYPE_CHECKING:
    from kalender.models import Date


class CalendarLayout(QVBoxLayout):
    """Layout for the calendar."""

    def __init__(self, today: Date) -> None:
        """Initialize the instance."""
        super().__init__()
        self.today: Date = today
        self.selected_date: Date = today
        self.navigation: NavigationLayout = NavigationLayout(today)
        self.week_headers: WeekHeadersLayout = WeekHeadersLayout()
        self.month_grid: MonthGridLayout = MonthGridLayout()

        self.setContentsMargins(36, 28, 36, 28)
        self.setSpacing(20)
        self.addLayout(self.navigation)
        self.addLayout(self.week_headers)
        self.addLayout(self.month_grid)
        self.addStretch()

    def set_selected_date(self, selected_date: Date) -> None:
        """Set the selected date to a given date and render."""
        self.selected_date = selected_date
        self.navigation.set_selected_date(selected_date)
        self.month_grid.populate(self.selected_date)
