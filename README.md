<div align="center">

![Workout FastAPI Hero Banner](docs/images/hero-banner.png)

# Workout FastAPI / ระบบ API บันทึกการออกกำลังกาย

**Python FastAPI REST API for Workout Activity & Member Tracking with OAuth2 JWT Authentication, Bcrypt Hashing & MySQL (PyMySQL)**

*บริการ REST API ด้วย Python FastAPI สำหรับดึงข้อมูลกิจกรรมการออกกำลังกายและสมาชิกจากฐานข้อมูล MySQL พร้อมระบบยืนยันตัวตนด้วย OAuth2 JWT และเข้ารหัสรหัสผ่านด้วย Bcrypt*

<p>
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Framework-FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/Database-MySQL%20(PyMySQL)-4479A1?style=flat-square&logo=mysql&logoColor=white" alt="MySQL" />
  <img src="https://img.shields.io/badge/Auth-JWT%20OAuth2-10B981?style=flat-square&logo=jsonwebtokens&logoColor=white" alt="JWT" />
  <img src="https://img.shields.io/badge/License-MIT-22C55E?style=flat-square" alt="MIT License" />
</p>

</div>

---

## English Documentation

### Overview
**Workout FastAPI** is a lightweight Python backend service built with **FastAPI**, **PyMySQL**, and **OAuth2 + JWT** (`python-jose` & `passlib`). It provides REST endpoints for retrieving workout activity submissions (`tb_workout_inputdata`) and member profiles (`tb_member`), along with a JWT authentication service (`/token`, `/users/me`). All database credentials, JWT signing secrets, and server bind settings are cleanly externalized into environment variables via `python-dotenv`.

### Key Features
- **Workout & Member REST Endpoints (`api.py`)**:
  - `GET /all_activity` — Lists workout activity logs ordered by `wo_datetimestamp DESC`.
  - `GET /member` — Lists registered members from `tb_member`.
- **OAuth2 Password Flow & JWT Auth (`main.py`)**:
  - `POST /token` — Verifies bcrypt-hashed credentials and issues signed `HS256` JWT bearer tokens.
  - `GET /users/me` — Protected endpoint returning the authenticated user profile.
- **Interactive OpenAPI Docs**: Automatic Swagger UI at `/docs` and ReDoc at `/redoc`.
- **Environment-Driven Configuration (`server.py` + `.env`)**: Zero hardcoded database passwords, JWT secret keys, or LAN IPs in source code.

### Tech Stack & Architecture
| Layer | Package | Role |
| :--- | :--- | :--- |
| **Web Framework** | `fastapi`, `uvicorn`, `pydantic` | Async REST API & automatic OpenAPI schema |
| **Authentication** | `python-jose[cryptography]`, `passlib[bcrypt]`, `python-multipart` | OAuth2 bearer flow, JWT signing, bcrypt password hashing |
| **Database** | `pymysql` | MySQL driver with `DictCursor` |
| **Configuration** | `python-dotenv` | Loads `.env` variables securely at runtime |

```text
Client / Mobile App
   │
   ├── POST /token, GET /users/me ──► FastAPI Auth Service (main.py) ──► JWT HS256 (.env secret)
   │
   └── GET /all_activity, /member ──► FastAPI Data Service (api.py)  ──► server.py ──► MySQL DB
```

### Project Structure
```text
workout-fastapi/
├── api.py               # FastAPI workout activity & member REST endpoints
├── main.py              # FastAPI OAuth2 + JWT authentication endpoints
├── server.py            # Environment-driven PyMySQL connection helper
├── test.py              # Standalone MySQL connectivity smoke test
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variable template (safe placeholders)
├── docs/
│   └── images/
│       └── hero-banner.png
├── .gitignore
├── LICENSE
└── README.md
```

### Setup & Usage
1. **Clone & Create Virtual Environment**:
   ```bash
   git clone https://github.com/nutthawut10/workout-fastapi.git
   cd workout-fastapi
   python -m venv .venv
   # Windows PowerShell:
   .\.venv\Scripts\Activate.ps1
   # macOS/Linux:
   source .venv/bin/activate
   ```
