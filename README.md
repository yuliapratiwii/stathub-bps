# 📊 StatHub

StatHub merupakan aplikasi web berbasis Flask yang mengintegrasikan hasil **web scraping berita ekonomi** dengan **Web API Badan Pusat Statistik (BPS)**. Aplikasi ini bertujuan untuk menyediakan informasi berita ekonomi terbaru serta akses terhadap dataset statistik resmi BPS Kota Lubuklinggau dalam satu platform.

---

## 🌐 Website
https://yuliapratiwi.pythonanywhere.com

## 📂 Repository
https://github.com/yuliapratiwii/stathub-bps

## 🎥 Demo Video

https://github.com/user-attachments/assets/08547dab-e767-49f0-a29d-ea065a58d65f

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

## 🚀 Cara Menjalankan Aplikasi

### 1. Clone repository

```bash
git clone https://github.com/yuliapratiwii/stathub-bps.git
cd stathub-bps
```

### 2. Buat Virtual Environment

Disarankan menggunakan **Python 3.13**.

```bash
py -3.13 -m venv venv
```

### 3. Aktifkan Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
source venv/bin/activate
```

### 4. Install dependency

```bash
pip install -r requirements.txt
```

### 5. Buat file `.env`

```env
BPS_API_KEY=YOUR_BPS_API_KEY
BPS_DOMAIN=1674
```

### 6. Jalankan aplikasi

```bash
python app.py
```

### 7. Buka browser

```
http://127.0.0.1:5000
```

## 📌 Catatan

API Key BPS tidak disimpan di repository GitHub demi keamanan.

Untuk menjalankan fitur Data API BPS diperlukan konfigurasi file `.env`.

Pada deployment menggunakan PythonAnywhere Free, fitur sinkronisasi Web API BPS dan web scraping memiliki keterbatasan karena kebijakan outbound network dari layanan hosting.

---
