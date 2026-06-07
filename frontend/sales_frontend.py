import streamlit as st
from streamlit_option_menu import option_menu
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
from prophet import Prophet
from prophet.plot import plot_plotly
import requests

f=r"C:\Users\DELL\OneDrive\Desktop\sales-demand-prediction-project\data\featured_sales_data.csv"
df=pd.read_csv(f)
df['order_date'] = pd.to_datetime(
    df['order_date'],
    errors='coerce'
)


st.set_page_config(
    page_title="AI Sales Forecasting System",
    page_icon="💰",
    layout="wide"
)

st.markdown("""
<style>

/* ---------------- MAIN APP ---------------- */
.stApp {
    background: linear-gradient(to right, #0f172a, #111827);
    color: white;
    font-family: 'Segoe UI', sans-serif;
}

/* Hide Streamlit Branding */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* ---------------- HEADINGS ---------------- */
h1, h2, h3 {
    color: #00BFFF;
    font-weight: 700;
}

/* ---------------- SIDEBAR ---------------- */
section[data-testid="stSidebar"] {
    background-color: #111827;
}

/* ---------------- BUTTONS ---------------- */
.stButton > button {
    background-color: #00BFFF;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
    font-size: 16px;
    transition: 0.3s;
}

.stButton > button:hover {
    background-color: #0099cc;
    transform: scale(1.03);
}

/* ---------------- INPUTS ---------------- */
.stNumberInput input,
.stTextInput input {
    background-color: #1f2937 !important;
    color: white !important;
    border-radius: 8px;
}

/* ---------------- SELECTBOX ---------------- */

/* Main select box */
div[data-baseweb="select"] > div {
    background-color: #1f2937 !important;
    color: white !important;
    border-radius: 8px !important;
}

/* Selected value */
div[data-baseweb="select"] span {
    color: white !important;
}

/* Dropdown popup */
div[data-baseweb="popover"] {
    min-width: 350px !important;
}

/* Dropdown list */
ul[role="listbox"] {
    background-color: #1f2937 !important;
}

/* Dropdown options */
li[role="option"] {
    background-color: #1f2937 !important;
    color: white !important;
}

/* Hover option */
li[role="option"]:hover {
    background-color: #374151 !important;
    color: #00BFFF !important;
}

/* Selected option */
li[aria-selected="true"] {
    background-color: #0ea5e9 !important;
    color: white !important;
}

/* ---------------- LABELS ---------------- */

label,
.stRadio label,
.stSelectbox label,
.stNumberInput label {
    color: white !important;
    font-weight: 500;
}

/* ---------------- METRIC CARDS ---------------- */

[data-testid="metric-container"] {
    background-color: #1e293b;
    border: 1px solid #334155;
    padding: 15px;
    border-radius: 12px;
}

[data-testid="metric-container"] label {
    color: white !important;
}

[data-testid="metric-container"] div {
    color: #00BFFF !important;
}

/* ---------------- DATAFRAME ---------------- */

[data-testid="stDataFrame"] {
    border-radius: 10px;
}

/* ---------------- ALERTS ---------------- */

.stSuccess {
    border-radius: 10px;
}

.stError {
    border-radius: 10px;
}

/* ---------------- TEXT ---------------- */

p,
li,
span {
    color: white;
}

</style>
""", unsafe_allow_html=True)

st.title("💰 AI Sales Forecasting Prediction & Analytics System")
st.markdown("Machine Learning,Prophet&Analytics Dashboard")
page=option_menu(menu_title= None,options=["Home","Prediction","Analytics","Forecast Charts","About"],
                 icons=["house","graph-up-arrow","bar-chart","activity","info-circle"],orientation='horizontal',
                 styles={
                    "container": {
                "padding": "5!important",
                "background-color": "#0E1117"
            },

            "icon": {
                "color": "#00BFFF",
                "font-size": "20px"
            },

            "nav-link": {
                "font-size": "16px",
                "text-align": "left",
                "margin": "0px",
                "--hover-color": "#262730",
            },

            "nav-link-selected": {
                "background-color": "#00BFFF",
            },
        }
    )

if page=="Home":
    st.header("🏠 Home")
    st.markdown("""
    Predict future sales demand using:
    
    - XGBoost Forecasting
    - Prophet Forecasting
    - FastAPI Backend
    - Streamlit Dashboard
    """)
    total_sales = df['sales'].sum()
    total_quantity = df['quantity'].sum()
    total_orders = len(df)
    col1,col2,col3=st.columns(3)
    with col1:
        col1.metric("Total Sales",f"${total_sales:,.0f}")
       
    with col2:
        col2.metric("Total Quantity",f"{total_quantity:,.0f}")

    with col3:
        col3.metric("Total Order",f"{total_orders:,.0f}")

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

