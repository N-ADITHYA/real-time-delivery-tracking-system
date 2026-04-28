import websockets
import asyncio
import json

async def send_location():
    uri = "ws://localhost:8000/ws/order123/rider"

    async with websockets.connect(uri) as ws:
        while True:
            data = {
                "lat": 12.96,
                "lng": 77.56
            }

            await ws.send(json.dumps(data))
            print("Sent:", data)
            await asyncio.sleep(3)

asyncio.run(send_location())