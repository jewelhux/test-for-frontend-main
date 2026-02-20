from fastapi import status, Query
from fastapi.requests import Request
from fastapi.responses import JSONResponse, Response
from fastapi.encoders import jsonable_encoder

from files.errors.jwt_token_errors import NoJwtTokenError

from files.apps.user.schemas import UpdatePasswordSchema, UserSchema
from files.apps.user.services import UserServices


class UserControllers:
    services = UserServices

    @classmethod
    async def get_users(
        cls,
        limit: int | None = Query(10, ge=5, le=20),
        offset: int | None = Query(0, ge=0),
    ):
        try:
            users = await cls.services.get_users(
                limit=limit,
                offset=offset,
            )

            return JSONResponse(
                content=jsonable_encoder(users),
                status_code=status.HTTP_200_OK,
            )
        except NoJwtTokenError:
            return JSONResponse(
                content=jsonable_encoder({"error": "JWT token has not been provided"}),
                status_code=status.HTTP_401_UNAUTHORIZED,
            )

    @classmethod
    async def get_user(
        cls,
        request: Request,
        username: str | None = None,
    ):
        user_username = request.state.username
        # user_username = "root"
        if username is not None:
            user_username = username

        user = await cls.services.get_user(username=user_username)

        return JSONResponse(
            content=(jsonable_encoder(user.model_dump(exclude=("password",)))),
            status_code=status.HTTP_200_OK,
        )

    @classmethod
    async def create_user(cls, request: Request, body: UserSchema):
        # if user is superuser create user else raise error
        await cls.services.create_user(user_data=body)
        return Response(status_code=status.HTTP_201_CREATED)

    @classmethod
    async def update_password(
        cls, request: Request, username: str, body: UpdatePasswordSchema
    ):
        await cls.services.update_password(
            username=username,
            password=body.old_password,
            new_password=body.new_password,
        )
        return Response(
            status_code=status.HTTP_200_OK,
        )

    @classmethod
    async def delete_user(cls, _: Request, username: str):
        await cls.services.delete_user(username=username)

        return Response(status_code=status.HTTP_204_NO_CONTENT)
