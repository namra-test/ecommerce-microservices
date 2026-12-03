
from fastapi import FastAPI

app = FastAPI(title="User Service")

users = [
    {"id": 1, "name": "John", "email": "john@example.com"},
    {"id": 2, "name": "Alice", "email": "alice@example.com"}
]

@app.get("/health")
def health():
    return {"status": "healthy", "service": "user-service"}

@app.get("/users")
def get_users():
    return users

@app.get("/users/{user_id}")
def get_user(user_id: int):
    for user in users:
        if user["id"] == user_id:
            return user

    return {"error": "User not found"}
