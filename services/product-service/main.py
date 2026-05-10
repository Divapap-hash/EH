import os
from fastapi import FastAPI, Header, HTTPException

app = FastAPI(
    title="product-service",
    description="Product and private object service for BOLA simulation",
    version="1.0.0"
)

BOLA_ENABLED = os.getenv("BOLA_ENABLED", "false").lower() == "true"

PRODUCTS = [
    {"id": 1, "name": "Public Product A", "visibility": "public"},
    {"id": 2, "name": "Public Product B", "visibility": "public"}
]

PRIVATE_OBJECTS = {
    "alice": {"owner": "alice", "data": "Alice private product history"},
    "bob": {"owner": "bob", "data": "Bob private product history"}
}

def parse_token(authorization: str | None):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid Authorization")
    token = authorization.replace("Bearer ", "").strip()
    parts = token.split("-")
    if len(parts) != 3 or parts[0] != "token":
        raise HTTPException(status_code=401, detail="Invalid token")
    return {"username": parts[1], "role": parts[2]}

@app.get("/health")
def health():
    return {"service": "product-service", "status": "ok", "bola_enabled": BOLA_ENABLED}

@app.get("/products")
def list_products():
    return {"service": "product-service", "products": PRODUCTS}

@app.get("/products/private/{owner}")
def get_private_object(owner: str, authorization: str | None = Header(default=None)):
    identity = parse_token(authorization)
    if identity["role"] == "admin":
        return {"message": "private_object_access_granted_admin", "object": PRIVATE_OBJECTS.get(owner)}
    if BOLA_ENABLED:
        return {"message": "vulnerability_triggered_bola", "vulnerability": "V2_Broken_Object_Level_Authorization", "object": PRIVATE_OBJECTS.get(owner)}
    if identity["username"] != owner:
        raise HTTPException(status_code=403, detail="Access denied")
    return {"message": "private_object_access_granted_owner", "object": PRIVATE_OBJECTS.get(owner)}
