# SHP Auto Checkout Bot 🤖

Bot Telegram & Web Dashboard untuk Auto Checkout Shopee dengan integrasi Snif API.

## 🚀 Fitur Utama

### Bot Telegram
- ✅ `/start` - Menu utama bot
- ✅ `/login` - Login akun Shopee (simpan session)
- ✅ `/checkout` - Trigger auto checkout sekarang
- ✅ `/schedule` - Jadwalkan auto checkout
- ✅ `/status` - Cek status order terbaru
- ✅ `/history` - Riwayat checkout (last 10)
- ✅ `/config` - Setup item & preferensi
- ✅ `/payment` - Pilih metode pembayaran
- ✅ `/voucher` - Apply voucher otomatis
- ✅ `/analytics` - Laporan auto checkout
- ✅ `/help` - Bantuan & dokumentasi
- ✅ `/admin` - Panel admin (untuk owner)

### Web Dashboard
- ✅ Authentication & login akun Shopee
- ✅ Management item untuk auto checkout
- ✅ Jadwal & trigger checkout
- ✅ Real-time checkout logs
- ✅ Riwayat order & analytics
- ✅ Setting otomatis (voucher, pembayaran, dll)
- ✅ User management (admin only)

### Auto Checkout Engine
- ✅ Add to cart otomatis
- ✅ Pilih varian otomatis
- ✅ Apply voucher otomatis
- ✅ Pilih metode pembayaran
- ✅ Konfirmasi order otomatis
- ✅ Retry mechanism
- ✅ Error handling & notification
- ✅ Session persistence

### Integrasi Snif API
- ✅ Scraping data produk Shopee
- ✅ Real-time stock monitoring
- ✅ Price tracking
- ✅ Seller analytics

## 📋 Requirements

- Python 3.8+
- Telegram Bot Token (dari @BotFather)
- Snif API Key & Secret
- Chrome/Chromium untuk Selenium

## 🔧 Instalasi

### 1. Clone Repository
```bash
git clone https://github.com/gazalahsalamah70-creator/tokoberkah.git
cd tokoberkah
```

### 2. Setup Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# atau
venv\Scripts\activate  # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables
```bash
cp .env.example .env
# Edit .env dengan konfigurasi Anda
```

### 5. Inisialisasi Database
```bash
python -m backend.database
```

### 6. Jalankan Bot & API

**Terminal 1 - Bot Telegram:**
```bash
python -m backend.bot
```

**Terminal 2 - Web API:**
```bash
python -m backend.app
```

Web akan accessible di: http://localhost:8000

## 📱 Penggunaan Bot Telegram

### Setup Awal
1. Start bot dengan `/start`
2. Login dengan `/login` (scan QR atau input credensial)
3. Configure item dengan `/config`
4. Setup pembayaran dengan `/payment`

### Auto Checkout
```
/checkout - Checkout sekarang
/schedule 14:30 - Checkout jam 14:30
/status - Cek order terbaru
/history - Lihat 10 checkout terakhir
```

## 🌐 Web Dashboard

Akses di `http://localhost:8000`

- **Dashboard** - Overview & quick stats
- **Items** - Manage item untuk checkout
- **Schedule** - Buat jadwal checkout
- **Logs** - Real-time logs
- **Orders** - Riwayat order
- **Settings** - Konfigurasi lengkap
- **Analytics** - Report & statistics

## 🔑 API Endpoints

```
POST   /api/auth/login
GET    /api/auth/profile
POST   /api/checkout/start
GET    /api/checkout/status
GET    /api/orders
GET    /api/orders/{id}
POST   /api/items
GET    /api/items
DELETE /api/items/{id}
POST   /api/schedule
GET    /api/schedule
DELETE /api/schedule/{id}
```

## 📊 Database Schema

- `users` - Akun pengguna
- `accounts` - Akun Shopee terdaftar
- `items` - Item untuk auto checkout
- `schedules` - Jadwal auto checkout
- `orders` - Riwayat order
- `payments` - Metode pembayaran
- `vouchers` - Voucher setting
- `logs` - Activity logs

## 🚨 Troubleshooting

### Bot tidak merespons
1. Check token Telegram di `.env`
2. Pastikan internet stabil
3. Lihat logs: `tail -f logs/tokoberkah.log`

### Auto checkout gagal
1. Verify Shopee session valid
2. Check Snif API credentials
3. Lihat detail error di dashboard logs
4. Retry dengan `/checkout` command

### Web tidak bisa diakses
1. Check API sudah jalan: `http://localhost:8000/health`
2. Verify firewall rules
3. Check port 8000 sudah tersedia

## ⚠️ Disclaimer

Bot ini hanya untuk tujuan edukasi & personal use. Gunakan dengan bijak dan sesuai dengan ToS Shopee.

## 📝 License

MIT License - Bebas digunakan & dimodifikasi

## 💬 Support

Berapapun pertanyaan atau issue, hubungi admin via Telegram bot.

---

**Version:** 1.0.0
**Last Updated:** 2026-08-14
**Status:** ✅ Production Ready