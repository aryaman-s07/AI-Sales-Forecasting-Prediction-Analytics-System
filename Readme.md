 AI Sales Forecasting Prediction & Analytics System
 Project Overview

AI Sales Forecasting System is an end-to-end Machine Learning and Time Series Forecasting application designed to predict future sales demand using historical sales data.

The project combines:

XGBoost Regression
Prophet Time Series Forecasting
FastAPI Backend
Streamlit Frontend Dashboard
Interactive Analytics & Visualization

The system allows users to enter the last 8 months of sales history and generate forecasts for the next 3 months.

 Features
Machine Learning Forecasting
XGBoost Regressor
Lag Features
Rolling Statistics
Trend Features
Cyclical Month Encoding
Time Series Forecasting
Facebook Prophet
Trend Analysis
Seasonality Detection
Future Forecast Generation
Dashboard
Interactive Streamlit UI
Forecast Visualization
Analytics Dashboard
Prophet Forecast Components
API
FastAPI Backend
REST Endpoints
JSON Responses
Input Validation
  Project Architecture
User
 │
 ▼
Streamlit Frontend
 │
 ▼
FastAPI Backend
 │
 ├── XGBoost Model
 │
 └── Prophet Model
 │
 ▼
Sales Forecast Output
 Project Structure
sales-demand-prediction-project/

│
├── backend/
│   ├── app.py
│   └── requirements.txt
│
├── frontend/
│   └── sales_frontend.py
│
├── data/
│   └── featured_sales_data.csv
│
├── models/
│   └── model.pkl
│
├── notebooks/
│   └── experimentation.ipynb
│
└── README.md
 Feature Engineering

The following features were created to improve forecasting performance:

Lag Features
lag_1
lag_2

These capture sales patterns from previous months.

Rolling Statistics
rolling_mean_3
rolling_std_3

Used to capture short-term trends and volatility.

Trend Features
trend
trend_s

Capture overall growth patterns in sales.

Cyclical Month Encoding
month_sin
month_cos

Used to represent seasonality without introducing artificial ordering.

🤖 Models Used
1. XGBoost Regressor

Used for supervised sales forecasting.

Parameters:

XGBRegressor(
    n_estimators=500,
    learning_rate=0.05,
    max_depth=5
)
2. Prophet

Used for time series forecasting.

Features:

Trend Detection
Yearly Seasonality
Holiday Effects
Forecast Confidence Intervals
 Model Performance
XGBoost
Metric	Score
R² Score	0.74
MAE	9960
MAPE	12.54%
Prophet
Metric	Score
R² Score	0.61
MAE	11286
RMSE	14811
 API Endpoints
Home
GET /

Response:

{
  "message": "Sales Prediction API Running"
}
XGBoost Forecast
POST /forecast

Request:

{
  "sales_history":[
    35000,
    42000,
    38000,
    45000,
    51000,
    48000,
    55000,
    60000
  ],
  "category":"Technology",
  "sub_category":"Phones"
}

Response:

{
  "forecast_next_3_months":[
    {
      "forecast_month":"2026-06-30",
      "predicted_sales":49052.26
    }
  ]
}
Prophet Forecast
POST /forecast/prophet

Request:

{
  "sales_history":[
    35000,
    42000,
    38000,
    45000,
    51000,
    48000,
    55000,
    60000
  ]
}
 Dashboard Modules
Home
Dataset Overview
KPIs
Summary Statistics
Prediction
XGBoost Forecasting
Prophet Forecasting
Interactive Charts
Analytics
Monthly Sales Analysis
Category Sales
Weekday Analysis
Forecast Charts
Prophet Forecast Visualization
Trend Components
Seasonality Components
🛠️ Tech Stack
Backend
Python
FastAPI
Pydantic
Machine Learning
XGBoost
Prophet
Scikit-Learn
Frontend
Streamlit
Plotly
Data Processing
Pandas
NumPy
Visualization
Plotly
Matplotlib
 Installation
Clone Repository
git clone 

cd sales-demand-prediction-project
Install Dependencies
pip install -r requirements.txt
Run Backend
uvicorn backend.app:app --reload

API:

http://127.0.0.1:8000
Run Frontend
streamlit run frontend/sales_frontend.py

Application:

http://localhost:8501