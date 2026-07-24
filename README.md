<h1 align="center">🚌 BMTC Bus Pass Management System</h1>

<p align="center">
  <b>A full-stack web app that digitizes the BMTC bus pass process — apply online, admin approves, pay, get your pass activated & auto-expired. No paperwork needed.</b>
</p>

<p align="center">
  <a href="https://busspass-pro.onrender.com/" target="_blank">
    <img src="https://img.shields.io/badge/🌐 Live Demo-busspass--pro.onrender.com-brightgreen?style=for-the-badge" alt="Live Demo"/>
  </a>
  <img src="https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/Flask-2.x-black?style=for-the-badge&logo=flask" />
  <img src="https://img.shields.io/badge/MySQL-TiDB-orange?style=for-the-badge&logo=mysql" />
  <img src="https://img.shields.io/badge/Deployed-Render-46E3B7?style=for-the-badge&logo=render" />
</p>

---

## 🔗 Live Demo

👉 **[https://busspass-pro.onrender.com/](https://busspass-pro.onrender.com/)**

> ⚠️ Hosted on Render free tier — may take 30–60 seconds to wake up on first visit.

---

## 📌 About the Project

The **BMTC Bus Pass Management System** is a role-based web application built to replace the traditional, paper-based bus pass issuance system used by BMTC (Bangalore Metropolitan Transport Corporation).

Passengers can register, apply for a monthly/yearly bus pass, make payments, and track their pass status — all online. Admins can review, approve or reject applications, manage users, routes, and view analytics — from a dedicated dashboard.

---

## ✨ Features

### 👤 Passenger Side
- 📝 Register & Login securely
- 🎟️ Apply for bus pass (Monthly / Yearly)
- 💰 Automatic concession pricing based on category (Student, Senior Citizen, Defense, Differently-abled, General)
- 💳 Online payment to activate pass
- 📲 View pass with QR Code
- 📜 Pass history & renewal
- 🔔 Alerts & Notifications
- 💬 Submit feedback
- 👤 Edit profile & change password

### 🛡️ Admin Side
- 🔐 Separate admin login
- ✅ Approve / Reject pass applications
- 👥 Manage all passengers
- 🗺️ Manage bus routes
- 📊 Stats & Analytics dashboard
- 📋 View all active/expired passes
- 💬 Read passenger feedback

### ⚙️ System Features
- 🔄 **Auto-expiration** — passes automatically expire when end date passes (no cron needed)
- 🆔 **Relational DB integrity** — all tables linked via `passenger_id` foreign key
- 🛡️ **Input sanitization** — whitespace stripping on all fields
- 📱 **PWA support** — installable on mobile like a native app

---

## 📸 Screenshots

### Passenger Flow

| Login Page | Register Page |
|-----------|--------------|
| ![Login](docs/screenshots/01_login_page.png) | ![Register](docs/screenshots/02_register_page.png) |

| Passenger Dashboard | Apply for Pass |
|--------------------|---------------|
| ![Dashboard](docs/screenshots/03_passenger_dashboard.png) | ![Apply Pass](docs/screenshots/04_apply_pass_form.png) |

| View Pass with QR Code | Pass History |
|------------------------|-------------|
| ![View Pass QR](docs/screenshots/05_view_pass_qr.png) | ![Pass History](docs/screenshots/08_pass_history.png) |

### Admin Flow

| Admin Dashboard | Manage Applications |
|----------------|---------------------|
| ![Admin Dashboard](docs/screenshots/12_admin_dashboard.png) | ![Manage Applications](docs/screenshots/13_manage_applications.png) |

| Manage Users | Stats & Analytics |
|-------------|-------------------|
| ![Manage Users](docs/screenshots/15_manage_users.png) | ![Stats](docs/screenshots/16_stats_analytics.png) |

---

## 🗃️ Database Schema

```
passenger          ← Core user table (passenger_id PK)
    │
    ├── pass_application  (passenger_id FK)
    │       │
    │       └── pass      (application_id FK)
    │               │
    │               └── payment  (pass_id FK)
    │
    └── admin      ← Separate admin credentials table
```

### ER Diagram
![ER Diagram](docs/screenshots/er_diagram.png)

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.11, Flask |
| Database | MySQL (TiDB Cloud) |
| Frontend | HTML5, CSS3, JavaScript |
| Auth | Flask Sessions |
| DB Driver | `mysql-connector-python` |
| Deployment | Render (Gunicorn) |
| PWA | `manifest.json` + Service Worker |

---

## 🚀 Run Locally

### 1. Clone the repo
```bash
git clone https://github.com/raghu1821/busspass-pro.git
cd busspass-pro
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate  # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
Create a `.env` file in the root directory:
```env
DB_HOST=your_mysql_host
DB_USER=your_mysql_user
DB_PASSWORD=your_mysql_password
DB_NAME=buspassdb
SECRET_KEY=your_secret_key
```

### 5. Run the app
```bash
python app.py
```

Visit `http://localhost:5000` in your browser.

---

## 📁 Project Structure

```
busspass-pro/
├── app.py                  # Main Flask app — all routes, DB migration logic
├── gunicorn.conf.py        # Gunicorn config for Render deployment
├── requirements.txt        # Python dependencies
├── bus.sql                 # Database schema (DDL)
├── templates/              # HTML templates (Jinja2)
│   ├── index.html
│   ├── dashboard.html
│   ├── admin.html
│   └── ...
├── static/                 # CSS, JS, icons, PWA manifest
│   ├── style.css
│   ├── manifest.json
│   └── sw.js
├── docs/
│   ├── screenshots/        # App screenshots
│   └── build_report.py     # Auto-generates project Word report
└── scripts/                # DB utility scripts
```

---

## 👨‍💻 Author

**Raghavendra** — [@raghu1821](https://github.com/raghu1821)

---

## 📄 License

This project was built as an academic mini-project for **BCS403 — Database Management Systems**.
