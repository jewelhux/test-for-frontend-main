from files.utils import PasswordManager
from files.errors import (
    PasswordError,
    DoesNotExistError,
    UnprocessableEntityError,
    PasswordError,
)

from files.apps.user.repository import UserRepository
from files.apps.user.schemas import UserSchema


class UserServices:
    user_repository = UserRepository

    @classmethod
    def _hash_user_password(cls, password: str) -> bytes:
        hashed_password: bytes = PasswordManager.hash_password(password=password)
        return hashed_password

    @classmethod
    def _validate_password(
        cls,
        password: str,
        hashed_password: bytes,
    ) -> bool:
        return PasswordManager.validate_password(
            password=password,
            hashed_password=hashed_password,
        )

    @classmethod
    async def get_users(
        cls,
        offset: int | None = 0,
        limit: int | None = None,
    ):
        users = await cls.user_repository.get_users(
            offset=offset,
            limit=limit,
        )

        return users

    @classmethod
    async def get_user(cls, username) -> UserSchema:
        user = await cls.user_repository.get_user(username=username)

        if not user:
            raise DoesNotExistError("User does not exist")

        return user

    @classmethod
    async def create_user(
        cls,
        user_data: UserSchema,
    ) -> None:
        username = user_data.username
        password = user_data.password

        if not username or not password:
            raise UnprocessableEntityError("Username/password has not been provided")

        hashed_password = cls._hash_user_password(password=password)
        user_data.password = hashed_password

        await cls.user_repository.create_user(user_data=user_data)

    @classmethod
    async def update_password(
        cls,
        username: str,
        password: str,
        new_password: str,
    ) -> None:

        hashed_current_password = await cls.user_repository.get_password(
            username=username
        )

        current_password_is_valid = cls._validate_password(
            password=password,
            hashed_password=hashed_current_password,
        )
        if not current_password_is_valid:
            raise PasswordError()

        hashed_password = cls._hash_user_password(password=new_password)

        await cls.user_repository.update_password(
            password=hashed_password,
            username=username,
        )

    @classmethod
    async def delete_user(
        cls,
        username: str,
    ) -> None:
        await cls.user_repository.delete_user(
            username=username,
        )
