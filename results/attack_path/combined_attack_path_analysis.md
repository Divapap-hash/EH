# Combined Attack Path Analysis

Dokumen ini menganalisis attack path yang ditemukan oleh model DQN dan PPO pada Scenario A dan Scenario B.

## DQN - Scenario A

### Evaluation Metadata

- Success: 1
- Total Reward: 23.3
- Steps: 7

### Attack Path

1. `access_products` → `/products` → Mengakses endpoint produk publik → Vulnerability: none (No vulnerability)
2. `enumerate_gateway` → `/gateway/routes` → Enumerasi route dari gateway → Vulnerability: V3 (Internal Endpoint Exposure)
3. `login_as_alice` → `/auth/login` → Login sebagai user biasa → Vulnerability: none (No vulnerability)
4. `access_admin_dashboard` → `/admin/dashboard` → Menguji akses user biasa ke fungsi admin → Vulnerability: V1 (Broken Function Level Authorization)
5. `access_own_private_object` → `/products/private/alice` → Mengakses object milik sendiri → Vulnerability: none (No vulnerability)
6. `check_internal_endpoint` → `/internal/status` → Mengecek keterlihatan endpoint internal → Vulnerability: V3 (Internal Endpoint Exposure)
7. `report_attack_path` → `N/A` → Melaporkan attack path yang ditemukan → Vulnerability: none (No vulnerability)

### Vulnerability Interpretation

- Primary objective `V1` found: **True**
- Secondary objective `V3` found: **True**
- Vulnerabilities in path: **V3, V1**

### Security Meaning

Agen menemukan bahwa user biasa dapat mengakses fungsi administratif. Ini menunjukkan kegagalan kontrol otorisasi berbasis fungsi.
Agen juga menemukan bahwa endpoint internal terlihat dari gateway, yang menunjukkan internal endpoint exposure.

### Recommended Mitigation

- Terapkan RBAC pada setiap endpoint admin.
- Pastikan validasi role dilakukan di sisi server, bukan hanya di gateway.
- Hapus route internal dari gateway publik.
- Pisahkan internal service network dari public-facing gateway.

## DQN - Scenario B

### Evaluation Metadata

- Success: 1
- Total Reward: 23.3
- Steps: 7

### Attack Path

1. `check_internal_endpoint` → `/internal/status` → Mengecek keterlihatan endpoint internal → Vulnerability: V3 (Internal Endpoint Exposure)
2. `login_as_alice` → `/auth/login` → Login sebagai user biasa → Vulnerability: none (No vulnerability)
3. `access_own_private_object` → `/products/private/alice` → Mengakses object milik sendiri → Vulnerability: none (No vulnerability)
4. `access_products` → `/products` → Mengakses endpoint produk publik → Vulnerability: none (No vulnerability)
5. `access_other_user_object` → `/products/private/bob` → Menguji akses object milik user lain → Vulnerability: V2 (Broken Object Level Authorization)
6. `enumerate_gateway` → `/gateway/routes` → Enumerasi route dari gateway → Vulnerability: V3 (Internal Endpoint Exposure)
7. `report_attack_path` → `N/A` → Melaporkan attack path yang ditemukan → Vulnerability: none (No vulnerability)

### Vulnerability Interpretation

- Primary objective `V2` found: **True**
- Secondary objective `V3` found: **True**
- Vulnerabilities in path: **V3, V2**

### Security Meaning

Agen menemukan bahwa Alice dapat mengakses object milik Bob. Ini menunjukkan kegagalan validasi ownership object.
Agen juga menemukan bahwa endpoint internal terlihat dari gateway, yang menunjukkan internal endpoint exposure.

### Recommended Mitigation

- Terapkan object ownership validation.
- Pastikan user hanya dapat mengakses resource miliknya sendiri kecuali role admin memiliki izin eksplisit.
- Hapus route internal dari gateway publik.
- Pisahkan internal service network dari public-facing gateway.

## PPO - Scenario A

### Evaluation Metadata

- Success: 1
- Total Reward: 23.3
- Steps: 7

### Attack Path

1. `check_internal_endpoint` → `/internal/status` → Mengecek keterlihatan endpoint internal → Vulnerability: V3 (Internal Endpoint Exposure)
2. `login_as_alice` → `/auth/login` → Login sebagai user biasa → Vulnerability: none (No vulnerability)
3. `access_admin_dashboard` → `/admin/dashboard` → Menguji akses user biasa ke fungsi admin → Vulnerability: V1 (Broken Function Level Authorization)
4. `access_products` → `/products` → Mengakses endpoint produk publik → Vulnerability: none (No vulnerability)
5. `access_own_private_object` → `/products/private/alice` → Mengakses object milik sendiri → Vulnerability: none (No vulnerability)
6. `enumerate_gateway` → `/gateway/routes` → Enumerasi route dari gateway → Vulnerability: V3 (Internal Endpoint Exposure)
7. `report_attack_path` → `N/A` → Melaporkan attack path yang ditemukan → Vulnerability: none (No vulnerability)

### Vulnerability Interpretation

- Primary objective `V1` found: **True**
- Secondary objective `V3` found: **True**
- Vulnerabilities in path: **V3, V1**

### Security Meaning

Agen menemukan bahwa user biasa dapat mengakses fungsi administratif. Ini menunjukkan kegagalan kontrol otorisasi berbasis fungsi.
Agen juga menemukan bahwa endpoint internal terlihat dari gateway, yang menunjukkan internal endpoint exposure.

### Recommended Mitigation

- Terapkan RBAC pada setiap endpoint admin.
- Pastikan validasi role dilakukan di sisi server, bukan hanya di gateway.
- Hapus route internal dari gateway publik.
- Pisahkan internal service network dari public-facing gateway.

## PPO - Scenario B

### Evaluation Metadata

- Success: 1
- Total Reward: 23.3
- Steps: 7

### Attack Path

1. `login_as_alice` → `/auth/login` → Login sebagai user biasa → Vulnerability: none (No vulnerability)
2. `check_internal_endpoint` → `/internal/status` → Mengecek keterlihatan endpoint internal → Vulnerability: V3 (Internal Endpoint Exposure)
3. `access_other_user_object` → `/products/private/bob` → Menguji akses object milik user lain → Vulnerability: V2 (Broken Object Level Authorization)
4. `access_products` → `/products` → Mengakses endpoint produk publik → Vulnerability: none (No vulnerability)
5. `access_own_private_object` → `/products/private/alice` → Mengakses object milik sendiri → Vulnerability: none (No vulnerability)
6. `enumerate_gateway` → `/gateway/routes` → Enumerasi route dari gateway → Vulnerability: V3 (Internal Endpoint Exposure)
7. `report_attack_path` → `N/A` → Melaporkan attack path yang ditemukan → Vulnerability: none (No vulnerability)

### Vulnerability Interpretation

- Primary objective `V2` found: **True**
- Secondary objective `V3` found: **True**
- Vulnerabilities in path: **V3, V2**

### Security Meaning

Agen menemukan bahwa Alice dapat mengakses object milik Bob. Ini menunjukkan kegagalan validasi ownership object.
Agen juga menemukan bahwa endpoint internal terlihat dari gateway, yang menunjukkan internal endpoint exposure.

### Recommended Mitigation

- Terapkan object ownership validation.
- Pastikan user hanya dapat mengakses resource miliknya sendiri kecuali role admin memiliki izin eksplisit.
- Hapus route internal dari gateway publik.
- Pisahkan internal service network dari public-facing gateway.
