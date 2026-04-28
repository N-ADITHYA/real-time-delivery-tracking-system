#  Real-Time Delivery Tracking System

A backend system inspired by apps like Uber and Swiggy that simulates live delivery tracking using WebSockets.

---

##  Overview

This project demonstrates how real-time tracking systems work under the hood using a push-based architecture.

Instead of repeatedly polling for location updates, the system streams live data efficiently using WebSockets and maintains only the latest state for fast access.

---

##  Features

-  Real-time location updates via WebSockets
-  Order-based connection grouping (multiple users per order)
-  Speed and ETA calculation
-  Late user join handling (instant state recovery)
-  Clean architecture (manager + service + routes)
-  In-memory / Redis-based state design (conceptual)

---

##  Architecture

###  Real-Time Location Streaming Pipeline

Rider → WebSocket → FastAPI → Connection Manager → Location Service → State Storage → Broadcast → User

###  Late Join / State Recovery Flow

User connects → Fetch latest state → Send immediately → Continue live updates

---

##  Tech Stack

- **FastAPI** (backend framework)
- **WebSockets** (real-time communication)
- **Python**
- **Uvicorn** (ASGI server)

---

##  Key Concepts

### 1. Push-based architecture
The server pushes updates to users instead of clients polling repeatedly.

### 2. State vs Stream separation
- Stream → live updates (WebSocket)
- State → latest location stored in memory

### 3. No heavy database writes
The system avoids writing every GPS update to a database, improving performance and scalability.

---

##  How to Run

```bash
uvicorn app.main:app --reload
