import time
import json
from core.redis_client import redis_client

DESTINATION = {
    "lat": 13.00,
    "lng": 77.60
}


def update_location(order_id: str, data: dict):
    current_time = time.time()

    prev_data = get_latest_location(order_id)

    if prev_data:
        dist = ((data["lat"] - prev_data["lat"])**2 + (data["lng"] - prev_data["lng"])**2) ** 0.5
        time_diff = current_time - prev_data["timestamp"]

        speed = dist / time_diff if time_diff > 0 else 0
    else:
        speed = 0

    dist_to_dest = ((data["lat"] - DESTINATION["lat"])**2 + (data["lng"] - DESTINATION["lng"])**2) ** 0.5

    eta = dist_to_dest / speed if speed > 0 else None

    updated = {
        "lat": data["lat"],
        "lng": data["lng"],
        "timestamp": current_time,
        "speed": speed,
        "eta": eta
    }

    # 🔥 Store in Redis
    redis_client.set(order_id, json.dumps(updated))

    return updated


def get_latest_location(order_id: str):
    data = redis_client.get(order_id)
    return json.loads(data) if data else None