# EV Charging Cost Prediction System Using Machine Learning

## Project Overview
A beginner-friendly Machine Learning web application that predicts EV charging cost, energy required, and charging duration based on user inputs.

**Department:** Electrical and Electronics Engineering (EEE)
**Type:** College Mini Project

## Technologies
- **Frontend:** React.js, Tailwind CSS
- **Backend:** Python, FastAPI
- **ML:** Scikit-learn, Pandas, NumPy, Joblib

## Folder Structure
```
EV_Charging_Project/
├── frontend/          # React.js frontend
├── backend/           # FastAPI backend
├── dataset/           # Synthetic dataset
├── models/            # Trained ML model
├── ml/                # ML scripts
├── requirements.txt
└── README.md
```

## Setup Instructions

### Step 1: Install Python packages
```bash
pip install -r requirements.txt
```

### Step 2: Generate dataset and train model
```bash
python ml/generate_dataset.py
python ml/train_model.py
```

### Step 3: Start backend
```bash
cd backend
uvicorn main:app --reload --port 8000
```

### Step 4: Start frontend
```bash
cd frontend
npm install
npm run dev
```

## ML Workflow
1. Generate synthetic dataset (1000 records)
2. Train Random Forest Regressor
3. Evaluate with MAE, RMSE, R² Score
4. Serve predictions via FastAPI
5. Display results in React frontend
