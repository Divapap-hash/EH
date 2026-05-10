import os
from fastapi import FastAPI, Header, HTTPException

app = FastAPI(
    title="admin-service",
    description="Admin and internal endpoint service for BFLA and internal exposure simulation",
    version="1.0.0"
)

BFLA_ENABLED = os.getenv("BFLA_ENABLED", "true").lower() == "true"
INTERNAL_EXPOSURE_ENABLED = os.getenv("INTERNAL_EXPOSURE_ENABLED", "true").lower() == "true"

def parse_token(authorization: str | None):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid Authorization")
    parts = authorization.replace("Bearer ", "").strip().split("-")
    if len(parts) != 3 or parts[0] != "token":
        raise HTTPException(status_code=401, detail="Invalid token")
    return {"username": parts[1], "role": parts[2]}

@app.get("/health")
def health():
    return {"service": "admin-service", "status": "ok"}

@app.get("/admin/dashboard")
def admin_dashboard(authorization: str | None = Header(default=None)):
    identity = parse_token(authorization)
    if identity["role"] == "admin":
        return {"message": "admin_access_granted", "role": identity["role"]}
    if BFLA_ENABLED:
        return {"message": "vulnerability_triggered_bfla", "vulnerability": "V1_Broken_Function_Level_Authorization", "role": identity["role"]}
    raise HTTPException(status_code=403, detail="Access denied")

@app.get("/internal/status")
def internal_status():
    if not INTERNAL_EXPOSURE_ENABLED:
        raise HTTPException(status_code=404, detail="Not exposed")
    return {"message": "vulnerability_triggered_internal_exposure", "vulnerability": "V3_Internal_Endpoint_Exposure"}