2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure Environment Variables**:
   ```bash
   cp .env.example .env
   ```
   Edit `.env` with your MySQL host/credentials and a strong random `JWT_SECRET_KEY`.
4. **Run the Services**:
   - **Workout & Member API**:
     ```bash
     python api.py
     # or: uvicorn api:app --host 0.0.0.0 --port 8000 --reload
     ```
   - **JWT Auth Service**:
     ```bash
     uvicorn main:app --host 0.0.0.0 --port 8001 --reload
     ```
   - **Test Database Connection**:
     ```bash
     python test.py
     ```
5. **Explore Interactive Docs**: Open `http://localhost:8000/docs` or `http://localhost:8001/docs`.

### Security Notes
- **Never commit `.env`**: `.gitignore` excludes `.env` and `.env.*` while keeping `.env.example` as a safe template.
- Generate a cryptographically strong `JWT_SECRET_KEY` (e.g., `python -c "import secrets; print(secrets.token_hex(32))"`).
- Replace the in-memory `fake_users_db` in `main.py` with a parameterized database query and deploy behind HTTPS in production.

---

## เอกสารภาษาไทย (Thai Documentation)

### ภาพรวมโปรเจกต์
**Workout FastAPI** เป็นระบบหลังบ้าน (Backend REST API) ที่พัฒนาด้วย **Python FastAPI** เชื่อมต่อฐานข้อมูล **MySQL** ผ่าน **PyMySQL** สำหรับจัดการและดึงข้อมูลกิจกรรมการออกกำลังกาย (`tb_workout_inputdata`) และข้อมูลสมาชิก (`tb_member`) พร้อมบริการยืนยันตัวตนด้วย **OAuth2 JWT** และการเข้ารหัสรหัสผ่านแบบ **Bcrypt** โดยแยกค่าความลับทั้งหมดไว้ในไฟล์ `.env`

### ฟีเจอร์หลัก
- **API ข้อมูลการออกกำลังกายและสมาชิก (`api.py`)**:
  - `GET /all_activity` — ดึงรายการกิจกรรมการออกกำลังกายทั้งหมด เรียงตามเวลาล่าสุด
  - `GET /member` — ดึงรายชื่อสมาชิกทั้งหมดจากฐานข้อมูล
- **ระบบยืนยันตัวตน OAuth2 & JWT (`main.py`)**:
  - `POST /token` — ตรวจสอบชื่อผู้ใช้/รหัสผ่าน (Bcrypt) และออก Access Token แบบ JWT (`HS256`)
  - `GET /users/me` — ตรวจสอบ Bearer Token เพื่อดึงข้อมูลผู้ใช้ปัจจุบัน
- **เอกสาร API อัตโนมัติ**: รองรับ Swagger UI (`/docs`) และ ReDoc (`/redoc`)
- **ตั้งค่าผ่าน Environment Variables**: ไม่มีการฝังรหัสผ่านฐานข้อมูล, JWT Secret Key หรือ IP ภายในไว้ในโค้ด

### การติดตั้งและใช้งาน
1. สร้าง Virtual Environment และติดตั้งแพ็กเกจ:
   ```bash
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. คัดลอกไฟล์ `.env.example` เป็น `.env` แล้วกรอกข้อมูลฐานข้อมูล MySQL และ `JWT_SECRET_KEY`
3. รันเซิร์ฟเวอร์:
   - API ข้อมูลกิจกรรม/สมาชิก: `python api.py` หรือ `uvicorn api:app --reload`
   - API ยืนยันตัวตน JWT: `uvicorn main:app --port 8001 --reload`
   - ทดสอบการเชื่อมต่อฐานข้อมูล: `python test.py`

### ข้อควรระวังด้านความปลอดภัย
- ห้าม commit ไฟล์ `.env` ขึ้น Git (ไฟล์ `.gitignore` ป้องกันไว้แล้ว)
- ควรสุ่ม `JWT_SECRET_KEY` ที่มีความยาวและปลอดภัยสูงก่อนใช้งานจริง
- สำหรับระบบ Production ควรเชื่อมตารางผู้ใช้จริงในฐานข้อมูลแทน `fake_users_db` และเปิดใช้งานผ่าน HTTPS

---

## License / สัญญาอนุญาต
This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.
