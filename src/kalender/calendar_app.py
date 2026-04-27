from functools import partial
from pathlib import Path

from PySide6.QtWidgets import (
    QHBoxLayout,
    QMainWindow,
    QWidget,
)

from kalender.calendar_layout import CalendarLayout
from kalender.event_panel_layout import EventPanelLayout
from kalender.models import Date


class CalendarApp(QMainWindow):
    """Calendar app."""

    def __init__(self) -> None:
        """Initialize the instance."""
        super().__init__()
        self.today = Date.get_today()
        self.selected_date = self.today
        self.calendar_layout: CalendarLayout = CalendarLayout(self.today)
        self.event_layout: EventPanelLayout = EventPanelLayout(self.today)

        self.setWindowTitle("Calendar")
        self.setMinimumSize(900, 640)
        self.resize(1060, 700)
        self.setStyleSheet(Path("stylesheet.qss").read_text())

        self._build_ui()
        self._connect_buttons()
        self.set_selected_date(self.selected_date)

    def _build_ui(self) -> None:
        root = QWidget()
        root.setObjectName("root")
        self.setCentralWidget(root)

        main_layout = QHBoxLayout(root)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        calendar_area = QWidget()
        calendar_area.setObjectName("calendarArea")
        calendar_area.setLayout(self.calendar_layout)

        event_panel = QWidget()
        event_panel.setObjectName("eventPanel")
        event_panel.setFixedWidth(280)
        event_panel.setLayout(self.event_layout)

        main_layout.addWidget(calendar_area, stretch=1)
        main_layout.addWidget(event_panel)

    def _connect_buttons(self) -> None:
        self.calendar_layout.navigation.button_previous.clicked.connect(
            lambda: self.set_selected_date(self.selected_date.get_previous_month())
        )
        self.calendar_layout.navigation.button_next.clicked.connect(
            lambda: self.set_selected_date(self.selected_date.get_next_month())
        )
        self.calendar_layout.navigation.button_today.clicked.connect(lambda: self.set_selected_date(self.today))

    def set_selected_date(self, selected_date: Date) -> None:
        """Set the selected date to a given date and render."""
        self.selected_date = selected_date
        self.calendar_layout.set_selected_date(selected_date)
        self.event_layout.set_selected_date(selected_date)

        for day, cell in self.calendar_layout.month_grid.cells.items():
            cell.clicked.connect(partial(self.set_selected_date, day))
