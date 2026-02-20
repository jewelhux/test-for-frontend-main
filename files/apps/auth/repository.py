from asyncio import sleep
from logging import getLogger, basicConfig, INFO

from sqlalchemy import Result, select, insert, update, delete, func
from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncSession
from sqlalchemy.exc import IntegrityError

from settings import async_session, settings
from files.errors import DoesNotExistError, AlreadyExistsError

from files.errors.common_error import InternalServerError
from files.utils.counter import Counter

from files.apps.auth.models import InvalidToken
from files.utils import get_logger


logger = get_logger(app="USER", filename="AUTH:REPOSITORY")


class ExpiredTokensRepository:
    _async_sessionmaker: async_sessionmaker[AsyncSession] = async_session

    @classmethod
    async def get(cls, token: str) -> str | None:
        async with cls._async_sessionmaker() as session:
            query = select(InvalidToken).where(InvalidToken.token == token)
            result = await session.execute(statement=query)
            token_obj = result.scalar_one_or_none()

            return token_obj.token if token_obj else None

    @classmethod
    async def create(cls, token: str):
        async with cls._async_sessionmaker() as session:
            try:
                statement = insert(InvalidToken).values(token=token)
                await session.execute(statement=statement)

                await session.commit()
            except IntegrityError as error:
                logger.error(str(error))

                # Token already exists, rollback
                await session.rollback()
            except Exception as error:
                logger.error(f"Error creating token in blacklist: {str(error)}")
                await session.rollback()
                raise

    @classmethod
    async def delete(cls, token):
        async with cls._async_sessionmaker() as session:
            statement = delete(InvalidToken).where(InvalidToken.token == token)
            await session.execute(statement=statement)
            await session.commit()
            # await cls._retry_handler(statement=statement, session=session)
