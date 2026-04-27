from typing import TYPE_CHECKING

from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QBrush, QColor, QPainter, QPaintEvent
from PySide6.QtWidgets import QPushButton

if TYPE_CHECKING:
    from kalender.models import Date


class DayCell(QPushButton):
    """A calendar day button with dot indicator for events."""

    def __init__(self, date: Date) -> None:
        """Initialize the instance."""
        super().__init__(str(date.day))
        self.date: Date = date
        self.has_event: bool = False

        self.setObjectName("dayCell")
        self.setFixedSize(QSize(44, 44))
        self.setCursor(Qt.CursorShape.PointingHandCursor)

    def paintEvent(self, event: QPaintEvent) -> None:  # noqa: N802
        """Paint event."""
        super().paintEvent(event)
        if not self.has_event:
            return

        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        is_today = self.property("today")
        color = QColor("#ffffff") if is_today else QColor("#7c6af7")
        painter.setBrush(QBrush(color))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(self.width() // 2 - 2, self.height() - 7, 4, 4)
        painter.end()
