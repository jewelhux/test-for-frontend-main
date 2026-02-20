from typing import List

from fastapi import APIRouter

from files.apps.auth.controllers import AuthControllers
from files.apps.auth.schemas import TokensSchema, AccessTokenSchema

auth_router = APIRouter(tags=["auth"])

auth_router.add_api_route(
    methods=["POST"],
    endpoint=AuthControllers.login,
    path="/login",
    response_model=TokensSchema,
    summary="Войти в систему",
    description="Войти в систему по имени пользователя и паролю",
)
auth_router.add_api_route(
    methods=["POST"],
    endpoint=AuthControllers.logout,
    path="/logout",
    response_model=None,
    summary="Выйти из системы",
    description="Добавить токены в чёрный список",
)
auth_router.add_api_route(
    methods=["POST"],
    endpoint=AuthControllers.refresh_access_token,
    path="/refresh",
    response_model=AccessTokenSchema,
    description="Обновить access token",
    summary="Обновить access token используя refrhes token",
)
