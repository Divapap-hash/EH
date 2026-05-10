# Rules of Engagement

## 1. Scope

Eksperimen hanya dilakukan pada mini-lab microservices lokal yang dibuat khusus untuk proyek UAS Ethical Hacking.

## 2. Authorized Target

Target yang boleh diuji:

| Target | Status |
|---|---|
| localhost:8080 | Authorized |
| Docker network eh-lab-net | Authorized |
| gateway-service | Authorized |
| auth-service | Authorized |
| product-service | Authorized |
| admin-service | Authorized |

## 3. Out of Scope

Target yang tidak boleh diuji:

| Target | Status |
|---|---|
| Sistem publik internet | Not authorized |
| Website pihak ketiga | Not authorized |
| Jaringan kampus | Not authorized |
| Sistem produksi | Not authorized |
| Akun nyata pengguna lain | Not authorized |

## 4. Allowed Activities

Aktivitas yang diperbolehkan:

1. Menjalankan service lokal.
2. Mengakses endpoint dummy.
3. Melakukan curl request ke localhost.
4. Mengaktifkan atau menonaktifkan vulnerability scenario.
5. Menjalankan RL environment pada lab sendiri.
6. Mengumpulkan log, screenshot, CSV, dan grafik eksperimen.

## 5. Prohibited Activities

Aktivitas yang tidak diperbolehkan:

1. Scanning target publik.
2. Brute force credential.
3. Eksploitasi sistem pihak ketiga.
4. Menggunakan payload destruktif.
5. Mengambil data nyata.
6. Menyebarkan akses, token, atau konfigurasi yang berbahaya.

## 6. Data Handling

Semua data pada eksperimen adalah data sintetik. Akun seperti alice, bob, dan admin adalah akun dummy. Token yang digunakan hanya berlaku pada lab lokal dan tidak memiliki nilai akses di luar eksperimen.

## 7. Reporting

Hasil eksperimen akan dilaporkan dalam bentuk technical report, experiment evidence, slide presentasi, poster ilmiah, dan demonstrasi teknis.

