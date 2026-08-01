# 📊 StatHub

StatHub merupakan aplikasi web berbasis Flask yang mengintegrasikan hasil **web scraping berita ekonomi** dengan **Web API Badan Pusat Statistik (BPS)**. Aplikasi ini bertujuan untuk menyediakan informasi berita ekonomi terbaru serta akses terhadap dataset statistik resmi BPS Kota Lubuklinggau dalam satu platform.

---

## 🌐 Demo & Repository

**Website**

https://yuliapratiwi.pythonanywhere.com

> Catatan: Website di-host menggunakan PythonAnywhere Free. Beberapa fitur yang memerlukan akses ke layanan eksternal (Web API BPS dan web scraping ANTARA) memiliki keterbatasan akibat kebijakan jaringan hosting gratis.

**Repository**

https://github.com/yuliapratiwii/stathub-bps

---

## ✨ Fitur

- Dashboard Statistik
- Web Scraping Berita Ekonomi ANTARA
- Penyimpanan Data ke SQLite
- Pencarian Berita
- Hapus Berita
- Riwayat Sinkronisasi Berita
- Integrasi Web API BPS
- Detail Dataset Statistik BPS
- Responsive Web Interface

---

## 🛠️ Teknologi

### Backend

- Python
- Flask
- SQLAlchemy
- Requests
- BeautifulSoup4

### Frontend

- HTML
- Bootstrap 5
- Jinja2

### Database

- SQLite

### API

- Web API BPS

---

## 📁 Struktur Project

```
StatHub
│
├── app.py
├── config.py
├── models.py
├── scraper.py
├── api_service.py
├── requirements.txt
├── .env.example
│
├── instance/
│   └── database.db
│
├── templates/
│
├── static/
│
└── README.md
```

---

## ⚙️ Instalasi

Clone repository

```bash
git clone https://github.com/yuliapratiwii/stathub-bps.git
```

Masuk ke folder project

```bash
cd stathub-bps
```

Install dependencies

```bash
pip install -r requirements.txt
```

Buat file `.env`

```
BPS_API_KEY=YOUR_BPS_API_KEY
BPS_DOMAIN=1674
```

Jalankan aplikasi

```bash
python app.py
```

Website dapat diakses melalui

```
http://127.0.0.1:5000
```

---

## 📌 Catatan

API Key BPS tidak disimpan di repository GitHub demi keamanan.

Untuk menjalankan fitur Data API BPS diperlukan konfigurasi file `.env`.

Pada deployment menggunakan PythonAnywhere Free, fitur sinkronisasi Web API BPS dan web scraping memiliki keterbatasan karena kebijakan outbound network dari layanan hosting.

---
