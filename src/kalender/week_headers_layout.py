from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QLabel


class WeekHeadersLayout(QHBoxLayout):
    """Layout for week headers."""

    def __init__(self) -> None:
        """Initialize the instance."""
        super().__init__()
        self.setSpacing(4)
        for week_day in ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]:
            label = QLabel(week_day)
            label.setObjectName("dayHeader")
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            label.setFixedWidth(48)
            self.addWidget(label)
        self.addStretch()
