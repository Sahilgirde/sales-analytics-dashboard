# 📊 Sales Analytics Dashboard (Final Year B.Tech Project)

[![CI/CD Pipeline](https://github.com/yourusername/sales-analytics-dashboard/actions/workflows/main.yml/badge.svg)](https://github.com/yourusername/sales-analytics-dashboard/actions/workflows/main.yml)

> A full-stack web application for interactive sales data analysis, visualization, and predictive machine learning.
> Built with **React + TailwindCSS** on the frontend and **FastAPI + Pandas + Scikit-Learn + SQLite** on the backend.

---

## 🎓 Internship & Academic Documentation

This project contains comprehensive SDLC documentation required for a B.Tech Final Year / Internship submission:
- 📄 [Software Requirements Specification (SRS)](docs/SRS_DOCUMENT.md)
- 📊 [System Architecture (DFD & Sequence Diagrams)](docs/SYSTEM_ARCHITECTURE.md)
- 📝 [Final Project Report Template](docs/INTERNSHIP_REPORT.md)
- 🏃 [Agile Sprint Tracking Logs](docs/AGILE_SPRINTS.md)
- 📡 [API Documentation](docs/API_DOCUMENTATION.md)

---

## 🎯 Project Overview

The **Sales Analytics Dashboard** lets you upload raw sales datasets and instantly get rich analytics and intelligent insights:

| Feature | Details |
|---|---|
| 📤 CSV Upload | Drag-and-drop or click to upload with **Fuzzy Column Mapping** |
| 🧹 Auto Cleaning | Handles missing values, type coercion, duplicates |
| 🤖 Machine Learning | **Predictive Forecasting (ARIMA), Anomaly Detection (Isolation Forest), Market Basket Analysis (Apriori)** |
| 💰 KPI Cards | Revenue, Profit, Orders, Customers, Margin, Growth |
| 📈 Interactive Charts | Line (Trends), Bar (Products), Donut (Regions), Pie (Segments) |
| 🔐 Security | Secured via **JWT Authentication** |
| 📄 PDF Report | Download full analytics report |

---

## 🏗️ System Architecture

```
┌─────────────┐     HTTP/REST     ┌────────────────────┐     SQLite3   ┌─────────┐
│  React.js   │ ─────────────►    │  FastAPI (Python)  │ ──────────►   │ SQLite  │
│  TailwindCSS│ ◄─────────────    │  Pandas / Scikit   │ ◄──────────   └─────────┘
│  Chart.js   │    JSON/PDF       │  ReportLab (PDF)   │
└─────────────┘                   └────────────────────┘
     :3000                              :8000
```

---

## 📁 Folder Structure

```
sales-analytics-dashboard/
│
├── backend/
│   ├── main.py                  # FastAPI entry point
│   ├── .env                     # Environment variables
│   ├── requirements.txt         # Python dependencies
│   ├── sales_analytics.db       # SQLite Database
│   │
│   ├── routes/
│   │   └── analytics.py         # All API route handlers
│   │
│   ├── services/
│   │   ├── preprocessing.py     # CSV cleaning & Fuzzy Mapping
│   │   ├── analytics.py         # Pandas analysis functions
│   │   ├── ml_service.py        # ML Forecasting & Clustering
│   │   └── report.py            # PDF generation (ReportLab)
│   │
│   └── models/
│       └── schemas.py           # Pydantic request/response models
│
├── frontend/
│   ├── package.json
│   ├── tailwind.config.js
│   └── src/
│       ├── App.js               # Root component & page routing
│       ├── index.js             # React entry point
│       ├── index.css            # Tailwind directives
│       │
│       ├── pages/               # React Page Components
│       ├── components/          # Chart.js wrappers & UI widgets
│       └── services/
│           └── api.js           # Axios API client functions
│
└── dataset/
    ├── amazon_india_electronics.csv
    ├── bigbasket_grocery_sales.csv
    ├── blinkit_quick_commerce.csv
    ├── myntra_fashion_retail.csv
    └── zomato_food_delivery.csv
```

---

## 🚀 Setup Instructions

### Prerequisites

| Tool | Version |
|---|---|
| Python | ≥ 3.11 |
| Node.js | ≥ 18.x |

*(Note: No external database server is required, as this project uses built-in SQLite for simplified deployment.)*

### Step 1 — Clone & Navigate

```bash
git clone https://github.com/yourusername/sales-analytics-dashboard.git
cd sales-analytics-dashboard
```

### Step 2 — Backend Setup

```bash
cd backend

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate        # macOS/Linux
# venv\Scripts\activate.bat     # Windows

# Install dependencies
pip install -r requirements.txt

# Start the API server
uvicorn main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`
Swagger docs at `http://localhost:8000/docs`

### Step 3 — Frontend Setup

```bash
cd frontend

# Install Node packages
npm install

# Start the React dev server
npm start
```

The app will open at `http://localhost:3000`

---

## 🔌 API Documentation Highlights

### Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/upload-dataset` | Upload and clean a CSV file |
| `GET` | `/total-revenue` | KPI summary |
| `GET` | `/forecast` | **[ML]** Generate ARIMA sales forecasts |
| `GET` | `/anomalies` | **[ML]** Detect sales outliers |
| `GET` | `/market-basket` | **[ML]** Identify co-purchased items |
| `GET` | `/top-products` | Top products by revenue |
| `GET` | `/monthly-sales` | Monthly trend data |
| `GET` | `/download-report` | Download PDF report |

*See `docs/API_DOCUMENTATION.md` for full parameter details and JWT Auth instructions.*

---

## 📦 Indian Industry Datasets

This project utilizes 5 high-fidelity datasets sourced from the Indian market to rigorously test the Machine Learning modules and analytical features:

1. **Amazon India Electronics** (E-commerce B2B/B2C)
2. **BigBasket Grocery** (Market Basket analysis testing)
3. **Blinkit Quick Commerce** (Delivery anomalies & location clustering)
4. **Zomato Food Delivery** (Cuisine and order value trends)
5. **Myntra Fashion Retail** (Discount impacts and return rates)


---

## 🛠️ Tech Stack

### Backend
- **FastAPI** — High-performance async Python API framework
- **Pandas** — Data cleaning, aggregation, and analysis
- **Scikit-Learn / Statsmodels** — Machine learning inference (Forecasting, Clustering)
- **SQLite3** — Relational database for persistence
- **PyJWT / Passlib** — Security and Authentication
- **ReportLab** — PDF generation

### Frontend
- **React 18** — Component-based UI framework
- **TailwindCSS** — Utility-first CSS
- **Chart.js + react-chartjs-2** — Interactive chart library

---

## 💡 Key Design Decisions

1. **Fuzzy Column Mapping** — Allows the backend to accept CSVs with varying column names (e.g., `Order Date` vs `Date of Sale`) and automatically standardize them.
2. **SQLite Over MongoDB** — Migrated to SQLite to eliminate external dependencies, making the project vastly easier to deploy for academic grading and portfolio showcasing.
3. **In-memory DataFrame cache** — DataFrames are cached efficiently to avoid repeated DB reads on every filter change.
4. **Intelligent Endpoints** — Standard aggregation endpoints operate alongside complex ML inference endpoints seamlessly.

---

## 🎓 Academic / Portfolio Notes

This project is structured specifically to meet corporate and academic standards:
- ✅ **Full-stack architecture** with real-world patterns (React ↔ FastAPI ↔ SQLite)
- ✅ **Applied Artificial Intelligence** (Forecasting, Anomaly Detection)
- ✅ **Automated Testing & CI/CD** (GitHub Actions, Pytest)
- ✅ **Comprehensive SDLC Documentation** (SRS, Architecture Diagrams, Thesis Report)
- ✅ **Secure** (JWT Authentication, Password Hashing)

---

## 📜 License

MIT — free to use and modify for personal or commercial projects.
