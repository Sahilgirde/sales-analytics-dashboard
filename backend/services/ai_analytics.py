"""
services/ai_analytics.py
------------------------
Artificial Intelligence & Machine Learning service for Sales Analytics.
Implements:
1. Linear Regression for Sales Forecasting.
2. K-Means Clustering for Customer Segmentation.
3. Statistics-based Anomaly Detection.
"""

import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from typing import List, Dict, Any
from itertools import combinations
from collections import Counter

def predict_sales_forecast(df: pd.DataFrame, months_ahead: int = 3) -> Dict[str, Any]:
    """
    Predict future sales using Linear Regression.
    """
    if df.empty or "date" not in df.columns or "revenue" not in df.columns:
        return {"forecast": [], "accuracy": 0}

    # Prepare monthly data
    monthly = df.groupby(df["date"].dt.to_period("M"))["revenue"].sum().reset_index()
    monthly["date"] = monthly["date"].dt.to_timestamp()
    monthly = monthly.sort_values("date")
    
    if len(monthly) < 3:
        return {"forecast": [], "message": "Not enough data for forecasting"}

    # Feature engineering: Time index
    X = np.arange(len(monthly)).reshape(-1, 1)
    y = monthly["revenue"].values

    # Fit model
    model = LinearRegression()
    model.fit(X, y)

    # Predict future
    last_date = monthly["date"].max()
    future_dates = [last_date + pd.DateOffset(months=i) for i in range(1, months_ahead + 1)]
    future_X = np.arange(len(monthly), len(monthly) + months_ahead).reshape(-1, 1)
    future_y = model.predict(future_X)

    # Prepare response
    forecast = []
    for dt, val in zip(future_dates, future_y):
        forecast.append({
            "month": dt.strftime("%Y-%m"),
            "predicted_revenue": round(float(val), 2) if val > 0 else 0.0,
            "is_forecast": True
        })

    # Prepare historical data for output if needed
    monthly["month_str"] = monthly["date"].dt.strftime("%Y-%m")
    
    return {
        "historical": monthly[["month_str", "revenue"]].tail(6).to_dict(orient="records"),
        "forecast": forecast,
        "trend": "up" if model.coef_[0] > 0 else "down",
        "r2_score": round(model.score(X, y), 3)
    }

def cluster_customers(df: pd.DataFrame) -> List[Dict[str, Any]]:
    """
    Perform customer segmentation using K-Means clustering.
    Segments by: Total Revenue and Order Frequency.
    """
    if df.empty:
        return []

    # Aggregating customer metrics
    cust_data = df.groupby("customer_name").agg(
        total_spent=("revenue", "sum"),
        order_count=("order_id", "nunique")
    ).reset_index()

    if len(cust_data) < 4:
        # Not enough for clustering, return simple ranking
        return []

    # Scaling features
    scaler = StandardScaler()
    features = ["total_spent", "order_count"]
    X_scaled = scaler.fit_transform(cust_data[features])

    # K-Means (fixed 3 clusters)
    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    cust_data["cluster"] = kmeans.fit_predict(X_scaled)

    # Label clusters based on total_spent
    cluster_means = cust_data.groupby("cluster")["total_spent"].mean().sort_values()
    # 0: Low Value, 1: Mid Value, 2: High Value
    mapping = {cluster_means.index[0]: "Low Value", 
               cluster_means.index[1]: "Mid Value", 
               cluster_means.index[2]: "High Value"}
    cust_data["segment"] = cust_data["cluster"].map(mapping)

    return cust_data.to_dict(orient="records")

def detect_anomalies(df: pd.DataFrame) -> List[Dict[str, Any]]:
    """
    Advanced anomaly detection using Rolling Mean Z-Score.
    This adapts to trends better than a global static mean.
    """
    if df.empty or "date" not in df.columns or "revenue" not in df.columns:
        return []

    # Group by date
    daily = df.groupby(df["date"].dt.date)["revenue"].sum().reset_index()
    daily["date"] = pd.to_datetime(daily["date"])
    daily = daily.sort_values("date")
    
    if len(daily) < 14:
        # Not enough data for rolling average
        return []

    # Calculate 7-day rolling metrics
    window = 7
    daily["rolling_mean"] = daily["revenue"].rolling(window=window, min_periods=1).mean()
    daily["rolling_std"] = daily["revenue"].rolling(window=window, min_periods=1).std()
    
    # Avoid division by zero
    daily["rolling_std"] = daily["rolling_std"].replace(0, 1)
    
    daily["z_score"] = (daily["revenue"] - daily["rolling_mean"]) / daily["rolling_std"]
    
    # Filter anomalies (Z > 2 or Z < -2)
    anomalies = daily[np.abs(daily["z_score"]) > 2.0].copy()
    
    anomalies["type"] = np.where(anomalies["z_score"] > 0, "Spike", "Dip")
    anomalies["date"] = anomalies["date"].dt.strftime("%Y-%m-%d")
    anomalies["deviation_pct"] = ((anomalies["revenue"] - anomalies["rolling_mean"]) / anomalies["rolling_mean"] * 100).round(1)

    return anomalies[["date", "revenue", "type", "z_score", "deviation_pct"]].to_dict(orient="records")

def get_product_recommendations(df: pd.DataFrame, min_freq: int = 2, top_n: int = 10) -> List[Dict[str, Any]]:
    """
    Perform a formal Market Basket Analysis (Apriori approach).
    Calculates Support and Confidence for product pairs.
    """
    if df.empty or "order_id" not in df.columns or "product_name" not in df.columns:
        return []

    # Total unique orders
    total_orders = df["order_id"].nunique()
    if total_orders == 0:
        return []

    # Frequency of individual products
    product_counts = df.groupby("product_name")["order_id"].nunique().to_dict()

    # Get products per order
    transactions = df.groupby("order_id")["product_name"].apply(lambda x: list(set(x))).tolist()
    
    # Filter out single-item orders
    transactions = [t for t in transactions if len(t) > 1]
    
    if not transactions:
        return []

    # Count combinations of 2 products
    pair_counts = Counter()
    for t in transactions:
        t.sort() # Ensure consistent ordering (A, B) vs (B, A)
        for pair in combinations(t, 2):
            pair_counts[pair] += 1
            
    # Format and return the top N pairs with formal metrics
    frequent_pairs = []
    for pair, count in pair_counts.most_common(top_n):
        if count >= min_freq:
            prod_A, prod_B = pair
            # Support: % of ALL orders that contain both A and B
            support = (count / total_orders) * 100
            
            # Confidence (A -> B): % of orders with A that also have B
            conf_A_to_B = (count / product_counts[prod_A]) * 100
            
            # Confidence (B -> A): % of orders with B that also have A
            conf_B_to_A = (count / product_counts[prod_B]) * 100
            
            # Use the direction with higher confidence as the primary rule
            if conf_A_to_B >= conf_B_to_A:
                frequent_pairs.append({
                    "product_A": prod_A,
                    "product_B": prod_B,
                    "frequency": count,
                    "support_pct": round(support, 2),
                    "confidence_pct": round(conf_A_to_B, 2),
                    "rule": f"{prod_A} -> {prod_B}"
                })
            else:
                frequent_pairs.append({
                    "product_A": prod_B,
                    "product_B": prod_A,
                    "frequency": count,
                    "support_pct": round(support, 2),
                    "confidence_pct": round(conf_B_to_A, 2),
                    "rule": f"{prod_B} -> {prod_A}"
                })
    
    return frequent_pairs
