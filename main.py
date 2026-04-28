from fastapi import FastAPI
from app.websocket.routes import router as websocket_router

app = FastAPI()

app.include_router(websocket_router)

@app.get("/")
def root():
    return {"message": "Live Tracking System Running"}