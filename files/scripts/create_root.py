from os import getenv

from asyncio import run

from sqlalchemy import insert, select

from settings import async_session

from files.apps.user.models import User
from files.utils import PasswordManager, get_logger


logger = get_logger(app="[CREATE ROOT]", filename="[CREATE ROOT]")


async def create_root():
    username = "root"
    password = "root"
    # username = getenv("ROOT_USERNAME") or "root"
    # password = getenv("ROOT_PASSWORD") or "root"

    hashed_password = PasswordManager.hash_password(password=password)
    async with async_session() as session:
        try:
            query_get_user = select(User).where(User.username == "root")
            result = await session.execute(query_get_user)
            user = result.scalar_one_or_none()
            if user is not None:
                return

            logger.info(password)
            logger.info(user)
            stmt_insert_user = insert(User).values(
                username=username,
                password=hashed_password,
            )

            await session.execute(stmt_insert_user)
            await session.commit()

            logger.info("User has been created successfully")
        except Exception as error:
            logger.error(error)


if __name__ == "__main__":
    run(create_root())
