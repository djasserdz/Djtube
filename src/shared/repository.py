from typing import Generic, Sequence, Type, TypeVar
from datetime import datetime, UTC
from sqlalchemy import select, and_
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
        # Check if model has deleted_at attribute
        if hasattr(model, 'deleted_at'):
            # Use a query to filter out soft-deleted records
            result = await session.execute(
                select(model).where(
                    and_(
                        model.deleted_at.is_(None),
                        getattr(model, model.__table__.primary_key.columns[0].name) == id
                    )
                )
            )
            return result.scalar_one_or_none()
        return await session.get(model, id)

    @staticmethod
    async def get_all(
        session: AsyncSession,
        model: Type[ModelType],
        skip: int = 0,
        limit: int = 100,
    ) -> Sequence[ModelType]:
        query = select(model).offset(skip).limit(limit)
        
        # Filter out soft-deleted records if model has deleted_at
        if hasattr(model, 'deleted_at'):
            query = query.where(model.deleted_at.is_(None))
            
        result = await session.execute(query)
        return result.scalars().all()

    @staticmethod
    async def get_all_including_deleted(
        session: AsyncSession,
        model: Type[ModelType],
        skip: int = 0,
        limit: int = 100,
    ) -> Sequence[ModelType]:
        """Get all records including soft-deleted ones (for admin purposes)"""
        result = await session.execute(
            select(model).offset(skip).limit(limit)
        )
        return result.scalars().all()

    @staticmethod
    async def get_deleted(
        session: AsyncSession,
        model: Type[ModelType],
        skip: int = 0,
        limit: int = 100,
    ) -> Sequence[ModelType]:
        """Get only soft-deleted records (for restoration purposes)"""
        if not hasattr(model, 'deleted_at'):
            return []
            
        result = await session.execute(
            select(model).where(model.deleted_at.isnot(None)).offset(skip).limit(limit)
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

    @staticmethod
    async def restore(
        session: AsyncSession,
        obj: ModelType,
    ) -> ModelType:
        """Restore a soft-deleted record"""
        try:
            obj.deleted_at = None
            await session.commit()
            await session.refresh(obj)
            return obj
        except SQLAlchemyError:
            await session.rollback()
            raise