from datetime import UTC, datetime

from sqlmodel import Field, SQLModel


def utcnow() -> datetime:
    return datetime.now(UTC).replace(tzinfo=None)


class User(SQLModel, table=True):
    id: str = Field(primary_key=True)
    name: str
    is_system: bool = False
    created_at: datetime = Field(default_factory=utcnow)
