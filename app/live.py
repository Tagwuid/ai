from fastapi import APIRouter, WebSocket, WebSocketDisconnect

router = APIRouter()


@router.websocket("/v1/live")
async def live_check(websocket: WebSocket) -> None:
    await websocket.accept()
    await websocket.send_json(
        {"type": "ready", "module": "module1", "mode": "fake"}
    )

    word_index = 0
    try:
        while True:
            word = await websocket.receive_text()
            await websocket.send_json(
                {
                    "type": "word_reveal",
                    "word_index": word_index,
                    "word": word,
                    "status": "correct",
                }
            )
            word_index += 1
    except WebSocketDisconnect:
        return
