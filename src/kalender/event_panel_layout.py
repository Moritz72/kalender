from typing import TYPE_CHECKING

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QFrame,
    QLabel,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from kalender.add_event_dialog import AddEventDialog
from kalender.event_list_layout import EventListLayout

if TYPE_CHECKING:
    from kalender.models import Date, Event


class EventPanelLayout(QVBoxLayout):
    """Layout for the event panel."""

    def __init__(self, today: Date) -> None:
        """Initialize the instance."""
        super().__init__()
        self.selected_date: Date = today
        self.events: dict[Date, list[Event]] = {}
        self.date_label: QLabel = QLabel()
        self.add_button = QPushButton("+ Add Event")
        self.event_divider: QFrame = QFrame()
        self.event_scroll: QScrollArea = QScrollArea()
        self.event_widget: QWidget = QWidget()
        self.event_list_layout: EventListLayout = EventListLayout()

        self.date_label.setObjectName("eventDate")
        self.add_button.setObjectName("addEventBtn")
        self.add_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.add_button.clicked.connect(self.add_event)
        self.event_divider.setObjectName("divider")
        self.event_divider.setFrameShape(QFrame.Shape.HLine)
        self.event_scroll.setWidgetResizable(True)
        self.event_scroll.setFrameShape(QFrame.Shape.NoFrame)
        self.event_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.event_widget.setObjectName("eventScrollContent")

        self.setContentsMargins(20, 28, 20, 20)
        self.setSpacing(14)
        self.addWidget(self.date_label)
        self.addWidget(self.add_button)
        self.addWidget(self.event_divider)
        self.addWidget(self.event_scroll, stretch=1)
        self.event_scroll.setWidget(self.event_widget)
        self.event_widget.setLayout(self.event_list_layout)

    def add_event(self) -> None:
        """Add an event."""
        add_event_dialog = AddEventDialog(self.selected_date, self.widget())
        if add_event_dialog.exec() == QDialog.DialogCode.Accepted and add_event_dialog.result_data:
            if self.selected_date not in self.events:
                self.events[self.selected_date] = []
            self.events[self.selected_date].append(add_event_dialog.result_data)
            self.set_selected_date(self.selected_date)

    def set_selected_date(self, selected_date: Date) -> None:
        """Set the selected date to a given date and render."""
        self.selected_date = selected_date
        self.event_list_layout.populate(self.events.get(self.selected_date, []))
