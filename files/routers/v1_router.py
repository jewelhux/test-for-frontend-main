from fastapi import APIRouter

from files.apps.auth.router import auth_router
from files.apps.user.router import user_router
from files.apps.streaming.router import streaming_router

router = APIRouter(prefix="/api")

router.include_router(router=auth_router, prefix="/auth")
router.include_router(router=user_router, prefix="/user")
router.include_router(router=streaming_router, prefix="/streaming")