elif page=="Prediction":
    st.title("Sales Forecast Prediction")
    category = st.radio("Category",
        ["Furniture","Office Supplies","Technology"])
    sub_category=st.selectbox("Sub_category",["Accessories","Appliances","Art",
                                              "Binders","Bookcases","Chairs","Copiers",
                                              "Envelopes","Fasteners","Furnishings","Labels",
                                              "Machines","Paper","Phones","Storage","Supplies","Tables"])
    st.subheader("📊 Input Last 8 Months Sales")
    sales_history = []
    for i in range(8):
      value = st.number_input(
        f"Month {i+1} Sales",
        min_value=0.0,
        step=1000.0,
        key=f"sales_{i}")
      sales_history.append(value)
    model_choice = st.radio("Select Model",
        ["XGBoost","Prophet"])
    if st.button("Predict"):
        payload={
            "sales_history":sales_history,
            "category": category,
            "sub_category": sub_category}
        with st.spinner("Generating Forecast..."):
          if model_choice=="XGBoost":
            url= "http://127.0.0.1:8000/forecast"
          else:
            url= "http://127.0.0.1:8000/forecast/prophet"
          try:    
            response=requests.post(url,json=payload,timeout=10)
            if response.status_code==200:    
              result = response.json()
              st.success("Prediction Successful ✅")
              st.subheader("📈 Forecast Result")
              preds = result["forecast_next_3_months"]
            else:
              st.error("API Error ❌")
              st.write(response.text)
          except Exception as e:
             st.error(f"Connection error:{e}")
                    
        if model_choice == "XGBoost":
          forecast_df = pd.DataFrame(preds)
          fig_1 = px.line(forecast_df,x='forecast_month',y='predicted_sales',markers=True,title='Sales Forecast')

          st.plotly_chart(fig_1, use_container_width=True)

          st.dataframe(forecast_df)
        else:
          forecast_df = pd.DataFrame({
                "month": [
                    "Month 1",
                    "Month 2",
                    "Month 3"
                ],"predicted_sales": preds})
          fig_2=px.line(forecast_df,
                x='month',
                y='predicted_sales',
                markers=True,
                title='Sales Forecast') 
          st.plotly_chart(fig_2, use_container_width=True)
elif page=="Analytics":
   df['month'] = df['order_date'].dt.month_name()

   df['weekday'] = (
    df['order_date']
    .dt.day_name())
   monthly_sales = df.groupby('month')['sales'].sum().reset_index()

   fig_month = px.bar(
            monthly_sales,
            x='month',
            y='sales',
            title='Monthly Sales'
        )

   st.plotly_chart(fig_month, use_container_width=True) 
   
   st.subheader("Category Sales")

   category_sales = (
        df.groupby('category')['sales']
        .sum()
    )

   st.bar_chart(category_sales)
   weekday_sales = df.groupby('weekday')['sales'].mean().reset_index()

   fig_weekday = px.line(
            weekday_sales,
            x='weekday',
            y='sales',
            markers=True,
            title='Average Weekday Sales'
        )
   st.plotly_chart(fig_weekday, use_container_width=True)

        
elif page == "Forecast Charts":
    st.title("Forecast Charts")

    prophet_df = (
        df.groupby(
            pd.Grouper(
                key='order_date',
                freq='ME'
            )
        )['sales']
        .sum()
        .reset_index()
    )

    prophet_df.columns = ['ds', 'y']

    prophet_model = Prophet()

    prophet_model.fit(prophet_df)

    future = prophet_model.make_future_dataframe(
        periods=3,
        freq='ME'
    )

    forecast = prophet_model.predict(future)

    st.subheader("Forecast Visualization")

    fig_forecast = plot_plotly(
        prophet_model,
        forecast
    )

    st.plotly_chart(
        fig_forecast,
        use_container_width=True
    )

    st.subheader("Trend & Seasonality")

    fig_components = prophet_model.plot_components(
        forecast
    )

    st.pyplot(fig_components)

    st.subheader("Forecast Data")

    st.dataframe(
        forecast[
            [
                'ds',
                'yhat',
                'yhat_lower',
                'yhat_upper'
            ]
        ].tail(10)
    )


elif page == "About":

    st.title("About Project")

    st.markdown("""
    ## Sales Demand Forecasting System

    ### Objective
    Predict future sales demand using machine learning
    and time-series forecasting techniques.

    ### Models Used
    - XGBoost Regressor
    - Prophet Forecasting

    ### Features
    - Lag Features
    - Rolling Statistics
    - Trend Features
    - Cyclical Month Encoding

    ### Tech Stack
    - Python
    - FastAPI
    - Streamlit
    - XGBoost
    - Prophet
    - Pandas

    ### Model Metrics
    - R² Score: 0.80
    - MAE: 1117
    - SMAPE: 29.25%

    ### Developed By
    Aryaman Sharma
    """)    

    

       