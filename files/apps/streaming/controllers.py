import asyncio
import json

from fastapi import Query
from fastapi.requests import Request
from fastapi.responses import StreamingResponse

CHUNK_SIZE = 5


async def generate_sse(
    text: str,
    limit: int = 0,
    interval: float = 0.1,
):
    try:
        content = text
        limit = int(limit)
        if limit > 0 and limit < len(content):
            content = content[:limit]

        counter = 0
        for i in range(0, len(content), CHUNK_SIZE):
            chunk = content[i : i + CHUNK_SIZE]

            data = {
                "id": counter,
                "content": chunk,
                "event": "message",
            }
            data_json = json.dumps(data, ensure_ascii=False)

            yield f"data: {data_json}\n\n"

            counter += 1
            await asyncio.sleep(interval)

        # Send explicit end event after all chunks are sent
        end_data = json.dumps(
            {
                "id": -1,
                "content": "",
                "event": "end",
            },
            ensure_ascii=False,
        )
        yield f"data: {end_data}\n\n"
    except Exception as error:
        print(error)


class StreamingControllers:
    @classmethod
    async def get_table_response(
        cls,
        _: Request,
        limit=Query(
            default=0,
            description="Ограничение количества возвращаемого текста",
        ),
    ):
        """
        Returns SSE response with res_table content chunked at 0.1 second intervals.
        """
        from files.apps.streaming.const import RES_TABLE

        return StreamingResponse(
            generate_sse(text=RES_TABLE, limit=limit),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
            },
        )

    @classmethod
    async def get_code_response(
        cls,
        _: Request,
        limit=Query(
            default=0,
            description="Ограничение количества возвращаемого текста",
        ),
    ):
        """
        Returns SSE response with res_code content chunked at 0.1 second intervals.
        """
        from files.apps.streaming.const import RES_CODE

        return StreamingResponse(
            generate_sse(text=RES_CODE, limit=limit),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
            },
        )
