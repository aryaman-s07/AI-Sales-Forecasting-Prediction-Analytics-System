from fastapi import FastAPI,Request
from pydantic import BaseModel, Field
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
import pandas as pd
import numpy as np
import pickle
import os
from typing import List,Annotated
from prophet import Prophet

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
model_path = os.path.join(BASE_DIR, "models", "model.pkl")
with open(model_path, "rb") as f:
    model = pickle.load(f)

app = FastAPI()


class Sales(BaseModel):
    sales_history: List[float] = Field(
        ...,
        min_length=8,
        description="Last 8 Months Sales"
    )
    category:Annotated[str,Field(...,description="Sale's Category")]
    sub_category:Annotated[str,Field(...,description="Sub Category of Sales")]

def forecast_next_3_months( sales_history, category, sub_category, model ): 
    dates = pd.date_range( end=pd.Timestamp.today(), periods=len(sales_history), freq="ME" )
    df = pd.DataFrame({ 'order_date': dates, 'sales': sales_history }) 
    df['category'] = category 
    df['sub_category'] = sub_category
    df['lag_1'] = df.groupby('category')['sales'].shift(1)
    df['lag_2'] = df.groupby('category')['sales'].shift(2)
    df['lag_1_s'] = df.groupby('sub_category')['sales'].shift(1)
    df['lag_2_s'] = df.groupby('sub_category')['sales'].shift(2)
    df['lag_3_s'] = df.groupby('sub_category')['sales'].shift(3)
    df['rolling_mean_3'] = df.groupby('category')['sales'].transform(lambda x:x.rolling(3).mean())
    df['rolling_std_3'] = df.groupby('category')['sales'].transform(lambda x:x.rolling(3).std())
    df['trend'] = df.groupby('category').cumcount()
    df['trend_s'] = df.groupby('sub_category').cumcount()
    df['month'] = df['order_date'].dt.month
    df['month_sin'] = np.sin( 2*np.pi*df['month']/12 )
    df['month_cos'] = np.cos( 2*np.pi*df['month']/12 )
    df = df.dropna().reset_index(drop=True)
    future_pred = []
    data =df.copy()
      
    for i in range(3):
        last_data=data.iloc[-1:].copy()
        X_input = last_data.drop(['sales','order_date'], axis=1)
        X_input = pd.get_dummies(X_input,columns=['category','sub_category'],drop_first=True)
        X_input = X_input.reindex(columns=model.feature_names_in_,fill_value=0)
        prediction=model.predict(X_input)[0]
        new_row={}
        last_date=pd.to_datetime(last_data['order_date'].values[0])
        new_date=last_date+pd.offsets.MonthEnd(1)
        new_row['order_date']=new_date
        new_row['sales']=prediction
        new_row['lag_1']=prediction
        new_row['lag_2']=last_data['lag_1'].values[0]
        new_row['lag_1_s']=prediction
        new_row['lag_2_s']=last_data['lag_1_s'].values[0]
        new_row['lag_3_s']=last_data['lag_2_s'].values[0]
        temp_sales = list(data['sales'].tail(2)) + [prediction]
        new_row['rolling_mean_3'] = np.mean(temp_sales[-3:])
        new_row['rolling_std_3'] = np.std(temp_sales[-3:],ddof=1)
        new_row['trend'] = last_data['trend'].values[0] + 1
        new_row['trend_s']=last_data['trend_s'].values[0]+1
        month = new_date.month
        new_row['month'] = month
        new_row['month_sin'] = np.sin(2*np.pi*month/12)
        new_row['month_cos'] = np.cos(2*np.pi*month/12)
        new_row=pd.DataFrame([new_row])
        data=pd.concat([data,new_row],ignore_index=True)
        future_pred.append({ "forecast_month": str(new_date.date()), "predicted_sales": round( float(prediction), 2 ) })
    return future_pred    


def prophet_forecast(history):

    df = pd.DataFrame({
        "ds": pd.date_range(
            start="2024-01-01",
            periods=len(history),
            freq="ME"
        ),
        "y": history
    })

    prophet_model = Prophet()
    prophet_model.fit(df)
    future = prophet_model.make_future_dataframe(
        periods=3,
        freq="ME"
    )
    forecast = prophet_model.predict(future)
    preds = forecast.tail(3)["yhat"].tolist()
    return [round(float(p), 2) for p in preds]

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request:Request,exc:RequestValidationError):
    errors=[]
    for error in exc.errors(): 
        field_name=error['loc'][-1]
        message=error['msg']
        errors.append({
         'field':field_name,
         'message':message
      })
    return JSONResponse(
            status_code=400,
            content={
                'success':False,
                'error':errors
            }
        )

@app.get("/")
def home():
    return {
        "message": "Sales Prediction API Running"
    }

@app.get("/health")
def health():
    return{"message":"api is healthy"}


@app.post("/forecast")
def forecast(data: Sales):

    preds = forecast_next_3_months(
        data.sales_history,
        data.category,
        data.sub_category,
        model
    )

    return JSONResponse(
        status_code=200,
        content={
            "model": "xgboost",
            "category": data.category,
            "sub_category": data.sub_category, 
            "forecast_next_3_months": preds
        }
    )

@app.post("/forecast/prophet")
def forecast_prophet(data: Sales):

    preds = prophet_forecast(data.sales_history)

    return JSONResponse(
        status_code=200,
        content={
            "model": "prophet",
            "input_history": data.sales_history,
            "forecast_next_3_months": preds
        }
    )


