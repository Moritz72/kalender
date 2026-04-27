import sys

from PySide6.QtWidgets import QApplication

from kalender.calendar_app import CalendarApp


def main() -> None:
    """Run the app."""
    app = QApplication(sys.argv)
    app.setApplicationName("Calendar")
    window = CalendarApp()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
