import asyncpg
from fastapi import HTTPException
import os


class Database:
    def __init__(self):
        self.pool = None

    async def connect(self):
        try:
            self.pool = await asyncpg.create_pool(
                host=os.getenv("DB_HOST", "localhost"),
                port=int(os.getenv("DB_PORT", "5432")),
                user=os.getenv("DB_USER", "postgres"),
                password=os.getenv("DB_PASSWORD", "postgres"),
                database=os.getenv("DB_NAME", "mydb"),
                min_size=int(os.getenv("DB_POOL_MIN", "5")),
                max_size=int(os.getenv("DB_POOL_MAX", "20")),
            )
            print("Database connection pool created successfully")
        except Exception as e:
            print(f"Error creating database connection pool: {e}")
            raise

    async def disconnect(self):
        if self.pool:
            await self.pool.close()
            print("Database connection pool closed")

    async def execute(self, query: str, *args):
        async with self.pool.acquire() as connection:
            return await connection.execute(query, *args)

    async def fetch(self, query: str, *args):
        async with self.pool.acquire() as connection:
            return await connection.fetch(query, *args)

    async def fetchrow(self, query: str, *args):
        async with self.pool.acquire() as connection:
            return await connection.fetchrow(query, *args)


database = Database()
