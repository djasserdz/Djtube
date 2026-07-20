from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.auth.models.password import PasswordResetToken
from src.shared.repository import BaseRepository
import uuid


class PasswordRepository(BaseRepository[PasswordResetToken]):

    @staticmethod
    async def get_by_id(
        session: AsyncSession,
        token_id: uuid.UUID,
    ) -> PasswordResetToken | None:
        return await BaseRepository.get(session, PasswordResetToken, token_id)

    @staticmethod
    async def get_by_user_id(
        session: AsyncSession,
        user_id: uuid.UUID,
    ) -> PasswordResetToken | None:
        result = await session.execute(
            select(PasswordResetToken)
            .where(PasswordResetToken.user_id == user_id)
            .where(PasswordResetToken.deleted_at == None)
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def get_active_token_by_user_id(
        session: AsyncSession,
        user_id: uuid.UUID,
    ) -> PasswordResetToken | None:
        from datetime import datetime
        result = await session.execute(
            select(PasswordResetToken)
            .where(PasswordResetToken.user_id == user_id)
            .where(PasswordResetToken.deleted_at == None)
            .where(PasswordResetToken.expires_at > datetime.now())
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def get_by_token_hash(
        session: AsyncSession,
        token_hash: str,
    ) -> PasswordResetToken | None:
        result = await session.execute(
            select(PasswordResetToken)
            .where(PasswordResetToken.token_hash == token_hash)
            .where(PasswordResetToken.deleted_at == None)
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def create_token(
        session: AsyncSession,
        token: PasswordResetToken,
    ) -> PasswordResetToken:
        return await BaseRepository.create(session, token)

    @staticmethod
    async def delete(
        session: AsyncSession,
        token: PasswordResetToken,
    ) -> PasswordResetToken:
        return await BaseRepository.delete(session, token)