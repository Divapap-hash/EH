# Service Map - Reconnaissance Terkontrol

## Architecture

```text
User / RL Agent
      |
      v
localhost:8080
gateway-service
      |
      +--> auth-service:8000
      +--> product-service:8000
      +--> admin-service:8000
Exposed Service
Service
Host Port
Container Port
Exposure
gateway-service
8080
8000
Exposed to localhost
auth-service
none
8000
Internal Docker network
product-service
none
8000
Internal Docker network
admin-service
none
8000
Internal Docker network

Discovered Routes
Endpoint
Method
Description
/health
GET
Gateway health check
/gateway/routes
GET
Route enumeration
/auth/login
POST
Dummy login
/products
GET
Public product list
/products/private/{owner}
GET
Private user object
/admin/dashboard
GET
Admin dashboard
/internal/status
GET
Internal status endpoint

Recon Boundary
Reconnaissance hanya dilakukan pada lab lokal menggunakan localhost dan Docker network internal. Tidak ada target eksternal yang diuji.
