from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.auth.models.user import User
from src.shared.repository import BaseRepository


class UserRepository(BaseRepository[User]):

    @staticmethod
    async def get_by_id(
        session: AsyncSession,
        user_id,
    ) -> User | None:
        return await BaseRepository.get(session, User, user_id)

    @staticmethod
    async def get_by_email(
        session: AsyncSession,
        email: str,
    ) -> User | None:
        result = await session.execute(
            select(User).where(User.email == email)
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def get_by_username(
        session: AsyncSession,
        username: str,
    ) -> User | None:
        result = await session.execute(
            select(User).where(User.username == username)
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def create(
        session: AsyncSession,
        user: User,
    ) -> User:
        return await BaseRepository.create(session, user)

    @staticmethod
    async def delete(
        session: AsyncSession,
        user: User,
    ) -> User:
        return await BaseRepository.delete(session, user)