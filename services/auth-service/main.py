from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="auth-service",
    description="Dummy authentication service for ethical hacking RL lab",
    version="1.0.0"
)

USERS = {
    "alice": {"password": "alice123", "role": "user"},
    "bob": {"password": "bob123", "role": "user"},
    "admin": {"password": "admin123", "role": "admin"}
}

class LoginRequest(BaseModel):
    username: str
    password: str

@app.get("/health")
def health():
    return {"service": "auth-service", "status": "ok"}

@app.post("/auth/login")
def login(payload: LoginRequest):
    user = USERS.get(payload.username)
    if not user or user["password"] != payload.password:
        raise HTTPException(status_code=401, detail="Invalid username or password")
    
    token = f"token-{payload.username}-{user['role']}"
    return {
        "message": "login_success",
        "username": payload.username,
        "role": user["role"],
        "token": token,
        "token_type": "Bearer"
    }

@app.get("/auth/users")
def users():
    return {"users": [{"username": k, "role": v["role"]} for k, v in USERS.items()]}

