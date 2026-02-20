from fastapi import status
from fastapi.requests import Request
from fastapi.responses import JSONResponse, Response
from fastapi.encoders import jsonable_encoder

from files.errors.jwt_token_errors import NoJwtTokenError
from files.utils import get_logger

from files.apps.user.services import UserServices
from files.apps.auth.services import AuthServices, TokensServices
from files.apps.auth.schemas import (
    LoginRequestSchema,
    RefreshTokenSchema,
    TokensSchema,
)


logger = get_logger(app="[AUTH]", filename="[CONTROLLERS]")


class AuthControllers:
    _user_services = UserServices
    _auth_services = AuthServices
    _tokens_services = TokensServices

    @classmethod
    async def login(
        cls,
        _: Request,
        body: LoginRequestSchema,
    ):
        try:
            tokens = await cls._auth_services.issue_access_refresh_token(
                password=body.password,
                username=body.username,
            )

            return JSONResponse(
                content=jsonable_encoder(tokens.model_dump()),
                status_code=status.HTTP_200_OK,
            )
        except NoJwtTokenError:
            return JSONResponse(
                content=jsonable_encoder({"error": "JWT token has not been provided"}),
                status_code=status.HTTP_401_UNAUTHORIZED,
            )

    @classmethod
    async def logout(
        cls,
        _: Request,
        tokens: TokensSchema,
    ):
        try:
            await cls._tokens_services.add_tokens_to_black_list(tokens=tokens)

            return Response(status_code=status.HTTP_204_NO_CONTENT)
        except:
            return JSONResponse(
                content=jsonable_encoder({"error": "Internal server error"}),
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    @classmethod
    async def refresh_access_token(
        cls,
        _: Request,
        body: RefreshTokenSchema,
    ):
        try:
            token = await cls._auth_services.issue_new_access_if_refresh_is_valid(
                token=body.refresh
            )

            return JSONResponse(
                content=token.model_dump(),
                status_code=status.HTTP_201_CREATED,
            )
        except Exception as error:
            logger.error(str(error))
            return JSONResponse(
                content=jsonable_encoder({"error": str(error)}),
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
