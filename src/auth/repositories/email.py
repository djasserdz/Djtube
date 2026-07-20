from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from datetime import datetime
from src.auth.models.email import EmailVerificationToken
from src.shared.repository import BaseRepository
import uuid


class EmailRepository(BaseRepository[EmailVerificationToken]):

    @staticmethod
    async def get_by_id(
        session: AsyncSession,
        token_id: uuid.UUID,
    ) -> EmailVerificationToken | None:
        return await BaseRepository.get(session, EmailVerificationToken, token_id)

    @staticmethod
    async def get_by_user_id(
        session: AsyncSession,
        user_id: uuid.UUID,
    ) -> EmailVerificationToken | None:
        result = await session.execute(
            select(EmailVerificationToken)
            .where(EmailVerificationToken.user_id == user_id)
            .where(EmailVerificationToken.deleted_at == None)
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def get_active_token_by_user_id(
        session: AsyncSession,
        user_id: uuid.UUID,
    ) -> EmailVerificationToken | None:
        result = await session.execute(
            select(EmailVerificationToken)
            .where(EmailVerificationToken.user_id == user_id)
            .where(EmailVerificationToken.deleted_at == None)
            .where(EmailVerificationToken.expires_at > datetime.now())
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def create_token(
        session: AsyncSession,
        token: EmailVerificationToken,
    ) -> EmailVerificationToken:
        return await BaseRepository.create(session, token)

    @staticmethod
    async def delete(
        session: AsyncSession,
        token: EmailVerificationToken,
    ) -> EmailVerificationToken:
        return await BaseRepository.delete(session, token)