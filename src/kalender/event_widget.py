from typing import TYPE_CHECKING

from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget

if TYPE_CHECKING:
    from kalender.models import Event


class EventWidget(QWidget):
    """Widget for an event."""

    def __init__(self, event: Event) -> None:
        """Initialize the instance."""
        super().__init__()
        self.setObjectName("eventItem")

        self.item_layout: QVBoxLayout = QVBoxLayout(self)
        self.time_label: QLabel = QLabel(event.time)
        self.title_label: QLabel = QLabel(event.title)
        self.note_label: QLabel | None = None

        self.item_layout.setContentsMargins(12, 10, 12, 10)
        self.item_layout.setSpacing(4)
        self.time_label.setStyleSheet("font-size: 11px; color: #7c6af7; font-weight: 600; letter-spacing: 0.5px;")
        self.title_label.setObjectName("eventTitle")
        self.title_label.setWordWrap(True)

        self.item_layout.addWidget(self.time_label)
        self.item_layout.addWidget(self.title_label)

        if event.note is not None:
            self.note_label = QLabel(event.note)
            self.note_label.setStyleSheet("font-size: 11px; color: #8888aa;")
            self.note_label.setWordWrap(True)
            self.item_layout.addWidget(self.note_label)
