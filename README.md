# CineVerse - Movie Ticket Reservation System

Một hệ thống đặt vé xem phim trực tuyến full-stack tích hợp FastAPI, PostgreSQL, Redis, React, TypeScript và Vite.

## 🚀 Hướng Dẫn Cài Đặt & Khởi Chạy

### 1. Yêu Cầu Môi Trường
- **Node.js**: >= 20.0
- **Package Manager**: **`pnpm`** (Khuyến nghị version `10.34.3`). **Không sử dụng `npm` hoặc `yarn`**.
- **Python**: >= 3.11
- **Docker & Docker Compose** (Tùy chọn cho DB PostgreSQL & Redis).

---

### 2. Khởi Chạy Backend (FastAPI + PostgreSQL + Redis)

#### Cách A: Chạy với Docker (Khuyên dùng)
```bash
cd backend
docker-compose up --build -d
```

#### Cách B: Chạy thủ công trên máy cục bộ
```bash
cd backend
python -m venv venv

# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload --port 8000
```

---

### 3. Khởi Chạy Frontend (React + Vite)
```bash
cd frontend

# CHÚ Ý: Bắt buộc sử dụng pnpm install
pnpm install

# Khởi chạy dev server
pnpm dev
```

---

### 4. Đóng Gói / Chia Sẻ Mã Nguồn
Khi zip/nén dự án để chia sẻ, luôn loại trừ các thư mục phụ thuộc nặng:
- `backend/venv/`
- `frontend/node_modules/`
- `frontend/dist/`
- `backend/__pycache__/`
- `backend/.pytest_cache/`
- `backend/.coverage` / `backend/coverage.xml`
- `**/.git/`
