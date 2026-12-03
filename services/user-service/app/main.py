from fastapi import FastAPI
from pathlib import Path
from datetime import datetime

app = FastAPI(title="User Service")

LOG_DIR = Path("/services/app/logs")
LOG_FILE = LOG_DIR / "user-service.log"

LOG_DIR.mkdir(parents=True, exist_ok=True)

users = [
    {"id": 1, "name": "John", "email": "john@example.com"},
    {"id": 2, "name": "Alice", "email": "alice@example.com"}
]


def write_log(message: str):
    with open(LOG_FILE, "a") as f:
        f.write(f"{datetime.now()} - {message}\n")


@app.get("/health")
def health():
    write_log("Health endpoint called")

    return {
        "status": "healthy",
        "service": "user-service"
    }


@app.get("/users")
def get_users():
    write_log("Users list requested")

    return users


@app.get("/users/{user_id}")
def get_user(user_id: int):
    write_log(f"User lookup for ID: {user_id}")

    for user in users:
        if user["id"] == user_id:
            return user

    return {"error": "User not found"}


@app.get("/logs")
def get_logs():
    if not LOG_FILE.exists():
        return {"logs": []}

    with open(LOG_FILE, "r") as f:
        return {
            "logs": f.readlines()
        }