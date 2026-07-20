from typing import Generic, Sequence, Type, TypeVar
from datetime import datetime, UTC
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from src.shared.database import Base

ModelType = TypeVar("ModelType", bound=Base)


class BaseRepository(Generic[ModelType]):

    @staticmethod
    async def get(
        session: AsyncSession,
        model: Type[ModelType],
        id,
    ) -> ModelType | None:
        return await session.get(model, id)

    @staticmethod
    async def get_all(
        session: AsyncSession,
        model: Type[ModelType],
        skip: int = 0,
        limit: int = 100,
    ) -> Sequence[ModelType]:
        result = await session.execute(
            select(model).offset(skip).limit(limit)
        )
        return result.scalars().all()

    @staticmethod
    async def create(
        session: AsyncSession,
        obj: ModelType,
    ) -> ModelType:
        try:
            session.add(obj)
            await session.commit()
            await session.refresh(obj)
            return obj
        except SQLAlchemyError:
            await session.rollback()
            raise

    @staticmethod
    async def update(
        session: AsyncSession,
        obj: ModelType,
    ) -> ModelType:
        try:
            await session.commit()
            await session.refresh(obj)
            return obj
        except SQLAlchemyError:
            await session.rollback()
            raise

    @staticmethod
    async def delete(
        session: AsyncSession,
        obj: ModelType,
    ) -> ModelType:
        try:
            obj.deleted_at = datetime.now(UTC)
    
            await session.commit()
            await session.refresh(obj)
    
            return obj
    
        except SQLAlchemyError:
            await session.rollback()
            raise