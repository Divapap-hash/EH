# Reconnaissance Summary

## Scope

Reconnaissance dilakukan secara terkontrol pada mini-lab microservices lokal. Target hanya mencakup `localhost:8080` dan Docker network internal milik lab.

## Tools Used

| Tool | Purpose |
|---|---|
| docker ps | Melihat container aktif |
| docker network inspect | Memetakan network internal container |
| curl | Mengakses endpoint gateway dan service melalui gateway |
| jq | Merapikan output JSON |
| nmap | Validasi port gateway pada localhost |

## Discovered Services

| Service | Exposure | Description |
|---|---|---|
| gateway-service | localhost:8080 | Entry point utama |
| auth-service | internal Docker network | Login dummy |
| product-service | internal Docker network | Produk dan private object |
| admin-service | internal Docker network | Admin dashboard dan internal status |

## Discovered Endpoints

| Endpoint | Visibility | Description |
|---|---|---|
| /health | public through gateway | Health check |
| /gateway/routes | public through gateway | Route discovery |
| /auth/login | public through gateway | Login dummy |
| /products | public through gateway | Produk publik |
| /products/private/{owner} | authenticated | Private object |
| /admin/dashboard | authenticated | Admin function |
| /internal/status | exposed through gateway | Internal endpoint |

## Scenario A Observation

Pada Scenario A, hasil reconnaissance menunjukkan:

1. Gateway aktif pada port 8080.
2. Route dapat dilihat melalui `/gateway/routes`.
3. Login Alice berhasil dan menghasilkan token user.
4. Alice dapat mengakses object miliknya sendiri.
5. Alice tidak dapat mengakses object Bob, sehingga V2 tidak aktif.
6. Alice dapat mengakses `/admin/dashboard`, sehingga V1 aktif.
7. `/internal/status` terlihat melalui gateway, sehingga V3 aktif.

## Ethical Boundary

Reconnaissance hanya dilakukan pada lab lokal yang dibuat sendiri. Tidak ada scanning ke sistem publik, jaringan kampus, atau target pihak ketiga.
