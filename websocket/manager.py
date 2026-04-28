from typing import Dict, List
from fastapi import WebSocket

class ConnectionManager:
    def __init__(self):
        self.connections: Dict[str, List[WebSocket]] = {}

    async def connect(self, order_id: str, websocket: WebSocket):
        await websocket.accept()

        if order_id not in self.connections:
            self.connections[order_id] = []

        self.connections[order_id].append(websocket)

    def disconnect(self, order_id: str, websocket: WebSocket):
        if order_id in self.connections:
            if websocket in self.connections[order_id]:
                self.connections[order_id].remove(websocket)

            if not self.connections[order_id]:
                del self.connections[order_id]

    async def broadcast(self, order_id: str, data: dict, sender: WebSocket):
        for conn in self.connections.get(order_id, []):
            if conn != sender:
                await conn.send_json(data)