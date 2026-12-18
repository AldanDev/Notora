from collections.abc import Callable
from typing import Any, Protocol, Self

from sqlalchemy.sql import ColumnElement
from sqlalchemy.sql.base import ExecutableOption
from sqlalchemy.sql.expression import UnaryExpression

from notora.v2.models.protocols import MappedModel


class _DefaultLimit:
    def __repr__(self) -> str:
        return 'DEFAULT_LIMIT'


DEFAULT_LIMIT = _DefaultLimit()
type DefaultLimit = _DefaultLimit

type FilterClause = ColumnElement[bool]
type FilterFactory[ModelType: MappedModel] = Callable[[type[ModelType]], FilterClause]
type FilterSpec[ModelType: MappedModel] = FilterClause | FilterFactory[ModelType]

type OrderClause = ColumnElement[Any] | UnaryExpression[Any]
type OrderFactory[ModelType: MappedModel] = Callable[[type[ModelType]], OrderClause]
type OrderSpec[ModelType: MappedModel] = OrderClause | OrderFactory[ModelType]

type OptionFactory[ModelType: MappedModel] = Callable[[type[ModelType]], ExecutableOption]
type OptionSpec[ModelType: MappedModel] = ExecutableOption | OptionFactory[ModelType]


class SupportsWhere(Protocol):
    """Subset of SQLAlchemy statements that expose ``where``."""

    def where(self, *criteria: Any) -> Self: ...


class SupportsOptions(Protocol):
    """SQLAlchemy statements that accept loader options."""

    def options(self, *options: ExecutableOption) -> Self: ...
