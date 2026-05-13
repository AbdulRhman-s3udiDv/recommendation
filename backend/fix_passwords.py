"""Run once to fix seeded user passwords: python fix_passwords.py"""
import asyncio
import bcrypt
from sqlalchemy import update
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

from app.config import settings
from app.models.user import User


CORRECT_HASH = bcrypt.hashpw(b"Password123!", bcrypt.gensalt(rounds=12)).decode()


async def main():
    engine = create_async_engine(settings.async_database_url, echo=False)
    async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

    async with async_session() as db:
        result = await db.execute(
            update(User)
            .where(User.email.like("user%@demo.com"))
            .values(hashed_password=CORRECT_HASH)
            .returning(User.id)
        )
        updated = result.fetchall()
        await db.commit()
        print(f"Updated {len(updated)} users with correct password hash.")
        print(f"New hash: {CORRECT_HASH}")
        print("Login with: user1@demo.com / Password123!")

    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())
