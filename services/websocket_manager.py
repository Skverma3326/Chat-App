from fastapi import WebSocket

# 🔴 GLOBAL shared state
connections: dict[str, list[WebSocket]] = {}


# async def connect(room_id: str, websocket: WebSocket):
#     await websocket.accept()

#     if room_id not in connections:
#         connections[room_id] = []

#     connections[room_id].append(websocket)


# def disconnect(room_id: str, websocket: WebSocket):
#     connections[room_id].remove(websocket)

#     if not connections[room_id]:
#         del connections[room_id]


# async def broadcast(room_id: str, message: str):
#     if room_id not in connections:
#         return

#     for conn in connections[room_id]:
#         await conn.send_text(message)



class ConnectionManager:
    def __init__(self):
        self.active_connections: dict[str, list[WebSocket]] = {}

    async def connect(self, room_id: str, websocket: WebSocket):
        await websocket.accept()

        if room_id not in self.active_connections:
            self.active_connections[room_id] = []

        self.active_connections[room_id].append(websocket)

    def disconnect(self, room_id: str, websocket: WebSocket):
        if room_id in self.active_connections:
            if websocket in self.active_connections[room_id]:
                self.active_connections[room_id].remove(websocket)

            if not self.active_connections[room_id]:
                del self.active_connections[room_id]

    async def send_personal_message(self, message: str, websocket: WebSocket):
        await websocket.send_text(message)

    async def broadcast(self, room_id: str, message: str):
        if room_id not in self.active_connections:
            return

        dead_connections = []

        for connection in self.active_connections[room_id]:
            try:
                await connection.send_text(message)
            except:
                dead_connections.append(connection)

        for conn in dead_connections:
            self.disconnect(room_id, conn)


manager = ConnectionManager()
