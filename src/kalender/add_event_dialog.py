from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from kalender.models import Date, Event


class AddEventDialog(QDialog):
    """Event dialog."""

    def __init__(self, selected_date: Date, parent: QWidget | None = None) -> None:
        """Initialize the instance."""
        super().__init__(parent)
        self.setWindowTitle("New Event")
        self.setMinimumWidth(360)
        self.result_data: Event = Event()

        layout = QVBoxLayout(self)
        layout.setSpacing(14)
        layout.setContentsMargins(24, 24, 24, 24)

        title_label = QLabel(f"Add Event — {selected_date}")
        title_label.setStyleSheet("font-size: 16px; font-weight: 700; color: #e8e8f0; margin-bottom: 6px;")
        layout.addWidget(title_label)

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Event title")
        layout.addWidget(self.name_input)

        self.time_input = QLineEdit()
        self.time_input.setPlaceholderText("Time (e.g. 3:00 PM)")
        layout.addWidget(self.time_input)

        self.note_input = QTextEdit()
        self.note_input.setPlaceholderText("Notes (optional)")
        self.note_input.setMaximumHeight(80)
        layout.addWidget(self.note_input)

        btn_row = QHBoxLayout()
        btn_row.setSpacing(10)
        cancel_btn = QPushButton("Cancel")
        cancel_btn.setObjectName("cancelBtn")
        cancel_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        cancel_btn.clicked.connect(self.reject)

        save_btn = QPushButton("Save Event")
        save_btn.setObjectName("dialogBtn")
        save_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        save_btn.clicked.connect(self.save)

        btn_row.addWidget(cancel_btn)
        btn_row.addWidget(save_btn)
        layout.addLayout(btn_row)

    def save(self) -> None:
        """Save the note."""
        title = self.name_input.text().strip()
        time = self.time_input.text().strip() or "All day"
        note = self.note_input.toPlainText().strip() or None

        if not title:
            self.name_input.setPlaceholderText("⚠ Title required")
            return

        self.result_data = Event(title=title, time=time, note=note)
        self.accept()
