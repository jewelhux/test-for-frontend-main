from time import time

from fastapi import Request
from files.apps.user.schemas import UserSchema
from files.errors.jwt_token_errors import NoJwtTokenError
from settings import settings

from files.apps.auth.repository import ExpiredTokensRepository
from files.utils import PasswordManager, JwtManager, JWTCreator, get_logger
from files.apps.user.repository import UserRepository
from files.errors import (
    PasswordError,
    UserDisabledError,
    DoesNotExistError,
    ValidationError,
    UnprocessableEntityError,
)
from files.apps.auth.schemas import (
    AccessTokenSchema,
    LoginRequestSchema,
    RefreshTokenSchema,
    TokensSchema,
)

logger = get_logger(app="USER", filename="MAIN")


class TokensServices:
    repository: ExpiredTokensRepository = ExpiredTokensRepository

    @classmethod
    async def add_tokens_to_black_list(cls, tokens: TokensSchema):
        logger.info("Logging out...")

        await cls.repository.create(token=tokens.access)
        await cls.repository.create(token=tokens.refresh)

        logger.info("Logged out")

    async def clear_expired_tokens(cls):
        pass

    @classmethod
    async def check_token_in_black_list(cls, token: str) -> bool:
        """
        Check if token in black list.
        If token in black list returns
        True else return False
        """
        logger.info("Checking access token...")
        token = await cls.repository.get(token=token)

        if token is None:
            return False

        return True


class AuthServices:
    _repository: UserRepository = UserRepository
    _jwt_creator: JWTCreator = JWTCreator
    _password_manager: PasswordManager = PasswordManager
    _jwt_manager: JwtManager = JwtManager

    @classmethod
    def _get_token_data(cls, token: bytes) -> dict:
        logger.info("Decoding access token...")

        payload = cls._jwt_manager.decode_jwt(token=token)

        if not payload["token_type"]:
            logger.error("Token_type has not been provided")
            raise DoesNotExistError("Token_type has not been provided")

        if payload["token_type"] == settings.auth.ACCESS_TOKEN_TYPE:
            logger.error("Invalid token type")
            raise ValidationError("Invalid token type")

        logger.info("Token has been decoded")
        return payload

    @classmethod
    async def _verify_user(cls, username: str) -> UserSchema:
        """
        Extracts access token from request object if provided data is instance
        of Request and verify that access token is valid. If provided data is
        instance of str, just verify token
        """
        logger.info("Verifying user...")

        user_credentials_dto: UserSchema = await cls._repository.get_user(
            username=username,
            load_password_flag=True,
        )

        if not user_credentials_dto:
            raise DoesNotExistError()

        logger.info("User is valid")
        return user_credentials_dto

    # get user data and generate refresh and access tokens
    @classmethod
    async def issue_access_refresh_token(
        cls, username: str, password: str
    ) -> TokensSchema:
        logger.info("Issue tokens...")

        user_credentialis_dto = await cls._verify_user(username=username)
        print(password, ">>>>>>>>")
        password_is_valid = cls._password_manager.validate_password(
            password=password,
            hashed_password=user_credentialis_dto.password,
        )

        if not password_is_valid:
            logger.error("Password is not valid")
            raise PasswordError()

        jwt_creator: JWTCreator = cls._jwt_creator(
            username=username,
            access_token_expire_time=settings.auth.ACCESS_TOKEN_EXPIRE_TIME,
            refresh_token_expire_time=settings.auth.REFRESH_TOKEN_EXPIRE_TIME,
            manager=JwtManager(),
        )

        logger.info("Tokens has been issued...")

        access = jwt_creator.access_token
        refresh = jwt_creator.refresh_token
        return TokensSchema(
            access=access,
            refresh=refresh,
        )

    # create new access token
    @classmethod
    async def issue_new_access_if_refresh_is_valid(
        cls, token: str
    ) -> AccessTokenSchema:
        logger.info("Issue access token...")

        token_data = cls._get_token_data(token=token)
        username = token_data.get("sub", None)

        if username is None:
            logger.error("Sub value is not defined")
            raise UnprocessableEntityError("Sub value is not defined")

        user_dto = await cls._verify_user(username=username)

        jwt_creator: JWTCreator = cls._jwt_creator(
            access_token_expire_time=settings.auth.ACCESS_TOKEN_EXPIRE_TIME,
            refresh_token_expire_time=settings.auth.REFRESH_TOKEN_EXPIRE_TIME,
            username=user_dto.username,
            manager=JwtManager,
        )

        logger.info("Access token has been issued...")
        token = jwt_creator.access_token
        token_dto = AccessTokenSchema(access=jwt_creator.access_token)
        return token_dto

    # verify access token
    @classmethod
    async def validate_access_token(cls, token) -> bool:
        logger.info("Validating token...")

        payload = cls._jwt_manager.decode_jwt(token=token)
        username = payload.get("sub", None)
        expirration_time = payload.get("exp", None)
        if username is None:
            logger.error("'sub' param has not been provided")
            return False
            # raise InvalidJwtTokenError("'sub' param has not been provided")
        if expirration_time is None:
            logger.error("'exp' param has not been provided")
            return False
            # raise InvalidJwtTokenError("'exp' param has not been provided")

        timestamp = int(time())
        if timestamp > expirration_time:
            logger.error("Token has been expired")
            return False
            # raise ExpiredTokenError()

        user_dto = await cls._repository.get_user(username=username)

        if user_dto.is_active == False:
            logger.error("User has been disabled")
            return False
            # raise UserDisabledError()

        logger.info("Token is valid")
        return True


class VerifyUserService:
    repository = UserRepository

    @staticmethod
    def check_token(request: Request = None) -> str:
        authorization_header = request.headers.get(settings.auth.ACCESS_HEADER)
        if not authorization_header:
            raise NoJwtTokenError()

        jwt_access_token = authorization_header.split(" ")[1]
        return jwt_access_token

    @staticmethod
    def check_payload_type(payload: dict) -> dict:
        if payload.get("related_entity_type") == settings.auth.REFRESH_TOKEN_TYPE:
            raise ValidationError(
                f"Invalid token record_type",
            )

        return payload

    @classmethod
    async def get_user(cls, payload: dict):
        username: str | None = payload.get("sub")
        user = await cls.repository.get_user(username=username)

        return user

    @classmethod
    async def verify_user_access_token(cls, request: Request):
        """
        Extracts access token from request object
        """
        jwt_access_token = cls.check_token(request=request)

        payload = JwtManager.decode_jwt(token=jwt_access_token)
        payload = cls.check_payload_type(payload=payload)

        user = await cls.get_user(payload=payload)

        return user
