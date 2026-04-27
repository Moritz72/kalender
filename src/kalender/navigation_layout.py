from typing import TYPE_CHECKING

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QLabel, QPushButton, QVBoxLayout

if TYPE_CHECKING:
    from kalender.models import Date


class NavigationLayout(QVBoxLayout):
    """Layout for navigation."""

    def __init__(self, today: Date) -> None:
        """Initialize the instance."""
        super().__init__()
        self.setSpacing(12)

        self.button_previous: QPushButton = QPushButton("‹")  # noqa: RUF001
        self.button_previous.setObjectName("navBtn")
        self.button_previous.setCursor(Qt.CursorShape.PointingHandCursor)

        self.button_next: QPushButton = QPushButton("›")  # noqa: RUF001
        self.button_next.setObjectName("navBtn")
        self.button_next.setCursor(Qt.CursorShape.PointingHandCursor)

        self.button_today: QPushButton = QPushButton("Today")
        self.button_today.setObjectName("todayBtn")
        self.button_today.setCursor(Qt.CursorShape.PointingHandCursor)

        navigation = QHBoxLayout()
        navigation.setSpacing(6)
        navigation.addWidget(self.button_previous)
        navigation.addWidget(self.button_next)
        navigation.addWidget(self.button_today)

        self.label_month = QLabel(f"{today.month} {today.year}")
        self.label_month.setObjectName("monthYear")
        self.label_today = QLabel(f"Today is {today}")
        self.label_today.setObjectName("todayBadge")

        title_column = QVBoxLayout()
        title_column.setSpacing(2)
        title_column.addWidget(self.label_month)
        title_column.addWidget(self.label_today)

        self.addLayout(navigation)
        self.addSpacing(16)
        self.addLayout(title_column)
        self.addStretch()

    def set_selected_date(self, selected_date: Date) -> None:
        """Set the label text to the given date."""
        self.label_month.setText(f"{selected_date.month} {selected_date.year}")
