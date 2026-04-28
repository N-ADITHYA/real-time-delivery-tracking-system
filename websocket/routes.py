from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from websocket.manager import ConnectionManager
from services.location_service import update_location, get_latest_location

router = APIRouter()
manager = ConnectionManager()

@router.websocket("/ws/{order_id}/{role}")
async def websocket_endpoint(websocket: WebSocket, order_id: str, role: str):
    await manager.connect(order_id, websocket)

    # Send latest location if user joins late
    if role == "user":
        latest = get_latest_location(order_id)
        if latest:
            await websocket.send_json(latest)

    try:
        while True:
            data = await websocket.receive_json()

            if role == "rider":
                updated_data = update_location(order_id, data)

                await manager.broadcast(order_id, updated_data, websocket)

    except WebSocketDisconnect:
        manager.disconnect(order_id, websocket)