from typing import List

from fastapi import APIRouter

from files.apps.user.controllers import UserControllers
from files.apps.user.schemas import (
    UserSchema,
)

user_router = APIRouter(tags=["user"])

user_router.add_api_route(
    methods=["GET"],
    endpoint=UserControllers.get_users,
    path="/get-users",
    response_model=List[UserSchema],
    summary="Список пользователей",
    description="Получить список пользователей",
)
user_router.add_api_route(
    methods=["GET"],
    endpoint=UserControllers.get_user,
    path="/get-user/{username}",
    response_model=UserSchema,
    summary="Получить пользователя",
    description="Получить данные пользователя по имени пользователя",
)
user_router.add_api_route(
    methods=["POST"],
    endpoint=UserControllers.create_user,
    path="/create",
    response_model=None,
    summary="Создать пользователя",
)
user_router.add_api_route(
    methods=["PATCH"],
    endpoint=UserControllers.update_password,
    path="/change-password/{username}",
    response_model=None,
    summary="Изменить пароль пользователя",
)
user_router.add_api_route(
    methods=["DELETE"],
    endpoint=UserControllers.delete_user,
    path="/delete/{username}",
    response_model=None,
    summary="Удалить пользователя",
    description="Удалить пользователя и все связанные с ним сущности",
)
