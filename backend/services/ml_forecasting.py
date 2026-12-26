"""
services/ml_forecasting.py
--------------------------
Uses Scikit-Learn to perform a basic time-series forecast on monthly revenue data.
"""

import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

def forecast_sales(df: pd.DataFrame, months_to_predict: int = 6) -> list:
    """
    Given a raw sales DataFrame, aggregate by month and predict the next N months.
    """
    if df.empty or "date" not in df.columns or "revenue" not in df.columns:
        return []

    # Aggregate by month
    monthly = df.groupby(df["date"].dt.to_period("M"))["revenue"].sum().reset_index()
    monthly["date"] = monthly["date"].dt.to_timestamp()
    monthly = monthly.sort_values("date")

    if len(monthly) < 3:
        return [] # Not enough data to forecast

    # Create time index for linear regression
    monthly['time_idx'] = np.arange(len(monthly))

    X = monthly[['time_idx']]
    y = monthly['revenue']

    model = LinearRegression()
    model.fit(X, y)

    # Generate future dates
    last_date = monthly["date"].max()
    future_dates = [last_date + pd.DateOffset(months=i) for i in range(1, months_to_predict + 1)]
    future_idx = np.arange(len(monthly), len(monthly) + months_to_predict).reshape(-1, 1)

    predictions = model.predict(future_idx)

    forecast = []
    for dt, pred in zip(future_dates, predictions):
        forecast.append({
            "month": dt.strftime("%Y-%m"),
            "predicted_revenue": round(max(0, pred), 2)  # ensure no negative predictions
        })
        
    return forecast
