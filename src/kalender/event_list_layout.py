from typing import TYPE_CHECKING

from PySide6.QtWidgets import QVBoxLayout

from kalender.event_widget import EventWidget

if TYPE_CHECKING:
    from kalender.models import Event


class EventListLayout(QVBoxLayout):
    """Layout for the event list."""

    def __init__(self) -> None:
        """Initialize the instance."""
        super().__init__()

        self.setContentsMargins(0, 0, 0, 0)
        self.setSpacing(8)
        self.addStretch()

    def _clear(self) -> None:
        while self.count() > 1:
            item = self.takeAt(0)
            if item is None:
                continue
            widget = item.widget()
            if widget is None:
                continue
            widget.deleteLater()

    def populate(self, events: list[Event]) -> None:
        """Populate the event layout with the given events."""
        self._clear()

        for event in events:
            event_widget = EventWidget(event)
            self.insertWidget(self.count() - 1, event_widget)
