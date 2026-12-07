import json

from starlette.websockets import WebSocket


class WebsocketConnectionManager:
    def __init__(self):
        self.active_connections : list = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast(self, data):
        for connection in self.active_connections.copy():
            try:
                await connection.send_json(data)
            except (RuntimeError, OSError):
                self.disconnect(connection)
