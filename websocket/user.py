import websockets
import asyncio

async def receive_loc():
    uri = "ws://localhost:8000/ws/order123/user"

    async with websockets.connect(uri) as ws:
        while True:
            data = await ws.recv()
            print("Received:", data)

asyncio.run(receive_loc())