from collections.abc import Iterable
from dataclasses import dataclass

from sqlalchemy import Select

from notora.v2.models.protocols import MappedModel
from notora.v2.repositories.types import (
    DEFAULT_LIMIT,
    DefaultLimit,
    FilterSpec,
    OptionSpec,
    OrderSpec,
)


@dataclass(slots=True)
class QueryParams[ModelType: MappedModel]:
    filters: Iterable[FilterSpec[ModelType]] | None = None
    ordering: Iterable[OrderSpec[ModelType]] | None = None
    options: Iterable[OptionSpec[ModelType]] | None = None
    limit: int | DefaultLimit | None = DEFAULT_LIMIT
    offset: int = 0
    base_query: Select[ModelType] | None = None
    apply_default_filters: bool = True


@dataclass(slots=True)
class PaginationParams[ModelType: MappedModel]:
    filters: Iterable[FilterSpec[ModelType]] | None = None
    ordering: Iterable[OrderSpec[ModelType]] | None = None
    options: Iterable[OptionSpec[ModelType]] | None = None
    limit: int = 20
    offset: int = 0
    base_query: Select[ModelType] | None = None
    apply_default_filters: bool = True
