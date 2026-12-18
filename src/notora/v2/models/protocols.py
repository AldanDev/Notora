from typing import ClassVar, Protocol, Self

from sqlalchemy.orm import Mapper


class MappedModel(Protocol):
    """SQLAlchemy mapped class, independent of the application's declarative base."""

    __mapper__: ClassVar[Mapper[Self]]
