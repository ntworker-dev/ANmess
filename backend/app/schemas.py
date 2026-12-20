from sqlmodel import SQLModel


class UserRead(SQLModel):
    id: str
    name: str
    is_system: bool
    is_online: bool
