
from fastapi import APIRouter

from files.apps.streaming.controllers import StreamingControllers

streaming_router = APIRouter(tags=["streaming"])

streaming_router.add_api_route(
    methods=["GET"],
    endpoint=StreamingControllers.get_table_response,
    path="/get-table-response",
    summary="Получить таблицы",
)
streaming_router.add_api_route(
    methods=["GET"],
    endpoint=StreamingControllers.get_code_response,
    path="/get-code-response",
    summary="Получить код",
)
