# InsightFlow AI

**An AI-powered Business Intelligence platform for turning raw data into meaningful insights.**

InsightFlow AI is a full-stack analytics project that aims to combine automated data profiling, business analytics, machine learning, and AI-assisted insights in one platform.

## Current Features

- Upload CSV and Excel datasets.
- Validate uploaded files.
- Generate automated dataset profiles.
- Identify missing values and duplicate records.
- Calculate numerical statistics.
- Explore column-level information through a REST API.

## Technology Stack

| Area | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Data Analytics | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Frontend | React, Tailwind CSS |
| Data Visualization | Plotly |
| Database | PostgreSQL |

## Project Structure

```text
InsightFlow-AI/
├── backend/
│   ├── app/
│   │   ├── analytics/
│   │   ├── api/
│   │   ├── core/
│   │   ├── ml/
│   │   ├── services/
│   │   └── main.py
│   └── tests/
├── datasets/
├── docs/
├── .gitignore
└── requirements.txt
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/DhivyaE23/InsightFlow-AI.git
cd InsightFlow-AI
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the backend

```bash
uvicorn backend.app.main:app --reload
```

Open the API documentation:

`http://127.0.0.1:8000/docs`

## Planned Development

- [ ] Advanced data cleaning and preprocessing
- [ ] Automated business KPI generation
- [ ] Machine learning-based anomaly detection
- [ ] Customer segmentation
- [ ] Time-series forecasting
- [ ] AI-powered natural-language data analysis
- [ ] Interactive React dashboard
- [ ] PostgreSQL integration
- [ ] Automated report generation

## Project Status

Currently under active development.

---

**InsightFlow AI** — From raw data to intelligent decisions.