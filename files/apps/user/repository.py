from typing import List
from sqlalchemy import select, insert, update, delete
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker
from sqlalchemy.orm import joinedload, load_only, selectinload
from settings import async_session

from files.apps.user.models import User
from files.apps.user.schemas import UserSchema


class BaseRepository:
    async_session: async_sessionmaker[AsyncSession] = async_session

    @classmethod
    def set_session(cls, async_session: async_sessionmaker[AsyncSession]) -> None:
        cls.async_session = async_session


class UserRepository(BaseRepository):
    @classmethod
    async def get_users(
        cls,
        offset: int | None = 0,
        limit: int | None = None,
    ) -> List[UserSchema]:
        async with cls.async_session() as session:
            query = (
                (
                    select(User).options(
                        load_only(
                            User.username,
                            raiseload=True,
                        )
                    )
                ).order_by(User.username.desc())
                # .where(User.username != "root")
            )

            if offset is not None:
                query = query.offset(offset=offset)

            if limit is not None:
                query = query.limit(limit=limit)

            result = await session.execute(statement=query)
            users = result.scalars().all()

            users_list_dto = [
                UserSchema(
                    username=user.username,
                )
                for user in users
            ]

        return users_list_dto

    @classmethod
    async def get_user(
        cls, username: str, load_password_flag=False
    ) -> UserSchema | None:
        async with cls.async_session() as session:
            load_only_array = [
                User.username,
            ]
            if load_password_flag:
                load_only_array.append(
                    User.password,
                )

            query = (
                select(User)
                .where(User.username == username)
                .options(
                    load_only(
                        *load_only_array,
                        raiseload=True,
                    )
                )
            )

            query_result = await session.execute(statement=query)
            user = query_result.unique().scalar_one_or_none()

            if not user:
                return None

            user_data_dto = UserSchema(
                username=user.username,
                password=user.password if load_password_flag else None,
            )

            return user_data_dto

    @classmethod
    async def create_user(cls, user_data: UserSchema) -> None:
        async with cls.async_session() as session:
            stmt_insert_user = insert(User).values(
                **user_data.model_dump(exclude_none=True)
            )
            await session.execute(stmt_insert_user)

            await session.commit()

    @classmethod
    async def delete_user(
        cls,
        username: str,
    ) -> None:
        async with cls.async_session() as session:
            stmt = delete(User).where(User.username == username)
            await session.execute(statement=stmt)

            await session.commit()

    @classmethod
    async def update_password(
        cls,
        password: bytes,
        username: str,
    ) -> None:
        async with async_session() as session:
            stmt_password = (
                update(User).values(password=password).where(User.username == username)
            )
            await session.execute(stmt_password)
            await session.commit()

    @classmethod
    async def get_password(cls, username: str) -> bytes:
        async with async_session() as session:
            stmt = select(User.password).where(User.username == username)
            stmt_result = await session.execute(stmt)
            user_password = stmt_result.scalar_one()

            return user_password
