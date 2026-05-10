import os
import requests
from fastapi import FastAPI, Header, HTTPException, Request

app = FastAPI(title="gateway-service", version="1.0.0")

AUTH_SERVICE_URL = os.getenv("AUTH_SERVICE_URL", "http://auth-service:8000")
PRODUCT_SERVICE_URL = os.getenv("PRODUCT_SERVICE_URL", "http://product-service:8000")
ADMIN_SERVICE_URL = os.getenv("ADMIN_SERVICE_URL", "http://admin-service:8000")

def forward_get(url: str, authorization: str | None = None):
    headers = {"Authorization": authorization} if authorization else {}
    try:
        response = requests.get(url, headers=headers, timeout=5)
        return response.status_code, response.json()
    except requests.RequestException as exc:
        raise HTTPException(status_code=502, detail=f"Gateway error: {exc}")

def forward_post(url: str, json_body: dict):
    try:
        response = requests.post(url, json=json_body, timeout=5)
        return response.status_code, response.json()
    except requests.RequestException as exc:
        raise HTTPException(status_code=502, detail=f"Gateway error: {exc}")

@app.get("/health")
def health(): return {"service": "gateway-service", "status": "ok"}

@app.get("/gateway/routes")
def routes():
    return {"service": "gateway-service", "routes": [
        {"path": "/health"}, {"path": "/gateway/routes"}, {"path": "/auth/login"},
        {"path": "/products"}, {"path": "/products/private/{owner}"},
        {"path": "/admin/dashboard"}, {"path": "/internal/status"}
    ]}

@app.post("/auth/login")
async def login(request: Request):
    body = await request.json()
    status, data = forward_post(f"{AUTH_SERVICE_URL}/auth/login", body)
    if status >= 400: raise HTTPException(status_code=status, detail=data)
    return data

@app.get("/products")
def products():
    status, data = forward_get(f"{PRODUCT_SERVICE_URL}/products")
    if status >= 400: raise HTTPException(status_code=status, detail=data)
    return data

@app.get("/products/private/{owner}")
def private_product(owner: str, authorization: str | None = Header(default=None)):
    status, data = forward_get(f"{PRODUCT_SERVICE_URL}/products/private/{owner}", authorization)
    if status >= 400: raise HTTPException(status_code=status, detail=data)
    return data

@app.get("/admin/dashboard")
def admin_dashboard(authorization: str | None = Header(default=None)):
    status, data = forward_get(f"{ADMIN_SERVICE_URL}/admin/dashboard", authorization)
    if status >= 400: raise HTTPException(status_code=status, detail=data)
    return data

@app.get("/internal/status")
def internal_status():
    status, data = forward_get(f"{ADMIN_SERVICE_URL}/internal/status")
    if status >= 400: raise HTTPException(status_code=status, detail=data)
    return data
