from datetime import datetime
from typing import assert_type

from sqlalchemy import Select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from notora.v2.repositories import (
    QueryParams,
    RepoConfig,
    Repository,
    SoftDeleteRepository,
)
from notora.v2.schemas.base import BaseResponseSchema
from notora.v2.services import RepositoryService, SoftDeleteRepositoryService


class ApplicationBase(DeclarativeBase):
    pass


class Product(ApplicationBase):
    __tablename__ = 'external_products'

    sku: Mapped[str] = mapped_column(primary_key=True)
    name: Mapped[str]
    deleted_at: Mapped[datetime | None]


class ProductSchema(BaseResponseSchema):
    sku: str
    name: str


async def test_external_registry_preserves_model_and_schema_types(
    db_session: AsyncSession,
) -> None:
    connection = await db_session.connection()
    await connection.run_sync(ApplicationBase.metadata.create_all)
    config = RepoConfig[Product](pk_attribute='sku')
    repo = Repository[str, Product](Product, config=config)
    service = RepositoryService[str, Product, ProductSchema](repo)
    service.detail_schema = ProductSchema

    product = await service.create_raw(db_session, {'sku': 'tea', 'name': 'Green tea'})
    assert_type(product, Product)
    assert product.sku == 'tea'
    params = QueryParams[Product](filters=[lambda model: model.sku == 'tea'])
    assert_type(repo.list_by_params(params), Select[Product])
    results = await service.list_params(db_session, params)
    assert_type(results, list[ProductSchema])
    assert results == [ProductSchema(sku='tea', name='Green tea')]

    soft_repo = SoftDeleteRepository[str, Product](Product, config=config)
    soft_service = SoftDeleteRepositoryService[str, Product, ProductSchema](soft_repo)
    deleted = await soft_service.soft_delete_raw(db_session, 'tea')
    assert_type(deleted, Product)
    assert deleted.deleted_at is not None
    assert await soft_service.list_raw(db_session) == []
    assert (await service.retrieve_raw(db_session, 'tea')).sku == 'tea'
