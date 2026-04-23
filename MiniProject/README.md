# 💊 Medi-Remind
### Pharmacy Inventory & Medicine Expiry Tracking System

A full-stack web app to track medicine stock, monitor expiry dates, predict demand, and manage suppliers — built with FastAPI + SQLite + HTML/JS.

---

## 📸 Screenshots

| Dashboard | Inventory | Alerts |
|-----------|-----------|--------|
| ![Dashboard](screenshots/dashboard.svg) | ![Inventory](screenshots/inventory.svg) | ![Alerts](screenshots/alerts.svg) |

---

## ⚙️ How to Run

### Step 1 — Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/MiniProject.git
cd MiniProject
```

### Step 2 — Create a virtual environment (recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac / Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Start the server
```bash
# Run from the root MiniProject/ folder
uvicorn backend.main:app --reload
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
```

### Step 5 — Open in browser
```
http://127.0.0.1:8000
```

> **That's it.** The app loads the dashboard automatically.

---

## 🔗 Pages

| Page | URL |
|------|-----|
| Dashboard | `http://127.0.0.1:8000` |
| Inventory | `http://127.0.0.1:8000/static/inventory.html` |
| Suppliers | `http://127.0.0.1:8000/static/suppliers.html` |
| Alerts | `http://127.0.0.1:8000/static/alerts.html` |
| Reports | `http://127.0.0.1:8000/static/reports.html` |
| API Docs | `http://127.0.0.1:8000/docs` ← Swagger UI auto-generated |

---

## 📁 Project Structure

```
MiniProject/
├── backend/
│   ├── main.py              ← FastAPI app entry point
│   ├── database.py          ← SQLAlchemy DB connection
│   ├── models.py            ← DB table definitions
│   ├── schemas.py           ← Pydantic request/response schemas
│   ├── crud.py              ← Database operations (Create/Read/Update/Delete)
│   ├── routers/
│   │   ├── medicines.py     ← /medicines API endpoints
│   │   ├── inventory.py     ← /inventory API endpoints
│   │   ├── suppliers.py     ← /suppliers API endpoints
│   │   ├── dashboard.py     ← /dashboard stats endpoint
│   │   ├── advanced.py      ← AI prediction endpoints
│   │   └── reports.py       ← PDF report generation
│   └── logic/
│       ├── expiry.py        ← Expiry status classifier (Red/Yellow/Green)
│       ├── ai_prediction.py ← Demand prediction logic
│       └── decision_support.py ← Restocking recommendations
├── frontend/
│   ├── index.html           ← Dashboard page
│   ├── inventory.html       ← Inventory management
│   ├── suppliers.html       ← Supplier management
│   ├── alerts.html          ← Expiry alerts
│   ├── reports.html         ← PDF report download
│   ├── css/styles.css
│   └── js/
│       ├── app.js           ← Shared utilities
│       ├── dashboard.js     ← Dashboard chart + stats logic
│       └── inventory.js     ← Inventory table logic
├── screenshots/
│   ├── dashboard.svg
│   ├── inventory.svg
│   └── alerts.svg
├── requirements.txt
└── .gitignore
```

---

## 🛠️ Tech Stack

- **Backend:** Python 3.10+, FastAPI, Uvicorn
- **Database:** SQLite, SQLAlchemy ORM
- **Frontend:** HTML5, Tailwind CSS (CDN), Vanilla JavaScript, Chart.js
- **Reports:** ReportLab / FPDF (PDF generation)
- **AI Logic:** Scikit-learn, Pandas (demand prediction)

---

## 🔑 Key Features

- 🔴🟡🟢 Color-coded expiry status per medicine batch
- 📊 Dashboard with live inventory charts
- 🤖 AI demand prediction per medicine
- 🚨 Proactive alerts before medicines expire
- 📄 Auto-generated PDF inventory reports
- 🚚 Supplier management with lead time tracking
- 🔍 Interactive Swagger API docs at `/docs`

---

## 👥 

|   Name      |                        Role                                 |
|------       |                                                        -----|
| Maharajan E | Backend, API, AI Logic | Frontend, UI | DB Design, Testing |
