from PySide6.QtCore import Qt
from PySide6.QtWidgets import QGridLayout, QWidget

from kalender.day_cell import DayCell
from kalender.enums import WeekDay
from kalender.enums.week_day import TOTAL_WEEKDAYS
from kalender.models import Date


class MonthGridLayout(QGridLayout):
    """Layout for the month grid."""

    def __init__(self, parent: QWidget | None = None) -> None:
        """Initialize the instance."""
        super().__init__(parent)
        self.cells: dict[Date, DayCell] = {}

        self.setSpacing(6)
        self.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)

    def _clear(self) -> None:
        for cell in self.cells.values():
            self.removeWidget(cell)
            cell.deleteLater()
        self.cells.clear()

    def populate(self, selected_date: Date) -> None:
        """Populate the grid for the given year and month and highlight the selected date."""
        self._clear()

        date = Date(year=selected_date.year, month=selected_date.month, day=1)
        while date.weekday != WeekDay.MONDAY:
            date = date.get_previous_day()

        dates = []
        while (date.year, date.month) <= (selected_date.year, selected_date.month) or date.weekday != WeekDay.MONDAY:
            dates.append(date)
            date = date.get_next_day()

        self.cells = {day: DayCell(day) for day in dates}
        for i, (day, cell) in enumerate(self.cells.items()):
            cell.setProperty("otherMonth", day.month != selected_date.month)
            cell.setProperty("selected", day == selected_date)
            self.addWidget(cell, i // TOTAL_WEEKDAYS, i % TOTAL_WEEKDAYS)
