from pydantic import BaseModel


class Event(BaseModel):
    """Model for an event."""

    title: str = ""
    time: str = ""
    note: str | None = None
